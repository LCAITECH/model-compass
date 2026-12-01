# Gemini 2.5 Flash

Dataset entry: [`dataset/models/gemini-2.5-flash.yaml`](../../dataset/models/gemini-2.5-flash.yaml)
Last verified: 2026-08-07

This document is not a second dataset. The YAML file above is the only
value the Decision Engine reads — this page is its audit trail: where
each value came from, and the reasoning behind every editorial call.
See [SCHEMA.md](../SCHEMA.md) for what each field means and the
Objective/Editorial distinction used throughout.

---

## Identity

| Field      | Value                |
|------------|-----------------------|
| `id`       | `gemini-2.5-flash`    |
| `name`     | Gemini 2.5 Flash      |
| `provider` | Google                |
| `version`  | `2.5`                 |
| `license`  | `proprietary`         |

## Capabilities `[Objective]`

| Field                | Value | Notes |
|-----------------------|-------|-------|
| `vision`               | true  | Input modalities: text, image, video, audio. |
| `audio`                | true  | Audio input supported; audio *generation* is not (see Cost note below — priced separately from text). |
| `image_generation`     | false | Explicitly listed as unsupported by the model card. |
| `tool_calling`         | true  | "Function calling" in Google's docs. |
| `structured_output`    | true  | |
| `json_mode`            | true  | Via `response_mime_type: application/json`. |

## Quality `[Editorial]`

| Field                    | Value       | Why |
|---------------------------|-------------|-----|
| `reasoning`                | `high`      | Marketed by Google as "our best price-performance model ... that require reasoning," with an explicit thinking-mode; not positioned as the top-tier reasoning model in Google's own lineup (that's Gemini 2.5 Pro), so `high` rather than `very_high`. |
| `coding`                   | `high`      | Consistent with general-purpose high-tier positioning; no coding-specific benchmark is treated as authoritative here, per `SCHEMA.md`'s rule that editorial fields aren't derived from benchmark scores. |
| `creative_writing`         | `medium`    | Flash-tier models are optimized for latency/cost over stylistic depth; judgment call, not a benchmark result. |
| `instruction_following`    | `high`      | Consistent with the model's positioning for high-volume, tool-using tasks, where reliable instruction following is a stated design goal. |

## Languages

| Field              | Value |
|----------------------|-------|
| `languages`           | `en, es, pt, fr, de, ja, zh, hi, ar, ru` |
| `language_quality`    | `en: very_high`; `es, pt, fr, de: high`; `ja, zh, hi, ar, ru: medium` |

Google does not publish an official per-model language list or
per-language quality rating (confirmed again during this verification
pass — the model page only lists documentation UI languages, not
generation languages). This list was curated from public usage and
general Gemini family documentation, same known gap logged in
[IMPLEMENTATION_NOTES.md, Iteration #1](../IMPLEMENTATION_NOTES.md#iteration-1).
Treat `language_quality` here as the project's editorial judgment, not
a value Google publishes directly.

## Operational `[Objective]`

| Field              | Value      |
|----------------------|------------|
| `context_window`      | 1,048,576  |
| `max_output`           | 65,536     |

Confirmed directly against the official model card.

## Cost `[Objective]`

| Field                    | Value  |
|----------------------------|--------|
| `input_per_million`         | $0.30  |
| `output_per_million`        | $2.50  |

Confirmed directly against Google's pricing page (standard tier,
text/image/video input). Two nuances the schema doesn't capture, noted
here rather than worked around in the dataset:

- **Audio input is priced separately**, at $1.00 per 1M tokens, not
  $0.30. `SCHEMA.md`'s `cost.input_per_million` doesn't distinguish by
  modality, so the dataset entry uses the text rate — the dataset
  is not wrong, just less granular than Google's actual price list.
- Google also offers **batch** ($0.15 in / $1.25 out) and **priority**
  ($0.54 in / $4.50 out) tiers. The dataset value reflects the
  standard, non-batch, non-priority tier, since that's the default a
  developer hits first.

