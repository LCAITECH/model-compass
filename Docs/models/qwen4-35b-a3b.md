# Qwen4-35B-A3B

Dataset entry: [`dataset/models/qwen4-35b-a3b.yaml`](../../dataset/models/qwen4-35b-a3b.yaml)
Last verified: 2026-12-04

See [README.md](README.md) for what this document is (and isn't) and
the sourcing rule it follows. Every field below was read on Alibaba
Cloud's own documentation (see Sources), with the same International
(Singapore) scope choice as `qwen3.8-max`. This is the Model Studio
API entry. No self-hosted route is added.

---

## Identity

| Field      | Value              |
|------------|--------------------|
| `id`       | `qwen4-35b-a3b`    |
| `name`     | Qwen4-35B-A3B      |
| `provider` | Alibaba Cloud      |
| `version`  | `4`                |
| `license`  | `open-weights`     |

The model page and the 2026-12-04 release note call it "the open-source
version of the flagship Tongyi Qianwen series", with "35 billion total
parameters, approximately 3 billion activated per step". The specific
license agreement is not named on the model page, the pricing page, or
Model Studio's [open-source terms table](https://www.alibabacloud.com/help/en/model-studio/open-source-model-terms)
(updated 2026-12-01, read 2026-12-04), which does not yet list this id.

**Owner decision, 2026-12-09:** the entry says `open-weights`, the value
the catalog uses for its other open models (DeepSeek, Mistral). The bot had
proposed `open-source` from Alibaba's wording; with no license named on any
page, that would claim more than the sources say.

## Capabilities `[Objective]`

Source for all rows: https://www.alibabacloud.com/help/en/model-studio/qwen4-35b-a3b
(Model Capabilities, read 2026-12-04).

| Field                | Value | Notes |
|-----------------------|-------|-------|
| `vision`               | true  | Input Modality "Text, Image, Video". The release note also names "Visual understanding". |
| `audio`                | false | Audio is not listed as an input or output modality. |
| `image_generation`     | false | Output Modality "Text". |
| `tool_calling`         | true  | "Function Calling: Supported". |
| `structured_output`    | true  | "Structured output: Supported". |
| `json_mode`            | true  | Not itemized separately, same basis as `qwen3.8-max`. |

Documented but not represented in the schema: streaming output, web
search, deep thinking (non-thinking and thinking modes), explicit and
implicit cache, fine-tuning. Batch inference and Batch Chat "are
available only in Beijing".

## Quality `[Editorial]`

**Judgment calls, proposed by the bot on 2026-12-04 and accepted by the
owner on 2026-12-09.** None derive from benchmark scores.

| Field                    | Value    | Why |
|---------------------------|----------|-----|
| `reasoning`                | `high`   | Alibaba presents it as the open-source version of the flagship Tongyi Qianwen series, with deep thinking. Not raised to `very_high`, the rating of the 2.4T flagship `qwen4-max` (not in this branch) and of `qwen3.8-max`, because this is a 35B-total / ~3B-active MoE, not the Max model. Same tier as `qwen3.8-flash` and `qwen3.7-plus`. |
| `coding`                   | `high`   | No dimension-specific coding sentence on the model page. Held at `high`, with the same "flagship series but not Max" reasoning as `reasoning`, rather than guessed upward. |
| `creative_writing`         | `medium` | No creative-writing claim in anything read. Same conservative default as the other Qwen entries. |
| `instruction_following`    | `high`   | No dimension-specific claim; same conservative call as `qwen3.8-max` and `qwen3.8-flash`. |

## Languages

The curated Qwen list of `qwen3.8-max` (Alibaba publishes no per-model
list): `en`/`zh` `very_high`, `es`/`fr`/`de`/`pt` `high`,
`ja`/`ko`/`ar`/`ru` `medium`.

## Operational `[Objective]`

| Field              | Value      |
|----------------------|------------|
| `context_window`      | 1,000,000  |
| `max_output`           | 128,000    |

Model page, Context Limits (read 2026-12-04): "Context window
1,000,000"; "Max output length (non-thinking mode) 128K"; "Max output
length (thinking mode) 256K"; "Max chain-of-thought length 256K"; "Max
input length (non-thinking mode) 991K" and "(thinking mode) 983K". "The
input and output cannot both reach their maximum lengths in the same
request." The schema stores the non-thinking output limit (same
convention as `qwen4-max` on the 11-16 branch / Iteration #24, #26).
The page does not print an unabbreviated integer for "128K"; 128,000
follows the same table's 1,000,000 scale (K = 1,000), not 131,072.

## Cost `[Objective]`

| Field                    | Value  |
|----------------------------|--------|
| `input_per_million`         | $0.06 |
| `output_per_million`        | $0.36 |

Model page and pricing page, Singapore tab, deployment scope
International, the scope reachable from a standard account, as for
`qwen3.8-max`. Single published input-length tier: 0 < Token ≤ 1M.
Global and the other listed regions: $0.057 / $0.339. Cache, no schema
field: input / explicit hit $0.003 per 1M, explicit cache creation 5m
$0.075, 1h $0.12 (International); other regions $0.003 / $0.071 /
$0.113. "Batch calls are billed at half price" and, on the model page,
batch is available only in Beijing. Both pages show original prices,
excluding limited-time promotions.

## Ecosystem `[Editorial]`

| Field                | Value    | Why |
|------------------------|----------|-----|
| `integration_ease`      | `high`   | The same Model Studio API surface as the other Qwen entries (DashScope / OpenAI-compatible endpoints). |
| `maturity`              | `stable` | On Model Studio's model page, pricing page, recommended-models table and release list, with no preview label. |

---

## Access

One route: direct API through Alibaba Cloud Model Studio,
`api_billing_linked`. No self-hosted route is added (the owner's
work-in-progress list in `CATALOG_BOT.md` covers self-hosted
open-weights models, and no policy for that path has been published).

**Free access (`access.has_free_access`):** `false`. The Singapore tab
lists a 1 million token free quota, valid 90 days from Model Studio
activation, model release, or application approval. That is a
time-limited new-user quota, not a continuous free tier (Iteration #32).

## Lifecycle

`active`. Released 2026-12-04 (International), per Model Studio's
model-releases page. No shutdown date is published.

## Sources

- [qwen4-35b-a3b model page](https://www.alibabacloud.com/help/en/model-studio/qwen4-35b-a3b) — identity, capabilities, context limits, International and regional prices, cache prices, batch restriction, rate limits (read 2026-12-04; page updated 2026-12-04 02:06:53).
- [Model invocation pricing](https://www.alibabacloud.com/help/en/model-studio/model-pricing) — International $0.06 / $0.36, Global $0.057 / $0.339, 0–1M tier, 1 million token Singapore free quota, cache discount noted (read 2026-12-04; page updated 2026-12-04 02:42:12).
- [Model releases and updates](https://www.alibabacloud.com/help/en/model-studio/newly-released-models) — release date 2026-12-04, International scope, "open-source version" wording (read 2026-12-04; page updated 2026-12-03 21:57:51).
- [Text generation and visual understanding](https://www.alibabacloud.com/help/en/model-studio/text-generation-model/) — listed among recommended models, 1M context, thinking, function calling, structured output (read 2026-12-04).
- [Open source model license terms](https://www.alibabacloud.com/help/en/model-studio/open-source-model-terms) — this id is not in the table (read 2026-12-04; page updated 2026-12-01).

All accessed 2026-12-04, Alibaba Cloud's own documentation only.

## Verification result

New entry. Objective fields confirmed on Alibaba Cloud's documentation,
International scope, on 2026-12-04. `json_mode` and the language list
are curated, as for `qwen3.8-max`. The quality ratings are the bot's
judgment, accepted by the owner on 2026-12-09, who also set `license` to
`open-weights`. `max_output` stores
128,000 from the page's "128K" on a table that also prints 1,000,000.
