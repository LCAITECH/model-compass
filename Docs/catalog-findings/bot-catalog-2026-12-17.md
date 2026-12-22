# Findings — bot/catalog-2026-12-17

Run: 2026-12-17 12:50 (UTC-3) · base: `main` at 923ad62
Files in this branch:
- `dataset/access_routes/google/gemini-4-neon-ai-studio.yaml` (caveat, `consulted_at`, source comment)
- `dataset/access_routes/meta/muse-spark-1.3-direct-api.yaml` (caveat, `source_url`, `consulted_at`, source comment)
- `dataset/models/muse-spark-1.3.yaml` (source comment only; `cost.*` unchanged)
- `Docs/models/gemini-4-neon.md` (dated note under the AI Studio route; the rest untouched)
- `Docs/models/muse-spark-1.3.md` (dated notes under Cost, free access and Sources; the rest untouched)
- `Docs/access-guides/google.md` (dated sentence in `google#ai-studio` and its sources line)
- `Docs/access-guides/meta.md` (dated note in `meta#direct-api` and its sources line)
- `Docs/catalog-findings/bot-catalog-2026-12-17.md` (new, this file)

## Objective changes
| Entry | Field | `main` → new | Source URL | Exact words on the page |
|---|---|---|---|---|
| route `gemini-4-neon-ai-studio` | `evidence.caveat` | "Included with Google AI Pro and both Ultra tiers, with the highest limits on Ultra. Not available on the Free plan. …" → "Included with a paid Google AI Pro subscription and both Ultra tiers, with the highest limits on Ultra. Free trials and promotional or partner-bundled Google AI Pro offers do not include it: they get Gemini 4 Hydrogen and standard AI Studio models instead. Not available on the Free plan. …" | https://aistudio.google.com/docs/google-ai-plans | Overview table, AI Pro: "Access to Gemini 4 Neon, Gemini Nano Banana 3, Lyria 4, and Lyria 3.5 on paid plans. Free trials and promotional/partner-bundled offers include Gemini 4 Hydrogen and standard AI Studio models". New section "Frontier model access on trial and promotional plans": "Access to frontier models in Google AI Studio requires a paid Google AI Pro or Google AI Ultra subscription (or a paid Gemini API key where supported). Users on free trials or promotional/partner-bundled Google AI Pro offers (and family members on those plans) continue to have access to Gemini 4 Hydrogen and standard AI Studio models." Notes: "Gemini 4 Neon and select image, video, music, and speech models require a paid Google AI Pro or Google AI Ultra subscription (or a paid Gemini API key where supported)." |
| route `muse-spark-1.3-direct-api` | `evidence.caveat` | "…The cheaper muse-spark-1.3-contributor id ($0.10/$0.20) is the same model with permission for Meta to train future models on your prompts and outputs.…" → "…The cheaper Contributor-mode id, muse-spark-1.3-contributor, was removed from Model API on December 16, 2026, and requests to it fail; Standard mode is the only mode on Model API. Contributor mode remains available only with a Muse Code subscription.…" | https://dev.meta.ai/docs/pricing-rate-limits | "Contributor mode is no longer available on Model API" · "The Contributor-mode variants of Muse Spark, muse-spark-1.3-contributor and muse-spark-1.2-contributor, were removed from Model API and Muse Code pay-as-you-go on December 16, 2026, and requests to them fail. Muse Spark 1.3 and 1.2 remain available in Standard mode" · "Every model on this page is available in Standard mode, and on Model API it's the only mode." · "Contributor mode is available only in Muse Code, with a subscription." |
| route `muse-spark-1.3-direct-api` | `evidence.source_url`, `consulted_at` | `https://dev.meta.ai/docs/models`, 2026-10-15 → `https://dev.meta.ai/docs/pricing-rate-limits`, 2026-12-17 | https://dev.meta.ai/docs/pricing-rate-limits | the page that carries the change above |

