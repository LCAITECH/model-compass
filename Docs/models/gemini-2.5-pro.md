# Gemini 2.5 Pro

Dataset entry: [`dataset/models/gemini-2.5-pro.yaml`](../../dataset/models/gemini-2.5-pro.yaml)
Last verified: 2026-08-11 (Quality section re-audited; everything else last touched 2026-08-07)

See [README.md](README.md) for what this document is (and isn't) and
the sourcing rule it follows.

---

## Identity

| Field      | Value              |
|------------|--------------------|
| `id`       | `gemini-2.5-pro`   |
| `name`     | Gemini 2.5 Pro     |
| `provider` | Google             |
| `version`  | `2.5`              |
| `license`  | `proprietary`      |

## Capabilities `[Objective]`

| Field                | Value | Notes |
|-----------------------|-------|-------|
| `vision`               | true  | Input modalities: audio, images, video, text, PDF. |
| `audio`                | true  | Audio input confirmed; audio generation is not supported (output is text-only). |
| `image_generation`     | false | Explicitly listed as unsupported. |
| `tool_calling`         | true  | Confirmed. |
| `structured_output`    | true  | Confirmed. |
| `json_mode`            | true  | Confirmed — same platform-wide Gemini API feature (`response_mime_type: application/json`) verified for `gemini-2.5-flash`, not model-specific. |

## Quality `[Editorial]`

| Field                    | Value       | Why |
|---------------------------|-------------|-----|
| `reasoning`                | `very_high` | **Re-evaluated 2026-08-11**, replacing the prior purely-positional justification (this was the weakest-sourced entry in the catalog). Google's own technical report: *"Gemini 2.5 Pro is our most capable model yet, achieving SoTA performance on frontier coding and reasoning benchmarks"* ([Gemini 2.5 technical report](https://storage.googleapis.com/deepmind-media/gemini/gemini_v2_5_report.pdf), p.1); also *"our most intelligent thinking model, exhibiting strong reasoning and code capabilities"* ([model card](https://aistudio.google.com/docs/models/gemini-2.5-pro)). Value unchanged, now properly sourced. |
| `coding`                   | `very_high` | Same technical report: *"excels at producing interactive web applications, is capable of codebase-level understanding."* Also Google Cloud's Vertex AI blog: *"now among the world's best models for coding"* ([source](https://cloud.google.com/blog/products/ai-machine-learning/gemini-2-5-pro-flash-on-vertex-ai)). Value unchanged, now properly sourced. |
| `creative_writing`         | `high`      | Technical report, p.18: *"Gemini 2.5 Pro is not just a useful coding and writing assistant, but excels at a wide range of complex tasks, ranging from those relevant for education to creative expression."* Model-specific but a secondary mention among many capabilities, not a best-in-class writing claim — consistent with `high`, not `very_high`. Value unchanged, now properly sourced. |
| `instruction_following`    | `high`      | **Changed 2026-08-11**, was `very_high`. No official Google source (ai.google.dev, blog.google, cloud.google.com, deepmind.google) makes an explicit best-in-class/flagship-tier instruction-following claim for this model specifically. The closest lead — *"we have focused on improving helpfulness / instruction following (IF)"* (technical report, p.21) — describes a generation-wide refusal-reduction effort (2.5 Pro and Flash together), not a superiority claim, and doesn't meet the bar the other three dimensions above do. |

## Languages

Not independently reconfirmed this pass. Reused the same curated set
as `gemini-2.5-flash` (same provider, same known gap — Google doesn't
publish a per-model language list, see
[IMPLEMENTATION_NOTES.md, Iteration #1](../IMPLEMENTATION_NOTES.md#iteration-1)).

## Operational `[Objective]`

| Field              | Value      |
|----------------------|------------|
| `context_window`      | 1,048,576  |
| `max_output`           | 65,536     |

Confirmed directly against the official model card.

## Cost `[Objective]`

| Field                    | Value (≤200k tokens) | Value (>200k tokens) |
|----------------------------|-------------------------|--------------------------|
| `input_per_million`         | $1.25                   | $2.50                    |
| `output_per_million`        | $10.00                  | $15.00                   |

Confirmed directly against Google's pricing page. **This is a real
schema friction, not just a footnote**: `SCHEMA.md`'s `cost.*` fields
assume one price per model, but Gemini 2.5 Pro genuinely has two,
switching at the 200k-token prompt threshold. The dataset entry uses
the ≤200k tier since that's what a typical request hits first — logged
formally in
[IMPLEMENTATION_NOTES.md, Iteration #5](../IMPLEMENTATION_NOTES.md#iteration-5),
since this is the second or third time a single-price-per-model
assumption hasn't matched a provider's actual pricing (see also the
audio-pricing note on `gemini-2.5-flash.md` and the cache-pricing note
on `claude-sonnet-5.md`).

## Ecosystem `[Editorial]`

| Field                | Value    | Why |
|------------------------|----------|-----|
| `integration_ease`      | `high`   | Same Gemini API surface as 2.5 Flash. |
| `maturity`              | `stable` | Generally available. |

---

## Access

Standard Gemini API — Google AI Studio and Vertex AI — at the pricing
in `cost.*` above. No other access surface checked for this entry.

**Free access (`access.has_free_access`):** `false`. Google's own
Gemini API pricing page marks this model's free-tier rows "Not
available" — "Free of charge" is listed only for the Priority tier
input, not standard usage — confirmed directly against
`aistudio.google.com/docs/pricing`, 2026-08-09.

**2026-10-14, access restricted to existing users (Iteration #29):** Google's [Gemini deprecations](https://aistudio.google.com/docs/deprecations) page now says access to the 2.5 models is limited "to users who have actively used them in the past". They are "not deprecated" and keep being served, but new projects are pointed to 3.5 Flash-Lite or 3.8 Flash. A developer starting today may not be able to use this model. Not modeled yet: `lifecycle.status` stays `active` and the access route is unchanged, by owner decision (recorded as a first instance).

**2026-10-15, modeled as `restricted`:** by owner decision, `lifecycle.status` is now `restricted` (SCHEMA.md, Lifecycle), so the engine no longer recommends this model; it is listed among the exclusions with the reason. `replacement` is `null`: Google's advice names only Flash and Flash-Lite models, none of them a Pro successor. The AI Studio subscription route was removed: no plan page names this model.

**2026-11-03, deprecated, shutdown December 1, 2026:** Google's [release notes](https://aistudio.google.com/docs/changelog) of November 2, 2026 say "`gemini-2.5-pro` is deprecated and is no longer available to select in Google AI Studio. Effective December 1, 2026, all API requests to `gemini-2.5-pro` will automatically route to `gemini-3.8-flash`" and are billed at that model's rates. The [deprecations page](https://aistudio.google.com/docs/deprecations) (the Gemini API docs moved from ai.google.dev to aistudio.google.com, and the old URLs redirect) lists the shutdown date as "December 1, 2026" and the recommended replacement as `gemini-3.8-flash`. The same page says its table dates are "the earliest possible dates" a model might be retired; the release note gives December 1 as the date requests start routing. `lifecycle.status` is now `deprecated` and `shutdown_date` is `2026-12-01`. `replacement` stays `null`, the owner's pick under Iteration #29, until the owner decides whether to follow Google's `gemini-3.8-flash`.

**2026-11-03, successor follows Google (owner decision):** the owner decided to follow the successor Google names. `replacement` is now `gemini-3.8-flash`, the model the [deprecations page](https://aistudio.google.com/docs/deprecations) gives as the recommended replacement and the one requests route to from December 1, 2026 (it was `null` under Iteration #29, when Google named no Pro successor). `shutdown_date` stays `2026-12-01` until the owner decides how to read the deprecations table's "earliest possible dates" (Iteration #41). The same day, this file's Gemini API source links moved from ai.google.dev to their aistudio.google.com/docs equivalents.

**2026-11-06, deprecated:** Google's deprecations page now says `gemini-2.5-pro` is deprecated, no longer selectable in AI Studio, and that on 2026-12-01 API requests route to `gemini-3.8-flash` and are billed at that model's rates. The table's shutdown date is 2026-12-01 and its recommended replacement is `gemini-3.8-flash`. `status` is `deprecated`, `shutdown_date` is that date, and `replacement` is `gemini-3.8-flash`.

**2026-12-01, shut down and removed from the dataset:** Google's [deprecations page](https://aistudio.google.com/docs/deprecations), re-read 2026-12-01, lists `gemini-2.5-pro` with shutdown date "December 1, 2026" and recommended replacement `gemini-3.8-flash`: "Effective December 1, 2026, the endpoint automatically routes API requests to `gemini-3.8-flash`." The shutdown date has been reached, so `dataset/models/gemini-2.5-pro.yaml` and its access route (`gemini-2.5-pro-direct-api`) are removed (`CATALOG_BOT.md`, section 4). This page stays as the record of the entry; it is no longer loaded by the engine.

## Sources

- [Gemini 2.5 Pro model card](https://aistudio.google.com/docs/models/gemini-2.5-pro) — capabilities, context window, max output, knowledge cutoff (January 2025).
- [Gemini API pricing](https://aistudio.google.com/docs/pricing) — cost fields, including the 200k-token pricing tier.
- [Gemini 2.5 technical report (PDF)](https://storage.googleapis.com/deepmind-media/gemini/gemini_v2_5_report.pdf) — quality dimension evidence, 2026-08-11 pass.
- [Vertex AI: Gemini 2.5 Pro/Flash blog post](https://cloud.google.com/blog/products/ai-machine-learning/gemini-2-5-pro-flash-on-vertex-ai) — coding-positioning quote, 2026-08-11 pass.

Objective fields accessed 2026-08-07; Quality section re-accessed
2026-08-11, official Google documentation only in both passes.

## Verification result

New dataset entry (2026-08-07), not a re-verification at that time.
All objective fields confirmed against official documentation. One
real schema gap surfaced and logged (tiered pricing) rather than
worked around silently.

**2026-08-11 re-audit** (this was flagged as the weakest-sourced
Quality section in the entire 26-model catalog — every dimension's
justification was purely positional, with no actual Google quote):
`reasoning`, `coding`, and `creative_writing` all held up under fresh
research and now carry real citations, values unchanged.
`instruction_following` did not — no first-party source supports
`very_high` specifically for this model, so it moved to `high`.
