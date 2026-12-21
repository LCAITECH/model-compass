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
