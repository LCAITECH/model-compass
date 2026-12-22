# Claude Opus 5.6

Dataset entry: [`dataset/models/claude-opus-5-6.yaml`](../../dataset/models/claude-opus-5-6.yaml)
Last verified: 2026-12-22

See [README.md](README.md) for what this document is (and isn't) and
the sourcing rule it follows. Proposed by the catalog bot on
2026-12-22 from Anthropic's release notes of December 21, 2026; every
field below was read directly from Anthropic's own pages (and each
cloud's own docs for the access routes). The editorial fields are the
bot's judgment and need the owner's OK.

## Identity

| Field      | Value            |
|------------|------------------|
| `id`       | `claude-opus-5-6`|
| `name`     | Claude Opus 5.6  |
| `provider` | Anthropic        |
| `version`  | `5.6`            |
| `license`  | `proprietary`    |

Released December 21, 2026; status "Active (latest)", retirement "Not
sooner than December 21, 2027" (a floor, so `shutdown_date` is null).
The models overview says "start with Claude Opus 5.6 for most
workloads" and to use Claude Fable 5.2 "for demanding reasoning and
long-horizon agentic work". Claude Opus 5.5 is still "Active" on the
deprecations page ("Not sooner than September 22, 2027").

## Capabilities `[Objective]`

| Field               | Value | Notes |
|----------------------|-------|-------|
| `vision`              | true  | Model page: "Input → output: Text and images → text". |
| `audio`               | false | Audio is not listed in the modality row. Inferred from that row, as for `claude-opus-5-5`. |
| `image_generation`    | false | Output is text only. |
| `tool_calling`        | true  | Models overview: all current models support tool use. Client tool choice is `auto` and `none` only on the Bedrock card. |
| `structured_output`   | true  | "What's new in Claude Opus 5.6" documents structured outputs and strict tool use, with a new `schema_enforcement_failed` stop reason. |
| `json_mode`           | true  | Not itemized separately; same basis as every other Claude entry. Inherited/curated. |

Adaptive thinking is always on. Default effort is `medium`.

## Quality `[Editorial]`

Judgment, same ratings as `claude-opus-5-5`: `very_high` on reasoning,
coding and instruction following, `high` on creative writing. The
predecessor is already at the top of this scale on the first three, and
the scale stops at `very_high` (Iteration #27). Anthropic's Opus page
calls Opus 5.6 "our most intelligent Opus model yet" and "a step up from
Opus 5.5 on complex engineering work", which supports keeping the top
rating, not a new tier. The overview still places Claude Fable 5.2 above
it for demanding reasoning, as it did for Opus 5.5. No
creative-writing-specific claim, so `creative_writing` stays `high`,
like every Claude entry. Customer quotes and benchmark figures were not
used.

## Languages

Curated Claude set, reused from `claude-opus-5-5` (same family);
Anthropic publishes no per-model language list (see
[IMPLEMENTATION_NOTES.md, Iteration #1](../IMPLEMENTATION_NOTES.md#iteration-1)).
`language_quality` is judgment and matches `claude-opus-5-5`: the
overview says only that "all current models support ... multilingual
capabilities", with no per-language claim.

## Operational / Cost `[Objective]`

`context_window` 1,000,000, `max_output` 128,000 ("Context window: 1M
tokens · Max output: 128K tokens"). $4.00 input / $20.00 output per
million tokens, "the same as Opus 5.5" (Opus page). No introductory
rate. Cache reads $0.20/M, 5-minute cache writes $5/M, 1-hour cache
writes $8/M; batch is 50% off. Cache and batch tiers are not
represented in the schema. Fast mode ($8/$40) is a separate speed
option and is not stored.

## Ecosystem `[Editorial]`

Judgment: `integration_ease: high`, `maturity: stable`, as for
`claude-opus-5-5`. It is in Anthropic's public model catalog (models
overview, status "Active (latest)"), on the Claude API, Amazon Bedrock,
Claude Platform on AWS, Claude Models on Google Cloud and Microsoft
Foundry. Code written for Opus 5.5 can break on it (data retention,
editing earlier turns, schema checks), but it uses the same Messages
API, so integration ease stays `high`.

## Access

Five routes:

- Direct API: model page, Claude API id `claude-opus-5-6`.
- Amazon Bedrock: AWS model card, launch date December 21, 2026,
  lifecycle Active; ids `anthropic.claude-opus-5-6`,
  `us.anthropic.claude-opus-5-6`, `global.anthropic.claude-opus-5-6`.
  The card says to set data retention mode `aws_review` unless the
  account is approved for zero data retention on this model.
- Google Cloud: Google Cloud's model page lists "Model ID
  claude-opus-5-6", "Launch stage: Generally available", release date
  December 21, 2026.
- Microsoft Foundry: Microsoft lists `claude-opus-5-6` as "Hosted on
  Anthropic infrastructure: GA" only. Anthropic's model page: "On
  Microsoft Foundry, Claude Opus 5.6 requires the Hosted on Anthropic
  hosting option."
- Claude subscription: Anthropic's Opus page says "Opus 5.6 is available
  on Claude for Pro, Max, Ultra, and Team users, and for Enterprise
  users whose organization has it turned on." claude.com/pricing marks
  Opus as not included on Free and included on Pro, Max and Ultra.

Claude Platform on AWS and the Anthropic-managed Google Cloud service
are named by Anthropic but have no route type in this catalog, as for
earlier Claude entries.

`has_free_access: false`: the pricing table marks Opus as not included
on the Free plan, and the API has no free tier.

Data retention: "Claude Opus 5.6 requires 30-day data retention unless
your organization is eligible to use it with zero data retention." It
is listed as a Covered Model on Anthropic's data retention page.

## Sources

- [Release notes, December 21, 2026](https://platform.claude.com/docs/en/release-notes/overview)
- [Claude Opus 5.6 model page](https://platform.claude.com/docs/en/models/opus-5-6/overview)
- [What's new in Claude Opus 5.6](https://platform.claude.com/docs/en/models/opus-5-6/whats-new-opus-5-6)
- [Models overview](https://platform.claude.com/docs/en/models/overview)
- [Pricing](https://platform.claude.com/docs/en/about-claude/pricing)
- [Model deprecations](https://platform.claude.com/docs/en/about-claude/model-deprecations)
- [Data retention](https://platform.claude.com/docs/en/manage-claude/api-and-data-retention)
- [Claude Opus](https://www.anthropic.com/claude/opus) and [Claude pricing](https://claude.com/pricing)
- [Amazon Bedrock: Claude Opus 5.6](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-anthropic-opus-5-6.html)
- [Claude Opus 5.6 on Google Cloud](https://docs.cloud.google.com/gemini/platform/models/partner-models/claude/opus-5-6)
- [Claude models in Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/claude-models)

Accessed 2026-12-22, official documentation only.

## Verification result

New dataset entry proposed by the bot. Objective fields confirmed
against official pages; `audio` inferred; `json_mode` and languages
inherited/curated. Editorial ratings are judgment, pending the owner.
