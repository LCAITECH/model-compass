# Findings — bot/catalog-2026-12-12

Run: 2026-12-12 10:30 (UTC-3) · base: `main` at 15d773d
Files in this branch:
- `dataset/models/gpt-6-3-astra.yaml` (new)
- `dataset/access_routes/openai/gpt-6-3-astra-direct-api.yaml` (new)
- `dataset/access_routes/openai/gpt-6-3-astra-chatgpt-subscription.yaml` (new)
- `Docs/models/gpt-6-3-astra.md` (new)
- `Docs/catalog-findings/bot-catalog-2026-12-12.md` (new, this file)
- `tests/test_loader.py` (counts only: 46 → 47 models, `gpt-6-3-astra` added to `EXPECTED_IDS`)
- `tests/test_access_loader.py` (counts only: 112 → 114 routes, 46 → 47 direct-API models)

## Objective changes
| Entry | Field | `main` → new | Source URL | Exact words on the page |
|---|---|---|---|---|
| `gpt-6-3-astra` | entry | absent → new model file | https://developers.openai.com/api/docs/models/gpt-6.3-astra | "Model ID: `gpt-6.3-astra`" |
| `gpt-6-3-astra` | `name`, `version`, `provider`, `license` | — → "GPT-6.3 Astra", "6.3", OpenAI, `proprietary` | https://developers.openai.com/api/docs/models/gpt-6.3-astra | "GPT-6.3 Astra" (page title) |
| `gpt-6-3-astra` | `capabilities.vision` | — → `true` | https://developers.openai.com/api/docs/models/gpt-6.3-astra | "Image Input only" |
| `gpt-6-3-astra` | `capabilities.audio` | — → `true` | https://developers.openai.com/api/docs/models/gpt-6.3-astra | "Audio Input only"; "In the Responses API, you can send audio directly" |
| `gpt-6-3-astra` | `capabilities.image_generation` | — → `false` | https://developers.openai.com/api/docs/models/gpt-6.3-astra | "Output Text" (image generation appears only as a Responses API tool) |
| `gpt-6-3-astra` | `capabilities.tool_calling` | — → `true` | https://developers.openai.com/api/docs/models/gpt-6.3-astra | "Function calling Supported" |
| `gpt-6-3-astra` | `capabilities.structured_output`, `json_mode` | — → `true`, `true` | https://developers.openai.com/api/docs/models/gpt-6.3-astra | "Structured outputs Supported" (`json_mode` curated, as for the other OpenAI entries) |
| `gpt-6-3-astra` | `languages`, `language_quality` | — → curated GPT-6 set | — (no official per-model list) | OpenAI models index: "All latest OpenAI models support text and image input, text output, multilingual capabilities, and vision." |
| `gpt-6-3-astra` | `operational.context_window` | — → 1050000 | https://developers.openai.com/api/docs/models/gpt-6.3-astra | "1,050,000 context window" |
| `gpt-6-3-astra` | `operational.max_output` | — → 128000 | https://developers.openai.com/api/docs/models/gpt-6.3-astra | "128,000 max output tokens" |
| `gpt-6-3-astra` | `cost.input_per_million` / `cost.output_per_million` | — → 8.00 / 40.00 | https://developers.openai.com/api/docs/pricing | "gpt-6.3-astra \| $8.00 \| $40.00 \| $0.40 \| $10.00 \| $20.00 \| $16.00 \| $60.00 \| $0.80 \| $20.00 \| $40.00" (Standard table: short-context input, output, cached input, ...) |
| `gpt-6-3-astra` | long-context price (not stored, Iteration #24) | — | https://developers.openai.com/api/docs/models/gpt-6.3-astra | "Above 272,000 input tokens, long-context rates apply to the entire request. Standard input costs $16, cached input costs $0.80, and output costs $60 per million tokens." |
| `gpt-6-3-astra` | `access.has_free_access` | — → `false` | https://chatgpt.com/pricing | "Plan: Free, Feature: GPT-6.3 Astra, No"; "Plan: Go, Feature: GPT-6.3 Astra, No" |
| `gpt-6-3-astra` | access route, direct API | absent → `gpt-6-3-astra-direct-api` (`api_billing_linked`) | https://developers.openai.com/api/docs/changelog | "GPT-6.3 Astra is available in the Responses API and Chat Completions for complex coding, visual design, and research." |
| `gpt-6-3-astra` | access route, ChatGPT subscription | absent → `gpt-6-3-astra-chatgpt-subscription` (Plus and the three Pro plans) | https://chatgpt.com/pricing | "Plan: Plus, Feature: GPT-6.3 Astra, Yes"; "Plan: Pro, Feature: GPT-6.3 Astra, Expanded" |
| `gpt-6-3-astra` | rate limits (prose only) | — | https://developers.openai.com/api/docs/models/gpt-6.3-astra | Rate limits table: Build 5,000 RPM / 1,000,000 TPM; Launch 10,000 / 4,000,000; Grow 15,000 / 40,000,000 |

## Lifecycle and dated facts
| Entry | Field | `main` → new | Source URL | Exact words on the page |
|---|---|---|---|---|
| `gpt-6-3-astra` | `lifecycle.status` | — → `active` | https://developers.openai.com/api/docs/deprecations | Not listed on the deprecations page (checked 2026-12-12). |
| `gpt-6-3-astra` | `lifecycle.release_date` | — → "2026-12-11" | https://developers.openai.com/api/docs/changelog | "Dec 11" · "GPT-6.3 Astra is available in the Responses API and Chat Completions for complex coding, visual design, and research." |
| `gpt-6-3-astra` | `lifecycle.shutdown_date` | — → `null` | https://developers.openai.com/api/docs/deprecations | Not listed on the deprecations page. |
| `gpt-6-3-astra` | `lifecycle.replacement` | — → `null` | https://developers.openai.com/api/docs/deprecations | Not listed on the deprecations page. |
| `gpt-6-3-astra` | `cost.effective_until` | — → absent | https://developers.openai.com/api/docs/pricing | No introductory price or end date is stated for `gpt-6.3-astra`. |
| `gpt-6-astra` | lifecycle | unchanged (`active`) | https://developers.openai.com/api/docs/deprecations | Not listed. The changelog only says "See how to migrate from GPT-6.2 Astra". |

## Editorial (judgment, needs the owner's OK)
| Entry | Field | Proposed | Reasoning | Compared with its predecessor |
|---|---|---|---|---|
| `gpt-6-3-astra` | `quality.reasoning` | `very_high` | Model page: "Our flagship model for your hardest projects", "State-of-the-art intelligence". The scale stops at `very_high`. | `gpt-6-astra`: `very_high`. Same. |
| `gpt-6-3-astra` | `quality.coding` | `very_high` | Model page: "GPT-6.3 Astra is a reasoning model for complex coding, visual design, and research." | `gpt-6-astra`: `very_high`. Same. |
| `gpt-6-3-astra` | `quality.creative_writing` | `high` | OpenAI names "visual design", not writing; no creative-writing claim. | `gpt-6-astra`: `high`. Same. |
| `gpt-6-3-astra` | `quality.instruction_following` | `very_high` | Model page: "It can follow your project’s conventions, check its work, and try a different approach when a check fails." | `gpt-6-astra`: `very_high`. Same. |
| `gpt-6-3-astra` | `language_quality` | en `very_high`; es, pt, fr, de `high`; ja, zh, hi, ar, ru `medium` | Curated GPT-6 set (Iteration #1), no per-model evidence. | `gpt-6-astra`: identical. |
| `gpt-6-3-astra` | `ecosystem.integration_ease` | `high` | Same API surface as the GPT-6 family: Responses, Chat Completions, Batch. | `gpt-6-astra`: `high`. Same. |
| `gpt-6-3-astra` | `ecosystem.maturity` | `stable` | Listed under "Featured models" in OpenAI's public models index and on the pricing page, with the standard usage tiers and no preview label. | `gpt-6-astra`: `stable`. Same. |

The predecessor on `main` is `gpt-6-astra` ($10/$50). OpenAI presents
GPT-6.3 Astra as the successor of GPT-6.2 Astra, which is not on `main`.

## Not included, and why
- `gpt-6.3-astra-healthcare`: a healthcare configuration for eligible customers, not a separate general model. Changelog: "Eligible customers can now use Healthcare model configurations for GPT-6.3 Astra, GPT-6.1 Terra, and GPT-6 Luna in the Responses API." Same for `gpt-6.1-terra-healthcare`, `gpt-6-luna-healthcare`, the `*-healthcare` and `*-law` configurations of other models, and `gpt-rosalind-*` (approved organizations only).
- Cached input ($0.40), cache writes, Fast mode (2x), Batch (half), background completion windows, audio-token accounting, persistent reasoning (beta) and the `video_read` tool: no schema field.
- Long-context tier ($16 / $60 above 272K input tokens): not stored, Iteration #24.
- Google Cloud route: the model page lists "Google Cloud" with id `gpt-6.3-astra`, but a cloud route needs that cloud's own docs, and no GPT-6 entry on `main` has a cloud route.
- ChatGPT Go: Go says "No" for GPT-6.3 Astra, and the catalog has no Go plan.
- Persistent reasoning, video understanding and audio as products in themselves: features of this model, recorded in prose only.

## Owner decision needed
- OK the editorial ratings proposed above (all the same as `gpt-6-astra`).
- `gpt-6-2-astra` and `gpt-6-2-sol` are still only on the old, unapplied branch `bot/catalog-2026-11-16`. This branch does not touch that branch. If the owner applies GPT-6.2 later, the predecessor of GPT-6.3 Astra in the docs would be GPT-6.2 Astra.
- ChatGPT subscription route: added, because `chatgpt.com/pricing` names "GPT-6.3 Astra" with "Yes" on Plus and "Expanded" on Pro, the same pattern as the `gpt-6-astra` and `gpt-6-1-sol` routes. Drop it if the owner prefers direct API only.
- Two ranking tests fail because the new model is $48 blended (above the $30 "high" ceiling) and its curated language list has no "ko". They are left as they are, per `CATALOG_BOT.md` section 6; updating their expected sets is the owner's.

## Already on main / already reviewed
- `gpt-6-astra` ($10 / $50, 1,050,000 / 128,000) is on `main` and still matches OpenAI's pricing page.
- `gpt-5`, `gpt-5-mini` and `gpt-5-nano` removed on 2026-12-11: already on `main` (15d773d, Iteration #52).
- ChatGPT and Codex shared allowance (log row 2026-12-06, No change): not re-reported.

## Tests
`2 failed, 373 passed, 6 warnings in 5.02s` (`/workspace/mc-venv/bin/python -m pytest -q`). `origin/main` alone: `374 passed, 6 warnings`. The commit title carries `[tests red]`.

- `tests/test_evaluator.py::test_high_budget_excludes_the_very_high_cost_tier`:
  `AssertionError: assert {'claude-fabl...'gpt-6-astra'} == {'claude-fabl...'gpt-6-astra'}`, `Extra items in the left set: 'gpt-6-3-astra'`.
- `tests/test_explainer_alternatives_outranked.py::test_excluded_models_carry_their_disqualification_reasons`:
  `AssertionError: assert {'claude-fabl...pus-4-5', ...} == {'claude-fabl...pus-4-5', ...}`, `Extra items in the left set: 'gpt-6-3-astra'`.

Both are expected-set checks that list `gpt-6-astra` among the excluded models; the new entry joins them. Neither test was edited.
The 6 warnings are the existing date warnings of `tests/test_catalog_dates.py` (Muse Ember 1.1 on 2026-12-16, Gemini 4 Argon on 2026-12-15, Gemini 3.6–3.8 Flash on 2027-01-01) plus a Starlette deprecation warning.

## Suggested wording (optional)
- Changelog: `2026-12-12 — Admit GPT-6.3 Astra (`gpt-6-3-astra`): $8 / $40, 1,050,000 context, 128,000 max output, audio input in the Responses API, released 2026-12-11; direct API and ChatGPT Plus/Pro routes.`
- Iterations log: first OpenAI text model in the catalog with `audio: true`; the new modalities are not a signal to change the quality ratings, which stay at `gpt-6-astra`'s.
