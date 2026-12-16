"""The site-wide banner for models whose shutdown is within a month.

Today is pinned, like in test_catalog_notices.py: the banner is calendar
arithmetic against today, so the suite must not depend on when it runs.
2026-12-23 is 22 days before gpt-4o shuts down (2027-01-14) and 30 days
before claude-opus-4-5 (2027-01-22). Until 2026-12-11 the examples here
were the GPT-5 snapshots (Iteration #52).
"""

from dataclasses import replace
from datetime import date

import pytest

import interfaces.web.app as web_app
import interfaces.web.catalog_notices as catalog_notices_module
from interfaces.web.catalog_notices import BANNER_HORIZON_DAYS, catalog_notices, retirement_banner


def _pin(monkeypatch, day):
    class _Fixed(date):
        @classmethod
        def today(cls):
            return day

    monkeypatch.setattr(web_app, "date", _Fixed)


def test_banner_lists_only_shutdowns_inside_the_horizon_soonest_first(models):
    leaving = retirement_banner(catalog_notices(models, date(2026, 12, 23)))

    assert [(r.model.id, r.days_left) for r in leaving] == [
        ("gpt-4o", 22),
        ("claude-opus-4-5", 30),  # the horizon itself is inside
    ]
    assert all(r.days_left <= BANNER_HORIZON_DAYS for r in leaving)


def test_a_far_off_shutdown_or_one_without_a_date_is_not_a_banner(models):
    # 2026-10-14: the nearest published shutdown (gpt-4o, 2027-01-14) is 92 days away.
    assert retirement_banner(catalog_notices(models, date(2026, 10, 14))) == ()


def test_banner_shows_on_every_page_with_the_date_and_the_successor(client, monkeypatch):
    _pin(monkeypatch, date(2026, 12, 23))

    for path in ("/", "/compare", "/plans"):
        html = " ".join(client.get(path).text.split())

        assert "data-retire-banner" in html, path
        assert "Models are leaving soon" in html
        assert "<strong>GPT-4o</strong> shuts down Jan 14, 2027 (in 22 days) &middot; successor: <strong>GPT-6 Luna</strong>" in html


def test_a_model_without_a_successor_in_the_catalog_says_so(client, models, monkeypatch):
    # No dated shutdown in the catalog lacks a successor since gpt-5 left
    # (its own, gpt-6.2-sol, was never admitted), so one is cleared here.
    _pin(monkeypatch, date(2026, 12, 23))
    orphaned = [
        replace(m, lifecycle=replace(m.lifecycle, replacement=None)) if m.id == "gpt-4o" else m
        for m in models
    ]
    monkeypatch.setattr(web_app, "models", orphaned)

    html = " ".join(client.get("/compare").text.split())

    assert "<strong>GPT-4o</strong> shuts down Jan 14, 2027 (in 22 days) &middot; no successor named in this catalog" in html


def test_banner_names_three_and_points_to_the_radar_for_the_rest(client, monkeypatch):
    # The catalog never has four shutdowns within 30 days of each other now,
    # so the horizon is widened to reach four real ones. Since gemini-4-argon
    # left (Iteration #54) the fourth is gemini-3.1-flash-lite, 150 days away.
    _pin(monkeypatch, date(2026, 12, 8))
    monkeypatch.setattr(catalog_notices_module, "BANNER_HORIZON_DAYS", 150)

    html = client.get("/compare").text

    listed = html.split("retire-banner-list")[1].split("retire-banner-more")[0]
    assert listed.count("<li><strong>") == 3
    assert "Mistral Large 3" in listed and "Gemini 3.1 Flash-Lite" not in listed
    assert "+1 more in the catalog radar" in html


def test_the_result_page_carries_the_banner_too(client, monkeypatch):
    _pin(monkeypatch, date(2026, 12, 23))

    html = client.get("/recommend", params={"language": "ja", "budget": "low", "priority_1": "cost"}).text

    assert "data-retire-banner" in html
    assert 'data-key="gpt-4o,claude-opus-4-5"' in html


@pytest.mark.parametrize("path", ["/", "/compare", "/plans"])
def test_no_banner_when_nothing_is_due(client, monkeypatch, path):
    _pin(monkeypatch, date(2026, 10, 14))

    assert "data-retire-banner" not in client.get(path).text
