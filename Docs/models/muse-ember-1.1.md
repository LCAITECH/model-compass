# Muse Ember 1.1

Dataset entry: [`dataset/models/muse-ember-1.1.yaml`](../../dataset/models/muse-ember-1.1.yaml)
Access route: [`dataset/access_routes/meta/muse-ember-1.1-direct-api.yaml`](../../dataset/access_routes/meta/muse-ember-1.1-direct-api.yaml)
Last verified: 2026-12-09

See [README.md](README.md) for what this document is (and isn't) and
the sourcing rule it follows. The owner approved adding it to
`bot/catalog-2026-12-01` on 2026-12-09. Every value below was read on
Meta's own pages on 2026-12-09. The earlier version,
[`muse-ember-1.0`](muse-ember-1.0.md), stays as it is: Meta does not
mark it deprecated.

---

## Fit with the Meta policy (Iteration #33)

Same as Muse Ember 1.0: it is not a Contributor-mode id (the pricing
page: "Contributor mode isn't available for Muse Wonder or Muse Ember
on Model API"), not an older Muse Spark, and not Muse Wonder Full. It is
not open-weight, so the "Self-hosted open-weights models" item on the
bot contract's owner-work list does not apply. The curated Meta language
list of Iteration #33 is reused.

## Identity

| Field      | Value            |
|------------|------------------|
| `id`       | `muse-ember-1.1` |
| `name`     | Muse Ember 1.1   |
| `provider` | Meta             |
| `version`  | `1.1`            |
| `license`  | `proprietary`    |

The Muse Ember page lists the Standard mode model IDs
`muse-ember-1.1` and `muse-ember-1.0`. The name carries the version so
the two entries can be told apart; `muse-ember-1.0` is named "Muse
Ember".

## Capabilities `[Objective]`

| Field               | Value | Notes |
|---------------------|-------|-------|
| `vision`            | true  | Muse Ember page: "Input Text, image, video, audio, and PDF". |
| `audio`             | true  | Same input row. |
| `image_generation`  | false | "Output Text". |
| `tool_calling`      | true  | "It works with computer use, image understanding, tool calling, structured output, and search grounding." |
| `structured_output` | true  | Same sentence. |
| `json_mode`         | true  | Meta documents JSON Schema structured output only, the same basis as the other Muse entries. |

Computer use and search grounding are documented but not represented in
the schema, as for Muse Ember 1.0.

## Quality `[Editorial]`

**Owner decision, 2026-12-09:** all four stay at `muse-ember-1.0`'s `medium`.
The bot had proposed `high` for reasoning and coding. None of these is
derived from a benchmark score.

| Field                   | Value    | Why |
|-------------------------|----------|-----|
| `reasoning`             | `medium` | Kept at 1.0's `medium`, so a rating the bot raised on Meta's own words is held back. Muse Ember page: "the latest version, with improved agentic task completion, coding subtasks, and document and image understanding over `muse-ember-1.0`". Meta's research post: "smarter across agents, coding, and multimodal work". That is a real improvement, but the scale has four coarse steps and Meta positions the model as a worker, not a thinker: Meta still calls Muse Ember "the efficient execution model in the Muse family", built for sub-agent tasks, and says "For hard single-shot coding problems, knowledge-heavy questions, or visual coding, use Muse Spark or Muse Wonder." At `high` it would tie `muse-spark-1.3` (`high`, `high`, `medium`, `high`, $1.25 / $4.25) on reasoning and coding for a small fraction of the price, which the pages do not support. |
| `coding`                | `medium` | Same sources and same reasoning: "improved ... coding subtasks" and "handles the coding subtasks agents send off hundreds of times a session", with the same limit on hard single-shot coding. Meta's own sentence sends that work to Spark or Wonder. |
| `creative_writing`      | `medium` | No claim for this dimension. Same as 1.0. |
| `instruction_following` | `medium` | No claim specific to this dimension. Same as 1.0. |

## Languages

Meta publishes no supported-language list. Curated as in Iteration #33:
English `very_high`; Spanish, Portuguese, French, German and Italian
`high`.

## Operational `[Objective]`

| Field            | Value     | Source |
|------------------|-----------|--------|
| `context_window` | 1,048,576 | Muse Ember page: "Context window 1,048,576 tokens". |
| `max_output`     | 524,288   | Muse Ember page: "Max output 524,288 tokens". |

Reasoning effort goes from "minimal" to "max", and the default is "max".
Rate limits (pricing page, per team): 150 RPM and 3,000,000 TPM. The
pricing page also says that while it is free, it "is rate limited to 150
RPM and 3,000,000 TPM".

**Rate limits after the free period, 2026-12-16.** Meta's pricing and
rate-limits page, re-read 2026-12-16, lists `muse-ember-1.1` in its
rate-limit table at 3,000 RPM and 4,000,000 TPM, the same as
`muse-ember-1.0` (on 2026-12-09: 150 and 3,000,000). "Rate limits apply
per team, not per API key". The sentence that limited it while free is
gone with the free-period note.

## Cost `[Objective]`

| Field                        | Value      |
|------------------------------|------------|
| `input_per_million`          | $0.00      |
| `output_per_million`         | $0.00      |
| `effective_until`            | 2026-12-15 |
| `reverts_to.input_per_million`  | $0.07   |
| `reverts_to.output_per_million` | $0.35   |

Pricing page: "Muse Ember 1.1 (`muse-ember-1.1`) is free on Model API
from December 8 until 11:59pm Pacific Time on December 15, 2026. After
that, the rates below apply." The rates below: cached input $0.002,
input $0.07, output $0.35 per 1M tokens, Standard mode. The research
post agrees: "Free through December 15 ... After a week, it's priced at
$0.07 per million input tokens and $0.35 per million output tokens".

The current price is $0 until the end of December 15 (Pacific Time), so
the entry stores it as an introductory price with `effective_until` and
`reverts_to` (`CATALOG_BOT.md` section 3). `tests/test_catalog_dates.py`
fails from the day after `effective_until`.

"Muse Ember 1.1 has no long-context rates: it charges the same rate at
any context length." The cached-input price ($0.002) and web search
grounding ($2.50 per 1,000 queries) have no schema field.

**Introductory price ended, 2026-12-16.** The free price ended at 11:59pm
Pacific Time on December 15, 2026 (04:59 ART on 2026-12-16). Meta's
pricing page (https://dev.meta.ai/docs/pricing-rate-limits, re-read
2026-12-16) no longer shows "Muse Ember 1.1 is free through December 15"
and lists "Muse Ember 1.1 (`muse-ember-1.1`) rates:" at cached input
$0.002, input $0.07, output $0.35 per 1M tokens, Standard mode. The
research post (re-read the same day) still says "Free through December
15 ... After a week, it's priced at $0.07 per million input tokens and
$0.35 per million output tokens", and nothing on Meta's pages extends the
offer. So `cost.input_per_million` is $0.07 and
`cost.output_per_million` $0.35, and `effective_until` and `reverts_to`
are removed (`CATALOG_BOT.md`, section 4). The direct-API route's caveat
no longer says free and gives the new rate limits. `has_free_access`
stays `false`.

## Ecosystem `[Editorial]`

| Field              | Value    | Why |
|--------------------|----------|-----|
| `integration_ease` | `high`   | Responses, Chat Completions and Messages endpoints. "Both versions take the same request body, so moving a workload from `muse-ember-1.0` to Muse Ember 1.1 is a model ID change." |
| `maturity`         | `stable` | Listed on Meta's public models page (https://dev.meta.ai/docs/models: "`muse-ember-1.1`, `muse-ember-1.0`") and on the Muse Ember page, neither of which says preview. |

## Lifecycle

`status: active`, `release_date: "2026-12-08"` (Meta AI Research post,
dated December 8, 2026: "Muse Ember 1.1 is available today on Muse Code
and the Meta Model API as `muse-ember-1.1`"). No deprecation is
published for either Ember version.

---

## Access

One route: the direct API on Meta Model API, `api_billing_linked`,
`region_scope: region_dependent` ("Model availability can vary by
country", models page). It is also in Muse Code, "on pay-as-you-go and
with any subscription". That gives no subscription route, because the
catalog has no Muse Code plans. The research post also lists Google
Cloud, Cloudflare, Oracle, OpenCode, OpenRouter, Vercel and Box; those
are hosting platforms or other providers, and there is no route for
them.

**Free access (`access.has_free_access`):** `false`. The free period on
Model API ends at 11:59pm PT on December 15, 2026, so it is a
limited-time launch offer, not a continuous free tier (Iteration #32).
It is stored as the introductory price in Cost.

## Sources

- [Muse Ember](https://dev.meta.ai/docs/muse-ember): id, modalities, context, max output, features, versions, availability.
- [Pricing and rate limits](https://dev.meta.ai/docs/pricing-rate-limits): free window, rates, cached input, no long-context rates, rate limits.
- [Models](https://dev.meta.ai/docs/models): listing, no preview label.
- [Muse Ember 1.1](https://research.meta.ai/blog/muse-ember-1.1): announcement dated December 8, 2026, "available today", prices after the free week.

All accessed 2026-12-09.

## Verification result

New entry. Objective fields confirmed on Meta's documentation.
`json_mode` and the language list are curated and flagged as such. The
quality ratings are the bot's judgment, reviewed by the owner on 2026-12-09:
all four kept at `medium`, as for `muse-ember-1.0`.
