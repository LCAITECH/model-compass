"""Catalog notices: badges, the result dock and the landing radar.

Dates are fixed: the module computes "days left/ago" against today, so
every test pins today to 2026-10-14 (the day these facts were verified)
instead of depending on when the suite runs.
"""

import dataclasses
from datetime import date

import pytest

import interfaces.web.app as web_app
from decision.domain import Cost, CostReversion, Lifecycle, LifecycleStatus
from interfaces.web.catalog_notices import NEW_WINDOW_DAYS, badges_for, catalog_notices, short_date

TODAY = date(2026, 10, 14)


class _FixedDate(date):
    @classmethod
    def today(cls):
        return TODAY


@pytest.fixture
def pinned_today(monkeypatch):
    monkeypatch.setattr(web_app, "date", _FixedDate)


def _by_id(models, model_id):
    return next(m for m in models if m.id == model_id)


def test_new_and_introductory_price_badges_carry_their_dates(models, make_model):
    # Until 2026-12-03 gemini-4-argon carried both badges (released
    # 2026-10-13, $2/$10 through 2026-11-30). Its introductory price ended
    # and Google deprecated it (Iteration #49), so a recent release and a
    # model still on an introductory price stand in for it. It left the
    # dataset on 2026-12-15 (Iteration #54): gpt-4o is the dated shutdown, and
    # a made-up model keeps the "deprecated while still recent" case.
    new = badges_for(_by_id(models, "muse-wonder-1.0"), models, TODAY)
    promo = badges_for(_by_id(models, "gemini-3.8-flash"), models, TODAY)
    leaving = badges_for(_by_id(models, "gpt-4o"), models, TODAY)
    recent = make_model(
        "recent",
        lifecycle=Lifecycle(LifecycleStatus.DEPRECATED, "2026-12-15", release_date="2026-10-13"),
    )
    recent_badges = badges_for(recent, [recent], TODAY)

    assert new.new.days_ago == 2 and new.promo is None and new.retiring is None
    assert (promo.promo.ends, promo.promo.reverts_on, promo.promo.days_left) == ("2026-12-31", "2027-01-01", 78)
    assert (promo.promo.now, promo.promo.then) == ((0.75, 3.75), (1.5, 7.5))
    assert promo.new is None and promo.retiring is None
    assert leaving.new is None and leaving.promo is None
    assert leaving.retiring.days_left == 92 and leaving.retiring.replacement.id == "gpt-6-luna"
    assert recent_badges.new is None and recent_badges.retiring.days_left == 62


def test_new_lasts_exactly_the_window(make_model):
    model = make_model("fresh", lifecycle=Lifecycle(LifecycleStatus.ACTIVE, release_date="2026-09-14"))

    assert badges_for(model, [model], date(2026, 9, 14) + _days(NEW_WINDOW_DAYS)).new is not None
    assert badges_for(model, [model], date(2026, 9, 14) + _days(NEW_WINDOW_DAYS + 1)).new is None


def test_a_promo_disappears_once_it_has_ended(make_model):
    model = dataclasses.replace(make_model("promo"), cost=Cost(1.0, 1.0, "2026-11-30", CostReversion(2.0, 2.0)))

    assert badges_for(model, [model], date(2026, 11, 30)).promo.days_left == 0
    assert badges_for(model, [model], date(2026, 12, 1)).promo is None


def test_a_deprecated_model_shows_no_promo_or_new_badge(models):
    # gemini-3.7-flash still stores an introductory price, but it is
    # deprecated: neither its price nor its recency is an offer anymore.
    badges = badges_for(_by_id(models, "gemini-3.7-flash"), models, TODAY)

    assert badges.promo is None and badges.new is None
    assert badges.retiring.deprecated and badges.retiring.replacement.id == "gemini-3.8-flash"


