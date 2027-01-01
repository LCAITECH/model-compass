# Findings — bot/catalog-2027-01-01

Run: 2027-01-01 12:45 (UTC-3) · base: main at ab64d5c
Files in this branch:
dataset/models/gemini-3.6-flash.yaml
dataset/models/gemini-3.7-flash.yaml
dataset/models/gemini-3.8-flash.yaml
dataset/access_routes/google/gemini-3.7-flash-direct-api.yaml
dataset/access_routes/google/gemini-3.8-flash-direct-api.yaml
Docs/models/gemini-3.6-flash.md
Docs/models/gemini-3.7-flash.md
Docs/models/gemini-3.8-flash.md
Docs/catalog-findings/bot-catalog-2027-01-01.md

## Objective changes
| Entry | Field | main → new | Source URL | Exact words on the page |
|---|---|---|---|---|
| gemini-3.6-flash | cost.input_per_million | 0.75 → 1.50 | https://aistudio.google.com/docs/pricing | "$1.50 starting January 1, 2027." |
| gemini-3.6-flash | cost.output_per_million | 3.75 → 7.50 | https://aistudio.google.com/docs/pricing | "$7.50 starting January 1, 2027." |
| gemini-3.8-flash | cost.input_per_million | 0.75 → 1.50 | https://aistudio.google.com/docs/pricing | "$1.50 starting January 1, 2027." |
| gemini-3.8-flash | cost.output_per_million | 3.75 → 7.50 | https://aistudio.google.com/docs/pricing | "$7.50 starting January 1, 2027." |
| gemini-3.7-flash | cost.input_per_million | 0.75 → 1.50 | https://deepmind.google/models/model-cards/gemini-3-7-flash/ | "For 3.6 and 3.7 Flash, introductory price expires on December 31, 2026. Starting January 1, 2027, $1.50/1M input tokens and $7.50/1M output tokens will apply." |
| gemini-3.7-flash | cost.output_per_million | 3.75 → 7.50 | https://deepmind.google/models/model-cards/gemini-3-7-flash/ | same footnote |
| gemini-3.7-flash route gemini-3.7-flash-direct-api | evidence.caveat | dropped "Introductory price until 2026-12-31." | https://aistudio.google.com/docs/pricing | The introductory window ended on 2026-12-31. |
| gemini-3.8-flash route gemini-3.8-flash-direct-api | evidence.caveat | dropped "Introductory price until 2026-12-31, per Google's announcement." | https://aistudio.google.com/docs/pricing | The introductory window ended on 2026-12-31. |

## Lifecycle and dated facts
| Entry | Field | main → new | Source URL | Exact words on the page |
|---|---|---|---|---|
| gemini-3.6-flash | cost.effective_until / cost.reverts_to | "2026-12-31" and 1.50/7.50 → removed | https://aistudio.google.com/docs/pricing | "$0.75 through December 31, 2026." / "$1.50 starting January 1, 2027." |
| gemini-3.7-flash | cost.effective_until / cost.reverts_to | "2026-12-31" and 1.50/7.50 → removed | https://deepmind.google/models/model-cards/gemini-3-7-flash/ | "introductory price expires on December 31, 2026. Starting January 1, 2027, $1.50/1M input tokens and $7.50/1M output tokens will apply." |
| gemini-3.8-flash | cost.effective_until / cost.reverts_to | "2026-12-31" and 1.50/7.50 → removed | https://aistudio.google.com/docs/pricing | "$0.75 through December 31, 2026." / "$1.50 starting January 1, 2027." |

gemini-3.7-flash stays deprecated. Google's deprecations page: "gemini-3.7-flash is no longer available in Google AI Studio; the endpoint is not shutting down and automatically routes API requests to gemini-3.8-flash".

## Editorial (judgment, needs the owner's OK)
None.

## Not included, and why
- AWS Bedrock model cards now list Moonshot AI "Kimi K3.2 Flash". Moonshot is not a catalog provider, and a hosting platform is the owner's call. Not added.
- Page diffs since 2026-12-31 are otherwise copyright years (2026 → 2027), navigation labels ("OpenAI Researcher API", "Log in"), and relative "Updated" timestamps. No other catalog price, rate limit, plan or retirement changed.
- Other catalog model prices re-read today match main: OpenAI standard rates (gpt-6.3-astra $8/$40, gpt-6.2-sol $2/$10, gpt-5.6-sol $5/$30, gpt-4o $2.50/$10), Anthropic (Fable 5.2 $8/$40, Opus 5.6 $4/$20, Sonnet 5.6 $2/$10, Haiku 5.5 $0.10), DeepSeek peak rates (Flash $0.30/$1.20, Pro $1.32/$3.96), Alibaba International (qwen4-max $1.50/$4.50, qwen3.8-max $2/$6, qwen4-35b-a3b $0.06/$0.36, qwen3.8-flash $0.15/$0.47, qwen3.7-flash $0.03/$0.13 up to 32K, qwen3.7-plus original $0.40/$1.60).
- Plan list prices unchanged: Claude Pro $20 monthly, Max $100, Ultra $200; Google AI Plus $4.99, Pro $19.99, Ultra 5x $99.99, Ultra 20x $199.99; ChatGPT Plus $20, Pro 100/200/500 $100/$200/$500.

