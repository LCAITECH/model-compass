# GPT-5

Dataset entry: removed on its shutdown date, 2026-12-11 (Iteration #52). The last version of `dataset/models/gpt-5.yaml` and its access route is at commit `9a5aeac`.
Last verified: 2026-08-07 (objective fields); lifecycle updated 2026-12-03

See [README.md](README.md) for what this document is (and isn't) and
the sourcing rule it follows.


---

## Lifecycle

| Field | Value |
|-------|--------|
| Pinned snapshot | `gpt-5-2025-08-07` |
| Status | Scheduled shutdown |
| Shutdown date | 2026-12-11 |
| Recommended replacement | Official: `gpt-6.2-sol` (not in this catalog; YAML `replacement` is `null`) |

Source: [OpenAI deprecations](https://developers.openai.com/api/docs/deprecations) (fetched 2026-10-07). Per Iteration #22, YAML stays in the active dataset; lifecycle noted here only.

**2026-10-14, `lifecycle` block (Iteration #28):** the policy above is decided. The YAML now records `status: deprecated`, `shutdown_date: "2026-12-11"`, `replacement: gpt-5-6-sol`, re-checked on OpenAI's deprecations page the same day. The Decision Engine never recommends a `deprecated` model; this one is listed among the exclusions with its date and successor. The YAML and its access routes are removed on the shutdown date (`tests/test_catalog_dates.py` fails from that day).

**2026-12-03, recommended replacement.** OpenAI's deprecations page, re-read 2026-12-03, still lists `gpt-5` and `gpt-5-2025-08-07` as Deprecated, shutdown 11 December 2026, but the recommended replacement is now `gpt-6.2-sol`. That model is not in this catalog (it lives on `bot/catalog-2026-11-16` as `gpt-6-2-sol` and was not cherry-picked into this branch). Per `SCHEMA.md`, `lifecycle.replacement` is `null` when the provider's successor is not in the dataset. The previous YAML value, `gpt-5-6-sol`, is no longer what OpenAI names.

**2026-12-11, shut down and removed from the dataset (Iteration #52):** OpenAI's [deprecations page](https://developers.openai.com/api/docs/deprecations), read as raw HTML on 2026-12-06, lists `gpt-5` and `gpt-5-2025-08-07` as Deprecated with shutdown date Dec 11, 2026. The YAML and its direct-API route leave the dataset on that date (Iteration #28); this note stays as the model's history. The model was retired on 2026-12-11; the replacement OpenAI points to is `gpt-6.2-sol`, which is not in this catalog. Same dates and replacement on the page when it was checked again on 2026-12-11.


## Identity

| Field      | Value          |
|------------|----------------|
| `id`       | `gpt-5`        |
| `name`     | GPT-5          |
| `provider` | OpenAI         |
| `version`  | `5`            |
| `license`  | `proprietary`  |

## Capabilities `[Objective]`

| Field                | Value | Notes |
|-----------------------|-------|-------|
| `vision`               | true  | Input: text and images. |
| `audio`                | false | Not listed as a supported modality. |
| `image_generation`     | false | Output modality is text-only. OpenAI's docs mention "image generation... available through the Responses API," but that's a separate tool the model can call, not a native output modality of GPT-5 itself — treated as false here, same distinction Gemini's cards draw (see `gemini-2.5-flash.md`). Noted as a judgment call, not a clean-cut fact. |
| `tool_calling`         | true  | "function_calling" listed among supported features. |
| `structured_output`    | true  | "structured_outputs" listed among supported features. |
| `json_mode`            | true  | Not independently reconfirmed this pass — "structured_outputs" was confirmed, JSON mode specifically wasn't cited separately. Inherited/curated. |

## Quality `[Editorial]`

| Field                    | Value       | Why |
|---------------------------|-------------|-----|
| `reasoning`                | `very_high` | Flagship model of the GPT-5 line, positioned above GPT-5 Mini. |
| `coding`                   | `very_high` | Same reasoning as above; not benchmark-derived, per `SCHEMA.md`. |
| `creative_writing`         | `high`      | Strong general-purpose model; kept below `very_high` since no model in this dataset is rated `very_high` on creative writing yet — a deliberate ceiling until a model actually distinguishes itself there. |
| `instruction_following`    | `very_high` | Consistent with flagship, tool-using positioning. |

## Languages

Not independently reconfirmed this pass — OpenAI does not publish an
explicit per-model language list. Reused the same curated set as
`gpt-5-mini` (same provider family), which is itself a curated list,
not an OpenAI-published fact (see
[IMPLEMENTATION_NOTES.md, Iteration #1](../IMPLEMENTATION_NOTES.md#iteration-1)).

## Operational `[Objective]`

| Field              | Value    |
|----------------------|----------|
| `context_window`      | 400,000  |
| `max_output`           | 128,000  |

Confirmed directly against the official model card. Same nuance as
`gpt-5-mini`: a 272,000-token *input* sub-limit exists within the
400,000 total context window.

## Cost `[Objective]`

| Field                    | Value   |
|----------------------------|---------|
| `input_per_million`         | $1.25   |
| `output_per_million`        | $10.00  |

Confirmed directly against OpenAI's pricing page (standard tier).

## Ecosystem `[Editorial]`

| Field                | Value    | Why |
|------------------------|----------|-----|
| `integration_ease`      | `high`   | Same API surface as GPT-5 Mini — standard REST/SDK access. |
| `maturity`              | `stable` | Generally available. |

---

## Access

Standard OpenAI API at the pricing in `cost.*` above. No other access
surface checked for this entry.

**Free access (`access.has_free_access`):** `false`. OpenAI's official
API pricing page lists no free tier for any language model — the only
free entries there are the moderation endpoint and storage allowances,
unrelated to this model.

## Sources

- [OpenAI API pricing](https://developers.openai.com/api/docs/pricing) — cost fields.
- [GPT-5 model card](https://developers.openai.com/api/docs/models/gpt-5) — capabilities, context window, max output, knowledge cutoff (Sep 30, 2024).

Both accessed 2026-08-07, official OpenAI documentation only.

## Verification result

No drift — this is a new dataset entry, not a re-verification of an
existing one. `json_mode` and `languages`/`language_quality` are
flagged above as not independently reconfirmed, inherited/curated
rather than freshly sourced.