def test_retiring_lists_dated_shutdowns_first_then_routed_ones(models):
    retiring = catalog_notices(models, TODAY).retiring

    # 2026-11-06: Gemini 2.5 Pro and Flash shut down 2026-12-01 (48 days
    # from 2026-10-14). 2026-11-19: Mistral Large 3 has its retirement date,
    # 2027-04-30 (198 days), so it sorts with the dated shutdowns.
    # 2026-11-24: claude-opus-4-5 retires on the Claude API 2027-01-22
    # (100 days), between gpt-4o and mistral-large-3.
    # 2026-11-30: claude-sonnet-4-5 (47 days) shut down and left the
    # dataset. 2026-12-01: so did gemini-2.5-flash and gemini-2.5-pro (48
    # days), and 2026-12-03 gemini-4-argon is deprecated with a shutdown on
    # 2026-12-15 (62 days), so the GPT-5 snapshots lead (Iteration #49).
    # 2026-12-11: the GPT-5 snapshots (58 days) shut down and left the
    # dataset, so gemini-4-argon leads (Iteration #52).
    # 2026-12-15: gemini-4-argon shut down and left too, so gpt-4o leads
    # (Iteration #54).
    assert [r.model.id for r in retiring] == [
        "gpt-4o",  # 92 days
        "claude-opus-4-5",  # 100 days
        "mistral-large-3",  # 198 days
        "gemini-3.1-flash-lite",  # 205 days, active
        "gemini-3.5-flash", "gemini-3.7-flash",  # no date
    ]
    assert retiring[0].days_left == 92 and retiring[0].replacement.name == "GPT-6 Luna"
    assert retiring[1].replacement.name == "Claude Opus 5.5"
    assert not retiring[3].deprecated


def test_catalog_lists_new_releases_and_promos_soonest_first(models):
    notices = catalog_notices(models, TODAY)

    # muse-wonder-1.0 (released 2026-10-12, admitted 2026-10-15) leads now
    # that gemini-4-argon (2026-10-13) is deprecated (Iteration #49).
    assert [n.model.id for n in notices.new][:3] == ["muse-wonder-1.0", "claude-haiku-5-5", "mistral-large-4"]
    # 2026-12-01: the introductory prices of gpt-5-6-sol, gemini-4-argon and
    # gemini-4-carbon ended (Iteration #49); the Gemini Flash ones run to 2026-12-31.
    # muse-ember-1.1 is free until 2026-12-15 (Iteration #51), so it ends first.
    assert [p.model.id for p in notices.promos] == ["muse-ember-1.1", "gemini-3.6-flash", "gemini-3.8-flash"]


def test_nothing_is_retiring_after_its_shutdown_date(make_model):
    model = make_model("old", lifecycle=Lifecycle(LifecycleStatus.DEPRECATED, shutdown_date="2026-12-11"))

    assert badges_for(model, [model], date(2026, 12, 10)).retiring.days_left == 1
    assert badges_for(model, [model], date(2026, 12, 11)).retiring is None


def test_short_date():
    assert short_date("2026-11-30") == "Nov 30, 2026"
    assert short_date("2027-01-04") == "Jan 4, 2027"


def test_landing_shows_the_ticker_and_the_radar(client, pinned_today):
    html = client.get("/").text

    assert "What's moving in the catalog" in html
    assert 'class="catalog-ticker"' in html
    # Was Argon's introductory price (47 days left) until it ended (Iteration #49).
    assert "Gemini 3.8 Flash" in html and "78" in html


def test_result_page_dock_explains_the_winners_introductory_price(client, pinned_today):
    # Reasoning then cost under a high budget: gemini-3.8-flash wins, on
    # an introductory price through 2026-12-31.
    response = client.post(
        "/recommend",
        data={"use_case": "Agent", "language": "es", "budget": "high", "priority_1": "reasoning", "priority_2": "cost"},
    )
    html = response.text

    assert "data-notice-dock" in html
    assert "Gemini 3.8 Flash costs $0.75 / $3.75 per 1M tokens until Dec 31, 2026" in html
    assert "This ranking used today&#39;s price." in html or "This ranking used today's price." in html
    # 2026-11-24: claude-opus-4-5 is deprecated too (10 before, 11 now).
    # 2026-11-30: claude-sonnet-4-5 shut down and left the dataset (10).
    # 2026-12-01..03: gemini-2.5-pro and -flash left, gemini-4-argon is deprecated (9).
    # 2026-12-11: gpt-5, gpt-5-mini and gpt-5-nano left (6).
    # 2026-12-15: gemini-4-argon left (5).
    assert "5 models deprecated by their providers" in html
    assert 'data-promo="Dec 31, 2026"' in html


def test_compare_header_carries_the_badges(client, pinned_today):
    # Was gemini-4-argon (new and on a promo) until Iteration #49.
    # gpt-5-nano was the deprecated model here until 2026-12-11 (Iteration #52).
    html = client.get("/compare?m=muse-wonder-1.0&m=gemini-3.8-flash&m=mistral-large-3").text

    assert "mc-badge-new" in html and "mc-badge-promo" in html
    assert "mc-badge-retiring is-deprecated" in html


def _days(n):
    from datetime import timedelta

    return timedelta(days=n)
