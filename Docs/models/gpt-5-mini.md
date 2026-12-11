# GPT-5 Mini

Dataset entry: removed on its shutdown date, 2026-12-11 (Iteration #52). The last version of `dataset/models/gpt-5-mini.yaml` and its access route is at commit `9a5aeac`.
Last verified: 2026-08-11 (quality.reasoning only — see Quality section below; everything else last touched 2026-08-07)

See [README.md](README.md) for what this document is (and isn't) and
the sourcing rule it follows.


---

## Lifecycle

| Field | Value |
|-------|--------|
| Pinned snapshot | `gpt-5-mini-2025-08-07` |
| Status | Scheduled shutdown |
| Shutdown date | 2026-12-11 |
| Recommended replacement | `gpt-6.1-terra` (catalog `gpt-6-1-terra`) |

Source: [OpenAI deprecations](https://developers.openai.com/api/docs/deprecations) (fetched 2026-10-07). Per Iteration #22, YAML stays in the active dataset; lifecycle noted here only.

**2026-10-14, `lifecycle` block (Iteration #28):** the policy above is decided. The YAML now records `status: deprecated`, `shutdown_date: "2026-12-11"`, `replacement: gpt-5-6-terra`, re-checked on OpenAI's deprecations page the same day. The Decision Engine never recommends a `deprecated` model; this one is listed among the exclusions with its date and successor. The YAML and its access routes are removed on the shutdown date (`tests/test_catalog_dates.py` fails from that day).

**2026-12-03, recommended replacement.** OpenAI's deprecations page, re-read 2026-12-03, still lists `gpt-5-mini` and `gpt-5-mini-2025-08-07` as Deprecated, shutdown 11 December 2026, but the recommended replacement is now `gpt-6.1-terra`. The YAML `replacement` is `gpt-6-1-terra`, the catalog id already in this dataset. The previous value was `gpt-5-6-terra`.

**2026-12-11, shut down and removed from the dataset (Iteration #52):** OpenAI's [deprecations page](https://developers.openai.com/api/docs/deprecations), read as raw HTML on 2026-12-06, lists `gpt-5-mini` and `gpt-5-mini-2025-08-07` as Deprecated with shutdown date Dec 11, 2026. The YAML and its direct-API route leave the dataset on that date (Iteration #28); this note stays as the model's history. The model was retired on 2026-12-11; the replacement OpenAI points to is `gpt-6.1-terra` (`gpt-6-1-terra` in this catalog). Same dates and replacement on the page when it was checked again on 2026-12-11.


## Identity

| Field      | Value          |
|------------|----------------|
| `id`       | `gpt-5-mini`   |
| `name`     | GPT-5 Mini     |
| `provider` | OpenAI         |
| `version`  | `5`            |
| `license`  | `proprietary`  |

## Capabilities `[Objective]`

| Field                | Value | Notes |
|-----------------------|-------|-------|
| `vision`               | true  | Input modalities: text, image. |
| `audio`                | false | No audio input/output confirmed. |
| `image_generation`     | false | Confirmed unsupported. |
| `tool_calling`         | true  | "Function calling" in OpenAI's docs. |
| `structured_output`    | true  | Confirmed. |
| `json_mode`            | true  | Not independently reconfirmed this pass — the model card confirms "structured outputs," which typically implies JSON mode, but no explicit JSON-mode citation was found. Treated as inherited from original curation, not freshly verified. |

## Quality `[Editorial]`

| Field                    | Value    | Why |
|---------------------------|----------|-----|
| `reasoning`                | `high`   | **Changed 2026-08-11**, was `medium`. The prior "not the frontier tier" justification was family-based, with no actual OpenAI quote — and turned out to be directly contradicted by one: OpenAI's own model card tagline reads *"Near-frontier intelligence for cost sensitive, low latency, high volume workloads"* (`developers.openai.com/api/docs/models/gpt-5-mini`). |
| `coding`                   | `medium` | No first-party statement found addressing coding specifically (2026-08-11 re-audit) — the "near-frontier intelligence" tagline is general, not coding-scoped. Kept at `medium` as an explicitly unsourced editorial default, not re-derived from `reasoning`'s new evidence. |
| `creative_writing`         | `medium` | No first-party statement found addressing this dimension (2026-08-11 re-audit). Unsourced editorial default. |
| `instruction_following`    | `high`   | Confirmed 2026-08-11: *"GPT-5 mini is a faster, more cost-efficient version of GPT-5. It's great for well-defined tasks and precise prompts."* (same model card as above) — supports reliable instruction-following in structured contexts, consistent with `high`. |

## Languages

Not independently reconfirmed this pass — OpenAI does not publish an
explicit per-model language list (same known gap as Gemini, see
[IMPLEMENTATION_NOTES.md, Iteration #1](../IMPLEMENTATION_NOTES.md#iteration-1)).
`languages` and `language_quality` in the dataset entry are curated
from general usage, not from an official OpenAI source — treat as the
project's editorial judgment, not an OpenAI-published fact.

## Operational `[Objective]`

| Field              | Value    |
|----------------------|----------|
| `context_window`      | 400,000  |
| `max_output`           | 128,000  |

Confirmed directly against the official model card. Note: OpenAI's
card separately lists a 272,000-token *input* ceiling within that
400,000 context window (the remainder is reserved for output/reasoning
tokens) — not a discrepancy with the dataset, just more granular than
what `SCHEMA.md` captures.

## Cost `[Objective]`

| Field                    | Value  |
|----------------------------|--------|
| `input_per_million`         | $0.25  |
| `output_per_million`        | $2.00  |

Confirmed directly against OpenAI's pricing page (standard tier).
Batch, Flex, and "fast" pricing tiers exist at different rates; the
dataset value reflects the standard tier.

## Ecosystem `[Editorial]`

| Field                | Value    | Why |
|------------------------|----------|-----|
| `integration_ease`      | `high`   | Standard REST/SDK access, no waitlist, broad client library support. |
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
- [GPT-5 Mini model card](https://developers.openai.com/api/docs/models/gpt-5-mini) — capabilities, context window, max output, knowledge cutoff (May 31, 2024).

Both accessed 2026-08-07, official OpenAI documentation only. Note:
`platform.openai.com/docs/*` now 301-redirects to `developers.openai.com/api/docs/*`
— same publisher, new host, worth knowing if a future pass hits the old URLs.

## Verification result

No drift found in objective fields (2026-08-07 pass). `json_mode` and
`languages`/`language_quality` are flagged above as not independently
reconfirmed — inherited from original dataset curation, not fabricated
citations for that pass.

**2026-08-11 re-audit** (part of a catalog-wide pass re-checking every
model whose `docs/models/*.md` justification was purely positional,
per `SCHEMA.md`'s evidence-based calibration principle): `reasoning`
changed from `medium` to `high`, directly contradicted by OpenAI's own
"near-frontier intelligence" model-card language; `instruction_following`
moved from an unsourced claim to a properly cited one (value unchanged,
`high`). `coding` and `creative_writing` were checked but no
dimension-specific first-party statement was found either way —
unchanged, now explicitly flagged as unsourced rather than looking
equally confirmed.
