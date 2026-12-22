# Claude Sonnet 5.6

Dataset entry: [`dataset/models/claude-sonnet-5-6.yaml`](../../dataset/models/claude-sonnet-5-6.yaml)
Last verified: 2026-12-22

See [README.md](README.md) for what this document is (and isn't) and
the sourcing rule it follows. Proposed by the catalog bot on
2026-12-22 from Anthropic's release notes of December 21, 2026; every
field below was read directly from Anthropic's own pages (and each
cloud's own docs for the access routes). The editorial fields are the
bot's judgment and need the owner's OK.

## Identity

| Field      | Value               |
|------------|---------------------|
| `id`       | `claude-sonnet-5-6` |
| `name`     | Claude Sonnet 5.6   |
| `provider` | Anthropic           |
| `version`  | `5.6`               |
| `license`  | `proprietary`       |

Released December 21, 2026; status "Active (latest)", retirement "Not
sooner than December 21, 2027" (a floor, so `shutdown_date` is null).
Claude Sonnet 5.5 is still "Active" on the deprecations page ("Not
sooner than September 28, 2027").

## Capabilities `[Objective]`

| Field               | Value | Notes |
|----------------------|-------|-------|
| `vision`              | true  | Model page: "Input → output: Text and images → text". |
| `audio`               | false | Audio is not listed in the modality row. Inferred, as for `claude-sonnet-5-5`. |
| `image_generation`    | false | Output is text only. |
| `tool_calling`        | true  | Models overview: all current models support tool use. |
| `structured_output`   | true  | "What's new in Claude Sonnet 5.6" documents structured outputs and strict tool use. |
| `json_mode`           | true  | Not itemized separately; same basis as every other Claude entry. Inherited/curated. |

"On Claude Sonnet 5.6, thinking is always on and the default effort is
medium" (release notes). Sonnet 5.5 defaulted to `high`.

## Quality `[Editorial]`

Judgment, same ratings as `claude-sonnet-5-5`: `very_high` on
reasoning, coding and instruction following, `high` on creative
writing. The predecessor is already at the top of this scale on the
first three (Iteration #27). Anthropic keeps the same positioning,
"The best combination of speed and intelligence", and describes it as
built "for well-scoped coding, agent, and enterprise workloads".
Nothing on the official pages supports a different tier, and Anthropic
still places it below Opus 5.6 in its lineup. `creative_writing` stays
`high`, like every Claude entry. Customer quotes on the Sonnet page
were not used.

## Languages

Curated Claude set, reused from `claude-sonnet-5-5`; Anthropic
publishes no per-model language list (Iteration #1). `language_quality`
is judgment and matches `claude-sonnet-5-5`.

## Operational / Cost `[Objective]`

`context_window` 1,000,000, `max_output` 128,000. $2.00 input / $10.00
output per million tokens, "the same price per token as Sonnet 5.5"
(Sonnet page). No introductory rate. Cache reads $0.10/M, 5-minute
cache writes $2.50/M, 1-hour cache writes $4/M; batch is 50% off. Not
represented in the schema.

## Ecosystem `[Editorial]`

Judgment: `integration_ease: high`, `maturity: stable`, as for
`claude-sonnet-5-5`. It is in Anthropic's public model catalog, status
"Active (latest)", on the Claude API and the cloud platforms listed
below.

## Access

Four routes:

- Direct API: model page, Claude API id `claude-sonnet-5-6`.
- Amazon Bedrock: AWS model card, launch date December 21, 2026,
  lifecycle Active; ids `anthropic.claude-sonnet-5-6`,
  `us.anthropic.claude-sonnet-5-6`, `in.anthropic.claude-sonnet-5-6`,
  `global.anthropic.claude-sonnet-5-6`.
- Google Cloud: Google Cloud's model page lists "Model ID
  claude-sonnet-5-6", "Launch stage: Generally available", release date
  December 21, 2026.
- Microsoft Foundry: Microsoft lists `claude-sonnet-5-6` as "Hosted on
  Azure: GA" and "Hosted on Anthropic infrastructure: GA".

**No Claude-subscription route**, as for `claude-sonnet-5-5`: the
pricing table marks the Sonnet family as included on every plan, but no
page names a plan tier for Sonnet 5.6 specifically.

**Free access (`access.has_free_access`): `true`**, through the consumer
app, not the API (Iteration #32). Anthropic's Sonnet page: "Anyone can
chat with Claude using Sonnet 5.6 on Claude.ai, available on web, iOS,
and Android." claude.com/pricing marks Sonnet as included on Free.
Building an application on the model still means the paid API.

Sonnet 5.6 is not among the Covered Models that require 30-day data
retention (that list names the Fable and Mythos models and Claude Opus
5.6).

## Sources

- [Release notes, December 21, 2026](https://platform.claude.com/docs/en/release-notes/overview)
- [Claude Sonnet 5.6 model page](https://platform.claude.com/docs/en/models/sonnet-5-6/overview)
- [What's new in Claude Sonnet 5.6](https://platform.claude.com/docs/en/models/sonnet-5-6/whats-new-sonnet-5-6)
- [Models overview](https://platform.claude.com/docs/en/models/overview)
- [Model deprecations](https://platform.claude.com/docs/en/about-claude/model-deprecations)
- [Claude Sonnet](https://www.anthropic.com/claude/sonnet) and [Claude pricing](https://claude.com/pricing)
- [Amazon Bedrock: Claude Sonnet 5.6](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-anthropic-sonnet-5-6.html)
- [Claude Sonnet 5.6 on Google Cloud](https://docs.cloud.google.com/gemini/platform/models/partner-models/claude/sonnet-5-6)
- [Claude models in Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/claude-models)

Accessed 2026-12-22, official documentation only.

## Verification result

New dataset entry proposed by the bot. Objective fields confirmed
against official pages; `audio` inferred; `json_mode` and languages
inherited/curated. Editorial ratings are judgment, pending the owner.
