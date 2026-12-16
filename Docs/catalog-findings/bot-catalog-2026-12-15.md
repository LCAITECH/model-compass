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

---

# Run 2026-12-16 (second run of this branch)

Run: 2026-12-16 12:50 (UTC-3) · base: `main` at 7c4477c · branch before this run: 28a921a
The branch has not been applied: `main` 7c4477c still holds `dataset/models/gemini-4-argon.yaml` and its two routes, and PR #12 is open. So this run adds to this branch (`CATALOG_BOT.md` section 1).
Files changed in this run:
- `dataset/models/muse-ember-1.1.yaml` (cost and its source comment)
- `dataset/access_routes/meta/muse-ember-1.1-direct-api.yaml` (caveat, `source_url`, `consulted_at`, source comments)
- `Docs/models/muse-ember-1.1.md` (two dated notes: rate limits under Operational, introductory price ended under Cost; the rest untouched)
- `Docs/catalog-findings/bot-catalog-2026-12-15.md` (this section)

## Objective changes
| Entry | Field | `main` → new | Source URL | Exact words on the page |
|---|---|---|---|---|
| `muse-ember-1.1` | `cost.input_per_million` | 0.00 → 0.07 | https://dev.meta.ai/docs/pricing-rate-limits | "Muse Ember 1.1 (`muse-ember-1.1`) rates:" · "Cached input $0.002" · "Input $0.07" · "Output $0.35" |
| `muse-ember-1.1` | `cost.output_per_million` | 0.00 → 0.35 | https://dev.meta.ai/docs/pricing-rate-limits | same table |
| `muse-ember-1.1` route `muse-ember-1.1-direct-api` | `evidence.caveat` | "…Free from December 8 until 11:59pm Pacific Time on December 15, 2026; after that, $0.07 input and $0.35 output per million tokens, the same rate at any context length. Limited to 150 requests per minute and 3,000,000 tokens per minute, per team.…" → "…$0.07 input and $0.35 output per million tokens, the same rate at any context length. Limited to 3,000 requests per minute and 4,000,000 tokens per minute, per team.…" | https://dev.meta.ai/docs/pricing-rate-limits | Rate-limit table: "`muse-ember-1.1` · 3,000 · 4,000,000" (on 2026-12-15: 150 · 3,000,000). "Rate limits apply per team, not per API key". |

The schema has no rate-limit field (`SCHEMA.md`, Access: rate-limit detail "stays in prose"), so the new limits are recorded in the route caveat, its comments, the model YAML comment and `Docs/models/muse-ember-1.1.md`. `access.has_free_access` stays `false`.

## Lifecycle and dated facts
| Entry | Field | `main` → new | Source URL | Exact words on the page |
|---|---|---|---|---|
| `muse-ember-1.1` | `cost.effective_until` | "2026-12-15" → removed | https://dev.meta.ai/docs/pricing-rate-limits | The note "Muse Ember 1.1 is free through December 15" / "Muse Ember 1.1 (`muse-ember-1.1`) is free on Model API from December 8 until 11:59pm Pacific Time on December 15, 2026. After that, the rates below apply. While it's free, `muse-ember-1.1` is rate limited to 150 RPM and 3,000,000 TPM." is on the page saved 2026-12-15 and gone from the page read 2026-12-16. Nothing extends the offer. |
| `muse-ember-1.1` | `cost.reverts_to` | 0.07 / 0.35 → removed (now the current price) | https://dev.meta.ai/docs/pricing-rate-limits | "Input $0.07" · "Output $0.35" |
| `muse-ember-1.1` | research post (context) | — | https://research.meta.ai/blog/muse-ember-1.1 | "Free through December 15." "After a week, it's priced at $0.07 per million input tokens and $0.35 per million output tokens, 30% below Muse Ember 1.0, with no premium for long prompts." "Same price at every prompt length; cached input $0.002 per million." |

## Editorial (judgment, needs the owner's OK)
None.

