# Findings — bot/catalog-2026-12-15

Run: 2026-12-15 12:55 (UTC-3) · base: `main` at 7c4477c
Files in this branch:
- `dataset/models/gemini-4-argon.yaml` (removed)
- `dataset/access_routes/google/gemini-4-argon-direct-api.yaml` (removed)
- `dataset/access_routes/google/gemini-4-argon-ai-studio.yaml` (removed)
- `Docs/models/gemini-4-argon.md` (header line and a dated removal note; the rest untouched)
- `Docs/catalog-findings/bot-catalog-2026-12-15.md` (new, this file)
- `tests/test_loader.py` (counts only: 47 → 46 models, `gemini-4-argon` removed from `EXPECTED_IDS`)
- `tests/test_access_loader.py` (counts only: 114 → 112 routes, 47 → 46 direct-API models)

## Objective changes
| Entry | Field | `main` → new | Source URL | Exact words on the page |
|---|---|---|---|---|
| `gemini-4-argon` | entry | present → removed | https://aistudio.google.com/docs/deprecations | "`gemini-4-argon` is deprecated. Effective December 15, 2026, it will no longer be available to select in Google AI Studio." |
| `gemini-4-argon` | access routes `gemini-4-argon-direct-api`, `gemini-4-argon-ai-studio` | present → removed | https://aistudio.google.com/docs/deprecations | same callout |

## Lifecycle and dated facts
| Entry | Field | `main` → new | Source URL | Exact words on the page |
|---|---|---|---|---|
| `gemini-4-argon` | `lifecycle.shutdown_date` | "2026-12-15" → reached on 2026-12-15, entry removed (`CATALOG_BOT.md` section 4; `tests/test_catalog_dates.py` treats a shutdown as overdue on the shutdown date itself) | https://aistudio.google.com/docs/deprecations | Table, Gemini 4 models: "`gemini-4-argon` · October 13, 2026 · December 15, 2026 · `gemini-4-carbon` (`gemini-4-argon` is deprecated. Effective December 15, 2026, API requests will automatically route to `gemini-4-carbon`. Consider `gemini-4-neon` for faster responses.)" |
| `gemini-4-argon` | `lifecycle.replacement` | `gemini-4-carbon` (removed with the entry) | https://aistudio.google.com/docs/deprecations | "API requests to `gemini-4-argon` will automatically route to `gemini-4-carbon` at Gemini 4 Carbon rates." |
| `muse-ember-1.1` | `cost.*` (introductory $0/$0) | unchanged | https://dev.meta.ai/docs/pricing-rate-limits | "Muse Ember 1.1 (`muse-ember-1.1`) is free on Model API from December 8 until 11:59pm Pacific Time on December 15, 2026. After that, the rates below apply." `effective_until` 2026-12-15 is the last day the price holds, so the change is due from 2026-12-16. |

No other entry names `gemini-4-argon` as `replacement`.

## Editorial (judgment, needs the owner's OK)
None.