## Owner decision needed
None new. Pending items already logged on 2026-12-22 (Gemini Helium, Mistral 5 Flash and Nano, Google dropping the "4" from display names, claude-opus-4-5 replacement wording) have no new official evidence today.

## Already on main / already reviewed
- bot/catalog-2026-12-25 was applied by hand on main (Iteration #59). This branch starts fresh from main ab64d5c.
- The 2027-01-01 price of Gemini 3.6/3.7/3.8 Flash is not in Docs/CATALOG_NEWS_LOG.md.

## Tests
20 failed, 361 passed, 3 warnings

The date alarm tests/test_catalog_dates.py passes after the price update. The failures are tests that still expect the introductory price or the ranking it produced. They are not count tests, so they were left unchanged (CATALOG_BOT.md section 6).

- tests/test_catalog_notices.py::test_new_and_introductory_price_badges_carry_their_dates: AttributeError: 'NoneType' object has no attribute 'ends'
- tests/test_catalog_notices.py::test_catalog_lists_new_releases_and_promos_soonest_first: AssertionError: assert [] == ['gemini-3.6-flash', 'gemini-3.8-flash']
- tests/test_catalog_notices.py::test_landing_shows_the_ticker_and_the_radar: assert "Gemini 3.8 Flash" in html and "78" in html
- tests/test_catalog_notices.py::test_result_page_dock_explains_the_winners_introductory_price: assert "Gemini 3.8 Flash costs $0.75 / $3.75 per 1M tokens until Dec 31, 2026" in html
- tests/test_catalog_notices.py::test_compare_header_carries_the_badges: assert "mc-badge-new" in html and "mc-badge-promo" in html
- tests/test_evaluator_scoring.py::test_gemini_3_8_flash_wins_on_reasoning_even_with_cost_dampened: AssertionError: assert 'deepseek-v4-pro' == 'gemini-3.8-flash'
- tests/test_evaluator_scoring.py::test_reasoning_priority_picks_the_strongest_reasoning_model: AssertionError: assert 'deepseek-v4-pro' == 'gemini-3.8-flash'
- tests/test_explainer_also_strong.py::test_also_strong_options_is_not_capped_at_max_alternatives: AssertionError: assert 'deepseek-v4-pro' == 'gemini-3.8-flash'
- tests/test_explainer_also_strong.py::test_also_strong_options_excludes_close_score_but_unfair_quality_gap: AssertionError: assert 'qwen3.7-flash' == 'gemini-3.8-flash'
- tests/test_explainer_also_strong.py::test_also_strong_options_includes_a_close_score_similar_quality_model: AssertionError: assert 'deepseek-v4-pro' == 'gemini-3.8-flash'
- tests/test_graph_data.py::test_dated_facts_become_marks_on_the_dot: AssertionError: assert '' == 'Dec 31, 2026'
- tests/test_loader.py::test_gemini_3_6_flash_has_introductory_price_reversion: AssertionError: assert 1.5 == 0.75
- tests/test_web_budget.py::test_pricing_shows_introductory_price_reversion_note: assert "Introductory price, in effect until Dec 31, 2026" in response.text
- tests/test_web_compare.py::test_introductory_price_is_noted_on_the_cell: assert (None is not None)
- tests/test_web_compare_sections.py::test_a_recent_release_is_marked_new_and_an_intro_price_counts_down: AssertionError: assert 'None scheduled' == 'Intro price ... Dec 31, 2026'
- tests/test_web_compare_sections.py::test_monthly_amount_section_shows_both_bounds_and_the_price_to_come: AssertionError: assert '13.3M tokens' == '26.7M tokens'
- tests/test_whatif.py::test_headline_when_the_winner_changes_and_the_top_reshuffles: AssertionError: winner text is DeepSeek, expected Gemini
- tests/test_whatif.py::test_headline_when_nothing_changes: AssertionError: DeepSeek V4 Pro is the winner, expected Gemini 3.8 Flash
- tests/test_whatif.py::test_nearby_changes_that_give_a_different_winner: at index 0, reasoning first is DeepSeek V4 Pro, expected Gemini 3.8 Flash
- tests/test_whatif.py::test_nearby_changes_flag_a_practically_tied_winner: at index 0, DeepSeek V4 Pro != Gemini 3.8 Flash

## Suggested wording (optional)
Changelog: catalog(2027-01-01): Gemini 3.6 Flash, 3.7 Flash and 3.8 Flash move from the introductory $0.75/$3.75 to $1.50/$7.50, and the ended introductory-price fields are removed.
