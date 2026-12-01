# Claude Sonnet 4.5

Dataset entry: [`dataset/models/claude-sonnet-4-5.yaml`](../../dataset/models/claude-sonnet-4-5.yaml)
Last verified: 2026-08-10 (objective fields); lifecycle updated 2026-10-05

See [README.md](README.md) for what this document is (and isn't), and
`claude-opus-4-8.md` for why this and its sibling legacy Claude entries
were added. Admitted from the 2026-08-10 candidate research
(internal branch `research/model-candidates`, not published) — same admission pattern as the
other legacy Claude entries already in this catalog.

---

## Lifecycle

| Field | Value |
|-------|--------|
| API model name | `claude-sonnet-4-5-20250929` |
| Status | **Deprecated** |
| Deprecated | 2026-09-30 |
| Tentative retirement | 2026-11-30 |
| Recommended replacement | `claude-sonnet-5-5` (already in this catalog) |

Source: [Anthropic model deprecations](https://docs.anthropic.com/en/docs/about-claude/model-deprecations) (fetched 2026-10-05, as recorded by the bot; not independently re-fetched in the 2026-10-07 review).

Anthropic's Deprecated state means the model is still functional but no
longer recommended. Per `IMPLEMENTATION_NOTES.md` Iteration #22, whether
to remove deprecated entries from `dataset/models/` is a catalog-policy
decision not yet closed — this entry stays in the active dataset until
retirement or an explicit remove decision, with lifecycle recorded here.
`ecosystem.maturity` remains `stable` because `SCHEMA.md` has no
`legacy`/`deprecated` enum value.

**2026-10-14, `lifecycle` block (Iteration #28):** the policy above is decided. The YAML now records `status: deprecated`, `shutdown_date: "2026-11-30"`, `replacement: claude-sonnet-5-5`, re-checked on Anthropic's deprecations page the same day; `maturity` stays an editorial call and no longer has to carry this. The Decision Engine never recommends a `deprecated` model; this one is listed among the exclusions with its date and successor. The YAML and its access routes are removed on the shutdown date (`tests/test_catalog_dates.py` fails from that day).

---

## Identity

| Field      | Value                        |
|------------|--------------------------------|
| `id`       | `claude-sonnet-4-5`            |
| `name`     | Claude Sonnet 4.5              |
| `provider` | Anthropic                       |
| `version`  | `4.5`                           |
| `license`  | `proprietary`                   |

Dated pinned snapshot: `claude-sonnet-4-5-20250929`. Per Anthropic's
own note, dateless aliases before the 4.6 generation are convenience
pointers that resolve to this dated ID.

## Capabilities `[Objective]`

| Field                | Value | Notes |
|-----------------------|-------|-------|
| `vision`               | true  | Confirmed indirectly — Anthropic's vision docs classify all Claude models into a "High-resolution: Claude 4.7 and later" vs. "Standard: All other models" image-token table, placing Sonnet 4.5 in the Standard tier, implying support. Same confirmation depth as `claude-sonnet-4-6`'s ("consistent with every current-generation Claude model"), not independently stronger or weaker. |
| `audio`                | false | Not listed as supported — no audio content-block type in Anthropic's documented API. Same "not listed" convention already used for `claude-sonnet-4-6`. |
| `image_generation`     | false | Anthropic's own vision FAQ, verbatim: "No, Claude is an image understanding model only. It can interpret and analyze images, but it cannot generate, produce, edit, manipulate, or create images." Applies to all Claude models, no exception documented. |
| `tool_calling`         | true  | Confirmed via Anthropic's tool-use pricing table, which explicitly lists Claude Sonnet 4.5 with its own system-prompt token overhead row. |
| `structured_output`    | true  | Confirmed directly — `claude-sonnet-4-5-20250929` is explicitly named in the structured-outputs "Compatibility" list at `platform.claude.com/docs/en/build-with-claude/structured-outputs`. |
| `json_mode`            | true  | Same basis as `structured_output` — Anthropic doesn't distinguish a separate "JSON mode" flag from structured outputs. |

## Quality `[Editorial]`

| Field                    | Value    | Why |
|---------------------------|----------|-----|
| `reasoning`                | `medium` | Anthropic's own "Legacy models" table shows a real, sourced 7-month gap in reliable knowledge cutoff against Sonnet 4.6 (Jan 2025 vs. Aug 2025), and Sonnet 4.5 lacks adaptive thinking entirely ("No"), a capability Sonnet 4.6 has ("Yes") — two independent, dimension-relevant signals, same kind and strength already used to justify Opus 4.6's one-tier degradation below Opus 4.7/4.8 in this catalog. |
| `coding`                   | `medium` | Same evidence — cutoff gap and missing adaptive thinking bear directly on reasoning-adjacent capability. |
| `creative_writing`         | `medium` | **Not degraded.** Neither the cutoff gap nor the missing adaptive-thinking feature is evidence about writing style specifically — per `SCHEMA.md`'s evidence-based calibration principle, degradation is scoped to the dimension the evidence supports. Kept at Sonnet 4.6's own value, same precedent as Opus 4.6 keeping `creative_writing` unchanged relative to Opus 4.7/4.8 for the identical reason. |
| `instruction_following`    | `medium` | Same reasoning/coding evidence — cutoff and thinking-capability gaps plausibly affect reliability on complex instructions, same scoping already used for Opus 4.6. |

## Languages

Not independently reconfirmed this pass. Reused the same curated set
as the rest of the Claude family (see
[IMPLEMENTATION_NOTES.md, Iteration #1](../IMPLEMENTATION_NOTES.md#iteration-1)).

## Operational `[Objective]`

| Field              | Value      |
|----------------------|------------|
| `context_window`      | 200,000    |
| `max_output`           | 64,000     |

Confirmed directly against Anthropic's "Legacy models" table. The
oldest entry in that table by these two metrics — Opus 4.6/4.7/4.8 and
Sonnet 4.6 are all already at 1M context / 128K output; the
context-window jump happened at the 4.6 generation, not before.

## Cost `[Objective]`

| Field                    | Value  |
|----------------------------|--------|
| `input_per_million`         | $3.00  |
| `output_per_million`        | $15.00 |

Confirmed directly against the same table, cross-confirmed against
Anthropic's dedicated pricing page — identical to Sonnet 4.6's current
pricing despite being one generation older and rated lower.

## Ecosystem `[Editorial]`

| Field                | Value    | Why |
|------------------------|----------|-----|
| `integration_ease`      | `high`   | Same availability as the rest of the Claude family. |
| `maturity`              | `stable` | Still generally available — no "legacy" value in `SCHEMA.md`'s `maturity` enum, deliberately (see `claude-opus-4-8.md`). |

---

## Access

Standard Claude API, plus Amazon Bedrock, Claude Platform on AWS,
Google Cloud Vertex AI, and Microsoft Foundry, at (or close to) the
pricing in `cost.*` above.

**Free access (`access.has_free_access`):** `false`. Anthropic's
pricing FAQ describes only a one-time starter credit for new accounts
("New users receive a small amount of free credits to test the API"),
not continuous free access — same pattern as every Claude entry in
this catalog.

**2026-12-01, shut down and removed from the dataset:** Anthropic's [model deprecations](https://platform.claude.com/docs/en/about-claude/model-deprecations) page, re-read 2026-12-01, lists `claude-sonnet-4-5-20250929` (and the dateless alias `claude-sonnet-4-5`) as Retired, retirement date November 30, 2026, recommended replacement `claude-sonnet-5-5`. The same page says those dates apply to Anthropic-operated platforms (the Claude API, Claude Platform on AWS, Claude Models on Google Cloud (Anthropic managed), and Microsoft Foundry). Google's Vertex AI page says the model "will be shut down on November 30, 2026" (https://docs.cloud.google.com/vertex-ai/generative-ai/docs/partner-models/claude/sonnet-4-5) and Microsoft's Foundry retirement schedule lists 2026-11-30 (https://learn.microsoft.com/en-us/azure/foundry/concepts/model-lifecycle-retirement). Amazon Bedrock still serves it as a Legacy model until 2027-04-08 (2027-04-27 in us-gov-east-1 and us-gov-west-1) (https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-anthropic-claude-sonnet-4-5.html); Anthropic's page also notes it remains available there as a deprecated model. The shutdown date on the entry (2026-11-30) has been reached. The owner chose option (a): remove the YAML and all four access routes (Claude API, Amazon Bedrock, Vertex AI, Microsoft Foundry) per `CATALOG_BOT.md`, section 4, even though Bedrock's later EOL is still in force. This page stays as the record of the entry; it is no longer loaded by the engine. No other entry named this model as its `replacement`.

## Sources

- [Claude models overview, "Legacy models" section](https://platform.claude.com/docs/en/about-claude/models/overview) — pricing, context window, max output, knowledge cutoffs, thinking-mode status.
- [Claude API pricing](https://platform.claude.com/docs/en/about-claude/pricing) — cost cross-confirmation, free-credit FAQ.
- [Structured outputs](https://platform.claude.com/docs/en/build-with-claude/structured-outputs) — explicit model-compatibility confirmation.
- [Vision](https://platform.claude.com/docs/en/build-with-claude/vision) — resolution-tier table, image-generation FAQ.

Accessed 2026-08-10, official Anthropic documentation only.

## Verification result

New dataset entry. Objective fields confirmed, including an explicit
structured-outputs compatibility-list match (stronger sourcing than
the "inherited" gap most other Claude entries in this catalog carry
for that field). Quality calibration reviewed twice this session for
evidence scope — the first pass over-degraded `creative_writing`
without a dimension-specific signal; corrected to match Sonnet 4.6's
value once the error was caught (see this session's chat log for the
full reasoning trail, not reproduced here).