## Not included, and why
- DeepSeek V4.1 Flash snapshot `DeepSeek-V4.1-Flash-1214` (DeepSeek updates page, "Date: 2026-12-14"): "The API calling method and pricing remain unchanged — simply use `deepseek-flash`". No field changes. The YAML comments and `Docs/models/deepseek-v4-flash.md` still name the 1017 snapshot. Alibaba's Model Studio pricing and newly-released-models pages (Last Updated Dec 15, 2026) list `deepseek-v4.1-flash-1214` as a hosted third-party snapshot; hosting platforms and snapshots are not new entries.
- Meta: "Contributor mode on Model API ends December 16, 2026" for `muse-spark-1.3-contributor` and `muse-spark-1.2-contributor`. Contributor ids are not catalog entries (Iteration #33).
- OpenAI pricing page: "Fine-tuning is closed to new users. Starting December 15, 2026, you can't submit new self-serve fine-tuning jobs." No schema field.
- OpenAI deprecations page: the GPT-5, GPT-5 mini, GPT-5 nano, GPT-5 pro, o3 and o3-pro rows (shutdown Dec 11, 2026) moved from "Upcoming deprecations" to the past-shutdowns table. Already applied on `main` (Iteration #52).
- Google Model Garden pricing adds Gemini Transcribe 1 (speech). Outside text/code scope.
- Anthropic release notes, December 14, 2026: Plugins API out of beta; usage and cost by project tag. No model, price, limit or plan change.
- Antigravity plans page: rewording of the AI credit overages setting. No plan price change.
- ChatGPT Pro tiers help article rewritten ("Chat and Work are coming together on Pro", shared weekly allowance). Prices still $100 / $200 / $500; no plan value changes.
- Google's `.md` doc pages and the Google One pages changed markup or language only; same content.

## Owner decision needed
- 21 tests fail because they use `gemini-4-argon` as a fixture (compare pages, lifecycle sets, notices, retirement banner, excluded-models reasons). Per `CATALOG_BOT.md` section 6 they are left as they are; moving them to another model is the owner's call, as was done for the GPT-5 removal (Iteration #50/#52).
- `dataset/subscriptions/google/google-ai-plus.yaml` still says in `documented_exclusions`: "Gemini 4 Argon is not included (Google AI Pro and Ultra only, in the Gemini app, AI Studio and Antigravity)". Left unchanged; the owner may drop or reword it now that Argon is gone.

## Already on main / already reviewed
- Gemini 4 Argon deprecated, shutdown 2026-12-15, replacement Carbon: review log row of 2026-12-06 (Applied, Iteration #49). Today's change is the shutdown date being reached, which that row anticipated.
- DeepSeek V4.1 Flash 1214 snapshot: reported by the 2026-12-14 audit; no field change.

## Tests
On `main` 7c4477c before the change: `1 failed, 374 passed, 6 warnings` (`test_catalog_dates.py::test_no_dated_fact_in_the_dataset_has_passed`: "gemini-4-argon: shut down by its provider: remove it and its access routes (since 2026-12-15)").

On this branch: `21 failed, 353 passed, 6 warnings`. The date alarm passes. Failing tests, left unchanged:
- `tests/test_catalog_notices.py::test_new_and_introductory_price_badges_carry_their_dates` — `StopIteration`
- `tests/test_catalog_notices.py::test_retiring_lists_dated_shutdowns_first_then_routed_ones` — `assert ['gpt-4o', 'c...ni-3.7-flash'] == ['gemini-4-ar...5-flash', ...]`, "At index 0 diff: 'gpt-4o' != 'gemini-4-argon'"
- `tests/test_catalog_notices.py::test_result_page_dock_explains_the_winners_introductory_price` — `assert '6 models deprecated by their providers' in ...`
- `tests/test_explainer_alternatives_outranked.py::test_excluded_models_carry_their_disqualification_reasons` — "Extra items in the right set: 'gemini-4-argon'"
- `tests/test_lifecycle.py::test_the_real_dataset_marks_exactly_the_provider_deprecated_models` — "Extra items in the right set: 'gemini-4-argon'"
- `tests/test_lifecycle.py::test_every_model_in_the_real_dataset_has_a_sourced_release_date` — `KeyError: 'gemini-4-argon'`
- `tests/test_retirement_banner.py::test_banner_names_three_and_points_to_the_radar_for_the_rest` — `assert 'Mistral Large 3' not in ...`
- `tests/test_web_compare.py` (8 tests) and `tests/test_web_compare_sections.py` (6 tests) — `KeyError: 'gemini-4-argon'` (`ARGON = "gemini-4-argon"`)

## Suggested wording (optional)
Changelog: "catalog(2026-12-15): remove Gemini 4 Argon and its two access routes on its shutdown date. Google's deprecations page still gives December 15, 2026, with `gemini-4-carbon` as replacement. 46 models, 112 routes, 11 plans."
