"""The site-wide banner for models whose shutdown is within a month.

Today is pinned, like in test_catalog_notices.py: the banner is calendar
arithmetic against today, so the suite must not depend on when it runs.
2026-12-08 is three days before gpt-5, gpt-5-mini and gpt-5-nano shut down
(2026-12-11) and a week before gemini-4-argon (2026-12-15).
"""

from datetime import date

import pytest

import interfaces.web.app as web_app
from interfaces.web.catalog_notices import BANNER_HORIZON_DAYS, catalog_notices, retirement_banner


def _pin(monkeypatch, day):
    class _Fixed(date):
        @classmethod
        def today(cls):
            return day

    monkeypatch.setattr(web_app, "date", _Fixed)


def test_banner_lists_only_shutdowns_inside_the_horizon_soonest_first(models):
    leaving = retirement_banner(catalog_notices(models, date(2026, 12, 8)))

    assert [(r.model.id, r.days_left) for r in leaving] == [
        ("gpt-5", 3),
        ("gpt-5-mini", 3),
        ("gpt-5-nano", 3),
        ("gemini-4-argon", 7),
    ]
    assert all(r.days_left <= BANNER_HORIZON_DAYS for r in leaving)


def test_a_far_off_shutdown_or_one_without_a_date_is_not_a_banner(models):
    # 2026-10-14: the nearest published shutdown (gpt-5, 2026-12-11) is 58 days away.
    assert retirement_banner(catalog_notices(models, date(2026, 10, 14))) == ()


def test_banner_shows_on_every_page_with_the_date_and_the_successor(client, monkeypatch):
    _pin(monkeypatch, date(2026, 12, 8))

    for path in ("/", "/compare", "/plans"):
        html = " ".join(client.get(path).text.split())

        assert "data-retire-banner" in html, path
        assert "Models are leaving soon" in html
        assert "<strong>GPT-5 Mini</strong> shuts down Dec 11, 2026 (in 3 days) &middot; successor: <strong>GPT-6.1 Terra</strong>" in html
        # gpt-5's own successor (gpt-6.2-sol) is not in the catalog, so it says so.
        assert "<strong>GPT-5</strong> shuts down Dec 11, 2026 (in 3 days) &middot; no successor named in this catalog" in html


def test_banner_names_three_and_points_to_the_radar_for_the_rest(client, monkeypatch):
    _pin(monkeypatch, date(2026, 12, 8))

    html = client.get("/compare").text

    assert html.count("<li><strong>") >= 3
    assert "Gemini 4 Argon" not in html.split("retire-banner-more")[0].split("retire-banner-list")[1]
    assert "+1 more in the catalog radar" in html


def test_the_result_page_carries_the_banner_too(client, monkeypatch):
    _pin(monkeypatch, date(2026, 12, 8))

    html = client.get("/recommend", params={"language": "ja", "budget": "low", "priority_1": "cost"}).text

    assert "data-retire-banner" in html
    assert 'data-key="gpt-5,gpt-5-mini,gpt-5-nano,gemini-4-argon"' in html


@pytest.mark.parametrize("path", ["/", "/compare", "/plans"])
def test_no_banner_when_nothing_is_due(client, monkeypatch, path):
    _pin(monkeypatch, date(2026, 10, 14))

    assert "data-retire-banner" not in client.get(path).text
