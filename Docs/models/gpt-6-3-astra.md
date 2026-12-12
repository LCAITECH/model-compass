# GPT-6.3 Astra

Dataset entry: [`dataset/models/gpt-6-3-astra.yaml`](../../dataset/models/gpt-6-3-astra.yaml)
Access routes: [`dataset/access_routes/openai/gpt-6-3-astra-direct-api.yaml`](../../dataset/access_routes/openai/gpt-6-3-astra-direct-api.yaml), [`dataset/access_routes/openai/gpt-6-3-astra-chatgpt-subscription.yaml`](../../dataset/access_routes/openai/gpt-6-3-astra-chatgpt-subscription.yaml)
Last verified: 2026-12-12

See [README.md](README.md) for what this document is (and isn't) and
the sourcing rule it follows. The owner approved adding it on
2026-12-12, on a new branch from `main`. Every objective value below was
read on OpenAI's own pages on 2026-12-12 (see Sources).

## Naming note

The official API id is `gpt-6.3-astra`; the dataset id converts the dot
to a dash (`gpt-6-3-astra`), as with `gpt-6-1-sol` and `gpt-6-1-terra`.
OpenAI's changelog points to a migration "from GPT-6.2 Astra". GPT-6.2
Astra is not on `main` (it is only on the unapplied branch
`bot/catalog-2026-11-16`), so the predecessor on `main` is
[`gpt-6-astra`](gpt-6-astra.md). OpenAI does not mark GPT-6 Astra or
GPT-6.2 Astra as deprecated: neither is on the deprecations page
(checked 2026-12-12).

---

## Identity

| Field      | Value           |
|------------|-----------------|
| `id`       | `gpt-6-3-astra` |
| `name`     | GPT-6.3 Astra   |
| `provider` | OpenAI          |
| `version`  | `6.3`           |
| `license`  | `proprietary`   |

Model page: "Model ID: `gpt-6.3-astra`".

## Capabilities `[Objective]`

| Field                | Value | Notes |
|-----------------------|-------|-------|
| `vision`               | true  | Model page, Modalities: "Image Input only". |
| `audio`                | true  | Model page, Modalities: "Audio Input only"; "Input modalities: text, image, audio". "In the Responses API, you can send audio directly". The audio understanding guide: "Only GPT-6.3 Astra currently supports audio understanding in the Responses API." GPT-6 Astra has `audio: false` ("Audio — Not supported"). |
| `image_generation`     | false | "Output modalities: text". Image generation appears only as a Responses API tool ("Image generation" under Tools), the same distinction as the other GPT-6 entries. |
| `tool_calling`         | true  | Model page, Features: "Function calling Supported". |
| `structured_output`    | true  | Model page, Features: "Structured outputs Supported". |
| `json_mode`            | true  | Not itemized separately by OpenAI; same basis as the other OpenAI entries (structured outputs supported). Curated. |

Video is not an input modality: video files are read through the
Responses API tool `video_read` (changelog, Dec 11, 2026). Persistent
reasoning (beta, up to 24 hours per turn) and Fast mode are documented
but have no schema field, as with the other processing modes.

## Quality `[Editorial]`

Judgment, proposed by the bot and accepted by the owner on 2026-12-12. From OpenAI's
own positioning of the model. No rating is derived from a benchmark
score.

| Field                    | Value       | Why |
|---------------------------|-------------|-----|
| `reasoning`                | `very_high` | Model page: "Our flagship model for your hardest projects", "State-of-the-art intelligence". Models index: "use GPT-6.3 Astra, our flagship model for complex reasoning and coding". The scale stops at `very_high` (Iteration #27), which `gpt-6-astra` already holds, so it stays there. |
| `coding`                   | `very_high` | Model page: "a reasoning model for complex coding, visual design, and research". Same ceiling as `gpt-6-astra`. |
| `creative_writing`         | `high`      | OpenAI names "visual design", not writing. No creative-writing claim for this model, so it stays at `gpt-6-astra`'s `high`, the ceiling for OpenAI models on this dimension. |
| `instruction_following`    | `very_high` | Model page: "It can follow your project's conventions, check its work, and try a different approach when a check fails." Kept at `gpt-6-astra`'s `very_high`; nothing on the pages says it is worse. |

Per `SCHEMA.md`'s evidence-based calibration: the ratings match
`gpt-6-astra`'s. The new capabilities (audio, video tool, persistent
reasoning) are modalities and features, not a sourced signal that moves
one of the four dimensions.

## Languages

OpenAI publishes no per-model language list. Curated set reused from the
other GPT-6 entries (Iteration #1): English `very_high`; Spanish,
Portuguese, French and German `high`; Japanese, Chinese, Hindi, Arabic
and Russian `medium`.

## Operational `[Objective]`

| Field              | Value      |
|----------------------|------------|
| `context_window`      | 1,050,000  |
| `max_output`           | 128,000    |

Model page: "1,050,000 context window", "128,000 max output tokens",
"Maximum input tokens: 922,000". Knowledge cutoff May 18, 2026 (not in
the schema). Same window and output ceiling as `gpt-6-astra`.

## Cost `[Objective]`

| Field                    | Value   |
|----------------------------|---------|
| `input_per_million`         | $8.00   |
| `output_per_million`        | $40.00  |

Standard short-context rate. Model page: "Input $8.00", "Output $40.00" per
1M tokens. Pricing page, Standard table: "gpt-6.3-astra | $8.00 |
$40.00". `gpt-6-astra` is $10.00 / $50.00 on the same table.

Not stored (no schema field, or the higher tier of Iteration #24):

- Long context: "Above 272,000 input tokens, long-context rates apply to
  the entire request. Standard input costs $16, cached input costs
  $0.80, and output costs $60 per million tokens."
- Cached input $0.40; cache writes $10.00 (30-minute retention) or
  $20.00 (12-hour) for short context.
- "Batch costs half the Standard rate. Fast mode costs twice the
  Standard rate for the same context length."
- Audio understanding: audio input $8.00, cached $0.40 per 1M tokens,
  the same as text.
- Background completion windows: 30% below Standard (2-hour) and 40%
  below (8-hour).

No introductory price or end date is published, so no
`cost.effective_until`/`reverts_to`.

## Ecosystem `[Editorial]`

| Field                | Value    | Why |
|------------------------|----------|-----|
| `integration_ease`      | `high`   | Same API surface as the rest of the GPT-6 family: Responses, Chat Completions and Batch. Judged as for `gpt-6-astra`. |
| `maturity`              | `stable` | Listed in OpenAI's public models index under Featured models and on the pricing page's Standard table, with the standard usage tiers and no preview label. |

## Lifecycle

`status: active`, `release_date: "2026-12-11"`: OpenAI's changelog,
"Dec 11": "GPT-6.3 Astra is available in the Responses API and Chat
Completions for complex coding, visual design, and research." Not on
the deprecations page, so `shutdown_date` and `replacement` are `null`.

---

## Access

Two routes:

- **Direct API**, `api_billing_linked`. Endpoints: Chat Completions,
  Responses and Batch "Supported". Rate limits on the model page: Build
  5,000 RPM / 1,000,000 TPM, Launch 10,000 RPM / 4,000,000 TPM, Grow
  15,000 RPM / 40,000,000 TPM. The model page also lists Google Cloud
  with the id `gpt-6.3-astra`; no cloud route is added, because a cloud
  route needs that cloud's own docs (`CATALOG_BOT.md`, section 2) and no
  GPT-6 entry on `main` has one.
- **ChatGPT subscription**, Plus and the three Pro tiers. ChatGPT's plan
  table (`chatgpt.com/pricing`, Models, row "GPT-6.3 Astra") says
  "Plan: Free, Feature: GPT-6.3 Astra, No", "Plan: Go, Feature:
  GPT-6.3 Astra, No", "Plan: Plus, Feature: GPT-6.3 Astra, Yes" and
  "Plan: Pro, Feature: GPT-6.3 Astra, Expanded". Same pattern as the
  `gpt-6-astra` and `gpt-6-1-sol` ChatGPT routes (`CATALOG_BOT.md`,
  section 5: the plan's own page names the exact model).

**Free access (`access.has_free_access`):** `false`. The model page
lists only paid usage tiers, and ChatGPT's Free plan says "No" for this
model (Iteration #32).

## Sources

- [GPT-6.3 Astra model page](https://developers.openai.com/api/docs/models/gpt-6.3-astra): id, modalities, context, max output, prices, long-context rates, endpoints, features, rate limits, cloud providers.
- [OpenAI API pricing](https://developers.openai.com/api/docs/pricing): Standard prices, audio understanding price, background discounts, healthcare configuration.
- [OpenAI API changelog](https://developers.openai.com/api/docs/changelog): "Dec 11", availability, audio, video tool, persistent reasoning, healthcare configurations.
- [OpenAI models index](https://developers.openai.com/api/docs/models): featured flagship.
- [Using GPT-6.3](https://developers.openai.com/api/docs/guides/latest-model): positioning, migration from GPT-6.2 Astra.
- [Audio understanding](https://developers.openai.com/api/docs/guides/audio-understanding): "Only GPT-6.3 Astra currently supports audio".
- [OpenAI deprecations](https://developers.openai.com/api/docs/deprecations): not listed.
- [ChatGPT pricing](https://chatgpt.com/pricing): plan table for GPT-6.3 Astra.

All accessed 2026-12-12, official OpenAI pages only.

## Verification result

New dataset entry. Objective fields read on OpenAI's pages. `json_mode`
and the language list are curated and flagged as such. Editorial ratings
are the bot's judgment, accepted by the owner on 2026-12-12.