## Ecosystem `[Editorial]`

| Field                | Value    | Why |
|------------------------|----------|-----|
| `integration_ease`      | `high`   | Standard REST/SDK access via the Gemini API, no waitlist, broad client library support. |
| `maturity`              | `stable` | Generally available, not marked preview/experimental on Google's own model listing. |

---

## Access

Standard Gemini API — Google AI Studio and Vertex AI — at the pricing
in `cost.*` above. No other access surface checked for this entry.

**Free access (`access.has_free_access`):** `true`. Google's own Gemini
API pricing page lists this model's standard input/output as "Free of
charge" under the free tier — confirmed directly against
`aistudio.google.com/docs/pricing`, 2026-08-09.

**How to access:**

1. Sign in with a Google account.
2. Open [Google AI Studio](https://aistudio.google.com/) — a project
   and API key are created automatically for new users.
3. Accept the Gemini API Terms of Service.
4. Copy the API key, or generate one manually at
   `aistudio.google.com/apikey`.
5. Install a Gemini SDK (e.g. `pip install -U google-genai`) and set
   the key as an environment variable to start making calls.

**Billing and subscription:** no billing account and no credit card
required for the Free Tier — confirmed directly against Google's
official billing docs: *"New accounts begin on the Free Tier, which
allows access to certain models in the Gemini API and AI Studio, up to
the models' free tier rate limits."* Upgrading to a Paid Tier requires
linking a billing account and a minimum $10 prepayment; not required to
use this model on the Free Tier.

### Rate limits

**Documented (Google, official):** Google defines rate limits along
three dimensions — RPM (requests/minute), TPM (tokens/minute), RPD
(requests/day) — applied per project (not per API key), varying by
model and usage tier. Google does not publish a fixed public table of
these values; active limits are only viewable per-account in Google AI
Studio. Source: `aistudio.google.com/docs/rate-limits`.

**Observed — Free Tier, one Google AI Studio project, 2026-08-09:**

| Limit | Value |
|---|---|
| Requests/minute | 5 |
| Tokens/minute | 250K |
| Requests/day | 20 |

Observed in one Google AI Studio project on the date above — not a
universal specification. Limits are project- and account-dependent and
may change; verify your own active limits in Google AI Studio before
relying on this number.

**Data policy:** Free Tier requests may be used by Google to improve
its products — confirmed directly against Google's official pricing
page ("Content used to improve our products: Yes" for the Free Tier;
the Paid Tier explicitly states the opposite).

**2026-10-14, access restricted to existing users (Iteration #29):** Google's [Gemini deprecations](https://aistudio.google.com/docs/deprecations) page now says access to the 2.5 models is limited "to users who have actively used them in the past". They are "not deprecated" and keep being served, but new projects are pointed to 3.5 Flash-Lite or 3.8 Flash. A developer starting today may not be able to use this model. Not modeled yet: `lifecycle.status` stays `active` and the access route is unchanged, by owner decision (recorded as a first instance).

**2026-10-15, modeled as `restricted`:** by owner decision, `lifecycle.status` is now `restricted` (SCHEMA.md, Lifecycle), so the engine no longer recommends this model; it is listed among the exclusions with the reason. `replacement` is `gemini-3.8-flash`, the project owner's per-model pick from Google's general advice (Google names no successor per model).

**2026-11-03, deprecated, shutdown December 1, 2026:** Google's [release notes](https://aistudio.google.com/docs/changelog) of November 2, 2026 say "`gemini-2.5-flash` is deprecated and is no longer available to select in Google AI Studio. Effective December 1, 2026, all API requests to `gemini-2.5-flash` will automatically route to `gemini-3.5-flash-lite`" and are billed at that model's rates. The [deprecations page](https://aistudio.google.com/docs/deprecations) (the Gemini API docs moved from ai.google.dev to aistudio.google.com, and the old URLs redirect) lists the shutdown date as "December 1, 2026" and the recommended replacement as `gemini-3.5-flash-lite`. The same page says its table dates are "the earliest possible dates" a model might be retired; the release note gives December 1 as the date requests start routing. `lifecycle.status` is now `deprecated` and `shutdown_date` is `2026-12-01`. `replacement` stays `gemini-3.8-flash`, the owner's pick under Iteration #29, until the owner decides whether to follow Google's `gemini-3.5-flash-lite`.

**2026-11-03, successor follows Google (owner decision):** the owner decided to follow the successor Google names. `replacement` is now `gemini-3.5-flash-lite`, the model the [deprecations page](https://aistudio.google.com/docs/deprecations) gives as the recommended replacement and the one requests route to from December 1, 2026 (it was `gemini-3.8-flash`, the owner's pick under Iteration #29). `shutdown_date` stays `2026-12-01` until the owner decides how to read the deprecations table's "earliest possible dates" (Iteration #41). The same day, this file's Gemini API source links moved from ai.google.dev to their aistudio.google.com/docs equivalents.

**2026-11-06, deprecated:** Google's deprecations page now says `gemini-2.5-flash` is deprecated, no longer selectable in AI Studio, and that on 2026-12-01 API requests route to `gemini-3.5-flash-lite` and are billed at that model's rates. The table's shutdown date is 2026-12-01 and its recommended replacement is `gemini-3.5-flash-lite`. `status` is `deprecated`, `shutdown_date` is that date, and `replacement` is `gemini-3.5-flash-lite`, replacing the 2026-10-15 owner pick.

**2026-12-01, shut down and removed from the dataset:** Google's [deprecations page](https://aistudio.google.com/docs/deprecations), re-read 2026-12-01, lists `gemini-2.5-flash` with shutdown date "December 1, 2026" and recommended replacement `gemini-3.5-flash-lite`: "Effective December 1, 2026, the endpoint automatically routes API requests to `gemini-3.5-flash-lite`." The shutdown date has been reached, so `dataset/models/gemini-2.5-flash.yaml` and its access route (`gemini-2.5-flash-direct-api`) are removed (`CATALOG_BOT.md`, section 4). This page stays as the record of the entry; it is no longer loaded by the engine.

## Sources

- [Gemini API pricing](https://aistudio.google.com/docs/pricing) — cost fields, free/paid tier data-policy distinction.
- [Gemini API models index](https://aistudio.google.com/docs/models) — model listing, endpoint identifier.
- [Gemini 2.5 Flash model card](https://aistudio.google.com/docs/models/gemini-2.5-flash) — capabilities, context window, max output, knowledge cutoff.
- [Gemini API rate limits](https://aistudio.google.com/docs/rate-limits) — RPM/TPM/RPD definitions and per-project/per-model behavior.
- [Gemini API billing](https://aistudio.google.com/docs/billing) — Free vs. Paid Tier requirements.
- [Gemini API quickstart](https://aistudio.google.com/docs/get-started) — access setup steps.
- Google AI Studio rate-limit dashboard (`aistudio.google.com/rate-limit`) — one project's observed Free Tier limits, 2026-08-09. Account-specific, not a public document — see caveat above.

All accessed 2026-08-07 (identity/capabilities/cost/quality fields) or
2026-08-09 (Access expansion above), official Google documentation
only — no third-party aggregators, per the dataset sourcing rule in
`AGENTS.md`
and the drift this rule was written to avoid
([IMPLEMENTATION_NOTES.md, Iteration #2](../IMPLEMENTATION_NOTES.md#iteration-2)).

## Verification result

No drift found. Every `[Objective]` field in `dataset/models/gemini-2.5-flash.yaml`
matches the current official documentation exactly as of the date
above. `[Editorial]` fields were re-read against current positioning,
not re-scored — they remain the project's own judgment calls.