No price, limit, lifecycle or plan value changes. Muse Spark 1.3 Standard mode is still "Cached input $0.15 · Input $1.25 · Output $4.25" per 1M tokens. The Neon AI Studio route's `eligibility` still lists `google-ai-pro`, `google-ai-ultra-5x` and `google-ai-ultra-20x`; the trial restriction is in the caveat.

## Lifecycle and dated facts
None. No shutdown or introductory-price date is reached today.

## Editorial (judgment, needs the owner's OK)
None.

## Not included, and why
- OpenAI help article "Understanding ChatGPT and Codex shared usage limits" (https://help.openai.com/en/articles/20001625-understanding-chatgpt-and-codex-usage-limits, "Updated: 12 hours ago") adds a table: "Plus · Five-hour and weekly", "Pro 100, Pro 200, and Pro 500 · Weekly only", "Business Standard · Five-hour and weekly", "Business Premium · Weekly only". Still no allowance sizes and no price change. "A plan's usage limit is never stored as a number" (`CATALOG_BOT.md` section 5), so no plan field changes. Review log row of 2026-12-06 (No change) recorded the shared token-based allowance; the table is new detail about limit windows, but nothing in the catalog stores it.
- Google changelog, December 16, 2026: Gemini Live 1 (`gemini-live-1`) GA and Gemini Live Duplex 1 (`gemini-live-duplex-1`). Live audio models, outside text/code scope.
- Meta pricing and models pages add Muse Video 2 (`muse-video-2.0`, $0.08 per second) and Muse Image 2 (`muse-image-2.0`). Video and image models, outside scope.
- Mistral release notes, December 17, 2026: "Workflows General Availability" (Studio). No model, price or plan change.
- Anthropic release notes: OpenTelemetry export out of beta, sign in with Claude beta, Rust SDK beta, tag breakdowns. No model, price, limit or plan change.
- OpenAI changelog and deprecations: the self-serve fine-tuning API "shut down" on December 15, 2026; webhook endpoints API. No catalog model affected; GPT-4o shutdown still "Jan 14, 2027".
- Alibaba Model Studio pricing (Last Updated Dec 17, 2026): only omni/audio and video billing wording and 4K HDR video rows changed. Qwen prices unchanged: `qwen4-max` International $1.5 / $4.5, `qwen4-35b-a3b` $0.06 / $0.36, `qwen3.8-max` $2 / $6, `qwen3.8-flash` $0.15 / $0.47, `qwen3.7-plus` original $0.4 / $1.6, `qwen3.7-flash` $0.030 / $0.130 (up to 32K).
- Google One plans page: the student-offer banner was replaced by a "Gemini agent" banner; plan prices unchanged ($19.99 Pro, Ultra as before).

## Owner decision needed
- Gemini Decision 2 (`gemini-decision-2`): review log row of 2026-12-16, "Not admitted": "Its model page (raw HTML, 2026-12-16) gives calibrated probabilities as the only output, with 0 output tokens, so it has no text output to compare. The owner can still make an exception." The model page is unchanged today; no new evidence, not raised again.
- Antigravity Gemini Team plans: review log row of 2026-12-16, "Outside scope": "team and business plans, Antigravity Gemini Team among them". The pricing page is unchanged today ("Starting at $20 USD", "Rolling out"); no new evidence.
- Gemini 4 Carbon in AI Studio: the plans page now says frontier models need "a paid Google AI Pro or Google AI Ultra subscription", and the trial sentence names "Google AI Pro offers". Carbon requires Ultra in AI Studio, and the page does not say whether an Ultra trial counts. The Carbon AI Studio caveat is left unchanged.

## Already on main / already reviewed
- GPT-6.1 Terra on ChatGPT Free, GPT-6.2 Sol, Qwen4-Max, Gemini 4 Neon admitted: on `main` (923ad62, Iteration #56); review log rows of 2026-12-16.
- Muse Ember 1.1 at $0.07 / $0.35 and Gemini 4 Argon removed: on `main` (4bb326d, b0b148c); review log rows of 2026-12-16.
- Antigravity routes for Gemini 4 Neon and Carbon already say "a paid plan, or a trial on eligible premium devices"; unchanged and still matching Antigravity's models page.

## Tests
On `main` 923ad62: `377 passed, 5 warnings`.
On this branch: `377 passed, 5 warnings`.

## Suggested wording (optional)
Changelog: "catalog(2026-12-17): Gemini 4 Neon in AI Studio requires a paid Google AI Pro or Ultra subscription (trials and promotional Pro offers excluded); Muse Spark 1.3 route no longer offers the Contributor-mode id, removed from Model API on 2026-12-16. Caveats and docs only; no price, lifecycle or count changes."

## Run of 2026-12-21 (added to this live branch; `main` is still 923ad62)

### Objective changes
None applied. No existing entry's price, limit, plan or lifecycle changed on the providers' own pages.

### Owner decision needed (new, not in the review log)
- **Gemini Helium (`gemini-helium`)**, new Google model, GA on December 18, 2026. Not admitted: the editorial fields (quality, language_quality, ecosystem) need the owner's judgment and there is no evidence in the official pages to rate them. Objective facts, so the decision is quick:
  - Changelog (https://aistudio.google.com/docs/changelog.md, December 18, 2026): "Gemini Helium (`gemini-helium`) generally available (GA)... on both the free and paid tiers in Google AI Studio and the Gemini API... Succeeding `gemini-4-hydrogen`".
  - Pricing (https://aistudio.google.com/docs/pricing.md): Standard, paid tier $1.50 input / $7.50 output per 1M tokens; free tier "Free of charge" (so `has_free_access` would be true on the API; the Gemini app/plans page also lists it on Free).
  - Model page (https://aistudio.google.com/docs/models/gemini-helium.md): input text, image, video, audio and documents; output text; context 1,048,576; max output 65,536 default per request, up to 1,048,576 shared across the unified context; function calling, structured outputs, code execution, computer use supported; implicit caching only; thinking levels minimal to xhigh; stable id `gemini-helium`.
  - Deprecations (https://aistudio.google.com/docs/deprecations.md): row `gemini-helium`, December 18, 2026, "No shutdown date announced". `gemini-4-hydrogen` shows no shutdown date or deprecation today, so it stays.
  - Cloud: Google Cloud Model Garden pricing lists Gemini Helium at $1.50 / $7.50 (https://cloud.google.com/model-garden/pricing); Antigravity and Google One plans pages now name Helium on their entry tiers. No route written.
- **Mistral 5 Flash and Mistral 5 Nano**, new open-weight models, "Public Preview" (release notes of December 21, 2026: "Mistral 5 Nano and Mistral 5 Flash in Public Preview"). Not admitted: their model pages (https://docs.mistral.ai/models/mistral-5-flash and .../mistral-5-nano) give ids `mistral-5-flash` / `mistral-5-nano`, 1M context, 256K max output, 422B (24B active) and 95B (6.7B active) parameters, Mistral Ecosystem Open Weight License, but the fetched HTML carries no per-token price and the pricing page has no Mistral 5 row. A field with no official source keeps the model out (section 2). Will re-check daily. Owner may also want a policy on Public Preview models.
- **Naming**: Google's own pages now write "Gemini Carbon", "Gemini Neon", "Gemini Hydrogen" (the "4" was dropped from display names: models page, pricing, changelog, plans, Google One in all locales). Model codes are unchanged (`gemini-4-carbon`, `gemini-4-neon`, `gemini-4-hydrogen`). The catalog `name` still says "Gemini 4 ...". Not changed here; renaming is a display decision for the owner.

### Not included
- Alibaba Model Studio pricing: peak window redefined (now 9:00-12:00 and 14:00-18:00 Mon-Fri UTC+8, weekends and Chinese holidays off-peak) and a request-body size limit added to the regions page. The catalog stores no Qwen peak/off-peak rates; no change.
- Meta pricing: Muse Realtime Voice ($0.02 per minute session time) and a free code-execution pilot until 2027-01-15; voice is out of scope, code execution has no field. Token prices unchanged.
- OpenAI: GPT-Live-1.2 (voice, live video), model pages' "Cloud providers" tables not shown today; no text-model price, limit or retirement change.
- Anthropic release notes of December 17 and 18 (Enterprise Frontier Safeguards, MCP images beta, TLS P-384 change): no model, price, limit or plan change. Rate-limit page changed wording only.
- Mistral: Voxtral 3.1 audio family (out of scope).
- Google: TTS shutdown dates moved to January 30, 2027 (speech models, out of scope).
- ChatGPT pricing fetched in CLP (geo-dependent currency), no USD change visible; Claude pricing page layout only.
- Digests: Gmail ath had only the "X Crypto and AI Trends Digest" of 18, 19 and 20 December (crypto-focused, no AI model, price or plan lead) and all three end with "Continue reading" (still cut off). No "AI News Digest" email since the last run, and none from today.

## Run of 2026-12-22 (added to this live branch; `main` is still 923ad62)

Run: 2026-12-22 (UTC-3) · base: `main` at 923ad62 · previous head of this branch: 275ae4a
Files changed in this run:
- `dataset/models/claude-opus-5-6.yaml` (new)
- `dataset/models/claude-sonnet-5-6.yaml` (new)
- `dataset/access_routes/anthropic/claude-opus-5-6-direct-api.yaml`, `-aws-bedrock`, `-gcp-vertex`, `-azure-foundry`, `-claude-subscription` (new)
- `dataset/access_routes/anthropic/claude-sonnet-5-6-direct-api.yaml`, `-aws-bedrock`, `-gcp-vertex`, `-azure-foundry` (new)
- `Docs/models/claude-opus-5-6.md`, `Docs/models/claude-sonnet-5-6.md` (new)
- `tests/test_loader.py` (count 49 → 51, two ids in `EXPECTED_IDS`)
- `tests/test_access_loader.py` (routes 121 → 130, direct-API models 49 → 51)
- `Docs/catalog-findings/bot-catalog-2026-12-17.md` (this section)

`Docs/IMPLEMENTATION_NOTES.md` on `main` has no "not admitted" note for Claude Opus 5.6 or Claude Sonnet 5.6, and neither has a `dataset/models/{id}.yaml` on `main`.

### Objective changes
| Entry | Field | `main` → new | Source URL | Exact words on the page |
|---|---|---|---|---|
| `claude-opus-5-6` (new) | identity, price, context, output | absent → $4.00 / $20.00 per MTok, 1M context, 128K max output | https://platform.claude.com/docs/en/models/opus-5-6/overview | "Released December 21, 2026." · "Model ID: `claude-opus-5-6`" · "Context window: 1M tokens · Max output: 128K tokens · Input pricing: $4 / MTok · Output pricing: $20 / MTok" |
| `claude-sonnet-5-6` (new) | identity, price, context, output | absent → $2.00 / $10.00 per MTok, 1M context, 128K max output | https://platform.claude.com/docs/en/models/sonnet-5-6/overview | "Released December 21, 2026." · "Input $2 / MTok" · "Output $10 / MTok" · "Context window 1M tokens" · "Max output 128K tokens" |
| `claude-opus-5-6` | `access.has_free_access` | → `false` | https://claude.com/pricing | Models table: "Opus" row, Free "No", Pro/Max/Ultra "Yes" |
| `claude-sonnet-5-6` | `access.has_free_access` | → `true` (free consumer plan, Iteration #32) | https://www.anthropic.com/claude/sonnet | "Anyone can chat with Claude using Sonnet 5.6 on Claude.ai, available on web, iOS, and Android." |
| routes of `claude-opus-5-6` | Bedrock, Google Cloud, Foundry, subscription | new | see `Docs/models/claude-opus-5-6.md` | AWS card: "Model launch date: December 21, 2026", "Model lifecycle: Active"; Google Cloud: "Model ID claude-opus-5-6", "Launch stage: Generally available"; Microsoft: "claude-opus-5-6", "Hosted on Anthropic infrastructure: GA"; Opus page: "Opus 5.6 is available on Claude for Pro, Max, Ultra, and Team users, and for Enterprise users whose organization has it turned on." |
| routes of `claude-sonnet-5-6` | Bedrock, Google Cloud, Foundry | new | see `Docs/models/claude-sonnet-5-6.md` | AWS card: "Model launch date: December 21, 2026", "Model lifecycle: Active"; Google Cloud: "Model ID claude-sonnet-5-6", "Launch stage: Generally available"; Microsoft: "claude-sonnet-5-6", "Hosted on Azure: GA", "Hosted on Anthropic infrastructure: GA" |

No existing entry's price, limit or plan changed. No access guide needed an update (the Anthropic guide describes each access path, not individual models).

### Lifecycle and dated facts
| Entry | Field | `main` → new | Source URL | Exact words on the page |
|---|---|---|---|---|
| `claude-opus-5-6` | `lifecycle` | → `active`, release 2026-12-21, shutdown `null`, replacement `null` | https://platform.claude.com/docs/en/about-claude/model-deprecations | "claude-opus-5-6 · Active · N/A · Not sooner than December 21, 2027" (a floor, not a shutdown date) |
| `claude-sonnet-5-6` | `lifecycle` | → `active`, release 2026-12-21, shutdown `null`, replacement `null` | https://platform.claude.com/docs/en/about-claude/model-deprecations | "claude-sonnet-5-6 · Active · N/A · Not sooner than December 21, 2027" |
| `claude-opus-5-5`, `claude-sonnet-5-5` | `lifecycle` | unchanged (`active`) | https://platform.claude.com/docs/en/about-claude/model-deprecations | "claude-opus-5-5 · Active · N/A · Not sooner than September 22, 2027"; "claude-sonnet-5-5 · Active · N/A · Not sooner than September 28, 2027" |
| `claude-opus-4-5` | `replacement` | unchanged (`claude-opus-5-5`) | https://platform.claude.com/docs/en/about-claude/model-deprecations | Recommended replacement now reads "claude-opus-5-6 or claude-opus-5-5": "Move to Claude Opus 5.6. If your organization can't meet that model's data retention requirement, move to Claude Opus 5.5 instead." See Owner decision needed. |

### Editorial (judgment, needs the owner's OK)
| Entry | Field | Proposed | Reasoning | Compared with its predecessor |
|---|---|---|---|---|
| `claude-opus-5-6` | `quality` | reasoning, coding, instruction_following `very_high`; creative_writing `high` | Judgment. Anthropic's Opus page: "our most intelligent Opus model yet", "a step up from Opus 5.5 on complex engineering work". The scale stops at `very_high` (Iteration #27), and the overview still puts Claude Fable 5.2 above it "for demanding reasoning and long-horizon agentic work". | Same as `claude-opus-5-5`, which is already at the ceiling on the first three. |
| `claude-opus-5-6` | `language_quality` | en, es `very_high`; pt, fr, de, ja, zh `high`; hi, ar, ru `medium` | Judgment. The overview only says "All current models support text and image input, text output, multilingual capabilities, and tool use." | Same as `claude-opus-5-5`; curated Claude language set (Iteration #1). |
| `claude-opus-5-6` | `ecosystem` | integration_ease `high`, maturity `stable` | Judgment. In the public model catalog, "Active (latest)", on the Claude API and the clouds. Breaking API changes versus 5.5 do not change the Messages API itself. | Same as `claude-opus-5-5`. |
| `claude-sonnet-5-6` | `quality` | reasoning, coding, instruction_following `very_high`; creative_writing `high` | Judgment. Same positioning as 5.5, "The best combination of speed and intelligence"; "built for well-scoped coding, agent, and enterprise workloads". Nothing official supports a different tier. | Same as `claude-sonnet-5-5`, already at the ceiling. |
| `claude-sonnet-5-6` | `language_quality` | as Opus 5.6 above | Judgment, no per-language claim. | Same as `claude-sonnet-5-5`. |
| `claude-sonnet-5-6` | `ecosystem` | integration_ease `high`, maturity `stable` | Judgment. Public catalog, "Active (latest)". | Same as `claude-sonnet-5-5`. |

### Not included, and why
- OpenAI pricing (`oa_pricing_md`): new rows `gpt-6.2-cyber` (short context $40 / $200, long $80 / $300), labeled "Cyber — Trusted Access: Daybreak"; changelog Dec 21: "Organizations approved for GPT-6.2 Cyber can use the Responses API". Gated Trusted Access models stay out (review log rows of 2026-10-19 and 2026-11-06). New rows `gpt-6.3-astra-law` ($8 / $40 short, $16 / $60 long; promotional pricing "through March 31, 2027"): legal configurations, outside scope (review log rows of 2026-12-12 and 2026-12-16). GPT-6 Cyber model page wording changed ("available to all API organizations with Daybreak Red"), still gated.
- OpenAI changelog: new "What's new" panel and navigation items; the only new dated entry is GPT-6.2 Cyber (Dec 21). Rate-limit guide: retry guidance for 429 errors rewritten; no limit value for a catalog model.
- Mistral pricing: new Mistral Vibe "Max" plan, "$71.99 /mo", "5x Pro's usage in Vibe". The catalog has no Mistral subscription plans, so no plan field changes. Banner "Mistral Discovery".
- Meta pricing, models, Ember and coding pages: navigation adds "Cloud providers"; pricing adds `muse-image-2.0` and `muse-video-2.0` rate-limit rows. Image and video, out of scope.
- Alibaba: newly released models of 2026-12-22 is `happyoyster-1.5-adventure` (world model, per call/second), out of scope; `wan2.7-image` Japan price row (image). `qwen3.7-flash` model page now shows its 32k–256k ($0.10/$0.40) and 256k–1M ($0.20/$0.80) tiers, which the YAML comment already records; International ≤32k stays $0.03/$0.13. `qwen3.7-plus` adds a Japan scope ($0.4/$1.6 ≤256k); the stored International price is unchanged. Qwen4-Max-Preview page unchanged: "qwen4-max-preview is retired."; no extension or GA announced.
- Antigravity: Antigravity Mobile announced; models table plan availability unchanged (Neon and Carbon on Pro and Ultra, not Free/Plus); Orchestrator default executor is now Gemini Helium. No catalog field.
- Google One about page (`gone_about`): Ultra card now shows the 5x and 20x options; embedded prices unchanged (Pro 19.99, Ultra 99.99 / 199.99). `sub_gone` changed language from Spanish to English only.
- Google AI Studio plans page (unchanged since 12-21) now says trials and promotional Pro offers get "Gemini Helium, Gemini Hydrogen, and standard AI Studio models". The Neon AI Studio caveat on this branch says trials "get Gemini 4 Hydrogen and standard AI Studio models instead"; still true, only incomplete. Not changed.
- Anthropic release notes, other items of December 21: Claude Academy enrollments in the Admin API, thinking titles beta, fast mode for Opus 5.6 on Google Cloud. No catalog field. Rate-limit page: Opus 5.6 and 5.5 share limits; no stored field.
- Claude plans: claude.com/pricing plan prices unchanged (Pro $20 monthly / $17 annual, Max $100, Ultra $200; "5x Pro usage", "10x Pro usage"; API credits $100 on Max, $200 on Ultra). The model price table now lists Opus 5.6 and Sonnet 5.6, and adds Opus 5.5 and Sonnet 5.5 below at the same prices. Support article on Fable plans: wording about ended launch offers only. Max plan article unchanged. Max credits article: FAQ list reordered only.
- DeepSeek pages unchanged.

### Owner decision needed
- Editorial ratings of `claude-opus-5-6` and `claude-sonnet-5-6` (table above) are the bot's judgment.
- `claude-opus-4-5.replacement`: Anthropic now recommends "claude-opus-5-6 or claude-opus-5-5". The stored `claude-opus-5-5` is still one of the two named, so it was left unchanged; choosing between them is the owner's.
- Gemini Helium: still waiting for the owner's decision (section of 2026-12-21). Model page re-read today, no change in substance.
- Mistral 5 Flash and Mistral 5 Nano: the 2026-12-21 section said the model pages carry no per-token price. That is not right: the page HTML embeds the model's pricing data, and it was already there on 2026-12-21 (same pages, unchanged text today). https://docs.mistral.ai/models/mistral-5-flash: `"pricing"` Input `priceUsd` 0.21, Cached input 0.025, Output 0.6, unit "/M Tokens". https://docs.mistral.ai/models/mistral-5-nano: Input 0.105, Cached input 0.0125, Output 0.3, "/M Tokens". Both `"status":"publicPreview"`, `releasedAt` 2026-12-17. The pricing page https://mistral.ai/pricing/ still has no Mistral 5 row. Not admitted here: the prices are not shown in the visible page text, both are Public Preview, and the editorial ratings need the owner. New evidence for the owner to decide.
- Gemini Decision 2 and Antigravity Gemini Team plans: no new evidence.

### Already on main / already reviewed
- GPT-6.2 Cyber: gated, already reviewed on 2026-10-19 ("Gated models stay out"), and GPT-6 Cyber again on 2026-11-06.
- GPT-6.3 Astra for Law: legal configurations, already reviewed on 2026-12-16 ("healthcare and law configurations ... Outside scope").
- Gemini Helium and Mistral 5 Flash/Nano: reported on this branch on 2026-12-21, waiting for the owner (Mistral prices corrected above).
- Qwen4-Max-Preview retired: watch closed; page unchanged.

### Tests
Full `pytest` in the worktree: `5 failed, 374 passed, 5 warnings`. [tests red]. The failures are ranking/explainer counts that change because two models were added; the tests were left untouched:
- `tests/test_explainer_also_strong.py::test_also_strong_options_is_not_capped_at_max_alternatives`: `assert len(recommendation.also_strong_options) == 16` → `assert 18 == 16`.
- `tests/test_explainer_alternatives_outranked.py::test_excluded_models_carry_their_disqualification_reasons`: excluded set has extra items `'claude-sonnet-5-6'`, `'claude-opus-5-6'`.
- `tests/test_explainer_alternatives_outranked.py::test_total_qualifying_and_alternative_ranks`: `assert recommendation.total_qualifying == 37` → `assert 39 == 37`.
- `tests/test_explainer_alternatives_outranked.py::test_outranked_models_get_ranked_and_include_priority_dimensions`: `assert len(recommendation.outranked) == 33` → `assert 35 == 33`.
- `tests/test_whatif.py::test_headline_when_the_winner_changes_and_the_top_reshuffles`: headline says "instead of 35" where the test expects "instead of 33".

### Could not verify
- support.google.com Google AI Plus, Pro and Ultra help pages (`gplus_support`, `gpro_support`, `gultra_support`): today's snapshot is the "unusual traffic" check page (HTTP 429). Retried after a pause: still HTTP 429. Google plan prices were checked on the Google One plans pages and the AI Studio plans page instead.

### Suggested wording (optional)
Changelog: "catalog(2026-12-22): admit Claude Opus 5.6 ($4/$20) and Claude Sonnet 5.6 ($2/$10), released 2026-12-21, with direct API, Bedrock, Google Cloud and Foundry routes and a Claude subscription route for Opus 5.6. Five explainer tests count the new models and need updating by the owner."