## Not included, and why
- Gemini 4 Carbon and Gemini 4 Neon now show a "Contributor" tier on Google's pricing page ("The Gemini API Contributor Tier is invite-only and gives you 50% off Standard token rates."), at $2.00/$10.00 and $1.50/$7.50. Gemini 4 Hydrogen's Contributor tier (a private preview, "Free of charge" on the free tier, $0.75/$3.75 paid) is gone from the page. No changelog entry announces it. The catalog stores the Standard price; no stored value changes. Left out.
- Gemini Decision 2 (`gemini-decision-2`), released December 15, 2026 (changelog, deprecations page: "December 15, 2026 · No shutdown date announced"). Pricing: Free tier "Free of charge", paid "$0.10" input, output "Not applicable (0 output tokens)". Not added: see "Owner decision needed".
- Antigravity "Gemini Team plans" on https://antigravity.google/pricing/: "Starting at $20 USD · Per seat per month billed annually. Get 5x more usage with Team Premium starting at $100." · "Rolling out" · footnote 2: "If billed monthly rather than annually, Gemini Team Standard is $25 per seat per month and Gemini Team Premium is $125 per seat per month." Also a business "Pay as you go" with "$0 seat fee". Business plans are not in the catalog's 11 plans; not added (owner's call).
- Google Model Garden pricing lists "Gemini Decision 2 (Preview)" ($0.10 input Global). Same item as above.
- Google Cloud model versions: `gemini-live-2.5-flash-native-audio` retirement moved from December 13, 2026 to March 31, 2027. Live audio model, outside text/code scope.
- Lyria 4 GA, Lyria RealTime shut down, Google One pages now show Lyria 4, Pillowfort added to Google One help pages. Music and games, outside scope.
- Meta: "Contributor mode on Model API ends December 16, 2026" (8am PT). Contributor ids are not entries (Iteration #33).
- Alibaba Model Studio pricing (Last Updated Dec 16, 2026): `kimi-k3.1-pro-prime` and `glm-5.3-prime` rows added, and the newly-released list adds the hosted `deepseek-v4.1-flash-1017` and `kimi-k3`. Third-party hosted models and snapshots; no Qwen change.
- OpenAI rate-limits guide reworded (organization/project limits, Costs API, Live API ramp). No limit value for a catalog model changed. OpenAI pricing `.md` moved its short/long-context note; prices unchanged. ChatGPT Plus and Pro help articles rewritten; prices still $20 and $100/$200/$500.
- Anthropic release notes, December 15 and 16, 2026: API tracing coverage, sandbox restrictions, Terraform provider. No model, price, limit or plan change.
- DeepSeek and Mistral pages: no content change (footer or navigation only).

## Owner decision needed
- Gemini Decision 2: a new model, outside the text-and-code scope unless the owner makes the same one-off exception as for Gemini Decision 1 (commit `2a98fc2` on `bot/catalog-2026-11-12`, "owner's scope exception"; that entry is not on `main`). Decision 1's model page now says "Looking for the latest version? See Gemini Decision 2", and Decision 1 has no shutdown date.
- Antigravity Gemini Team plans (Rolling out): whether business plans belong in the catalog.
- Still open from 2026-12-15: 21 tests use `gemini-4-argon` as a fixture; `dataset/subscriptions/google/google-ai-plus.yaml` still names Argon in `documented_exclusions`. Both unchanged.
- New with this run: 5 tests expected `muse-ember-1.1` to be the cheapest model or to carry the introductory-price promo while it was $0. Now that it is $0.07/$0.35, `qwen3.7-flash` is the cheapest. Left unchanged (section 6); moving them is the owner's call.

## Already on main / already reviewed
- Muse Ember 1.1 free through 2026-12-15, then $0.07/$0.35: review log row of 2026-12-09 (Applied, Iteration #51). What is new is the end date being reached and the page dropping the free note, which `CATALOG_BOT.md` section 4 requires acting on.
- Gemini 4 Argon deprecated, shutdown 2026-12-15: review log row of 2026-12-06 (Applied, Iteration #49). Removal is in commit 28a921a of this branch.

## Tests
On this branch before this run (2026-12-16): `22 failed, 352 passed, 5 warnings` (the 21 Argon-fixture failures plus `tests/test_catalog_dates.py::test_no_dated_fact_in_the_dataset_has_passed`: "muse-ember-1.1: introductory price ended: set cost.* to cost.reverts_to (since 2026-12-16)").

After this run: `26 failed, 348 passed, 5 warnings`. The date alarm passes. The 21 Argon-fixture failures are the same as on 2026-12-15. Five failures are new, all because the $0 price is gone; left unchanged:
- `tests/test_catalog_notices.py::test_catalog_lists_new_releases_and_promos_soonest_first` — `assert [p.model.id for p in notices.promos] == ["muse-ember-1.1", "gemini-3.6-flash", "gemini-3.8-flash"]`, "At index 0 diff: 'gemini-3.6-flash' != 'muse-ember-1.1'"
- `tests/test_evaluator_scoring.py::test_cost_priority_picks_the_cheapest_qualifying_model` — `assert 'qwen3.7-flash' == 'muse-ember-1.1'`
- `tests/test_explainer_alternatives_outranked.py::test_alternatives_get_honest_standout_reasons_or_none` — `assert 'qwen3.7-flash' == 'muse-ember-1.1'`
- `tests/test_explainer_reasons.py::test_cost_priority_explains_the_cheapest_model_and_its_weaknesses` — `assert 'qwen3.7-flash' == 'muse-ember-1.1'`
- `tests/test_web_alternatives.py::test_recommend_omits_also_strong_options_when_the_winner_is_unmatched` — `assert 'Also strong options' not in ...`

## Suggested wording (optional)
Changelog: "catalog(2026-12-16): Muse Ember 1.1 moves from its free introductory price to $0.07/$0.35 after 2026-12-15; effective_until and reverts_to removed; route caveat and docs updated with Meta's new limits (3,000 RPM, 4M TPM)."
