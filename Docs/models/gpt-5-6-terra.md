# GPT-5.6 Terra

Dataset entry: [`dataset/models/gpt-5-6-terra.yaml`](../../dataset/models/gpt-5-6-terra.yaml)
Last verified: 2026-10-07

See [README.md](README.md) for what this document is (and isn't) and
the sourcing rule it follows. Admitted from the 2026-10-06/07 daily
audits as the still-documented GPT-5.6 mid tier (OpenAI's deprecations
page also names it as the recommended replacement for several
outgoing snapshots, including `gpt-5-mini-2025-08-07`).

## Naming note

Official API id `gpt-5.6-terra` → catalog `gpt-5-6-terra` (dot →
hyphen). Terra is the durable mid capability tier between Sol and Luna.

---

## Identity

| Field      | Value            |
|------------|------------------|
| `id`       | `gpt-5-6-terra`  |
| `name`     | GPT-5.6 Terra    |
| `provider` | OpenAI           |
| `version`  | `5.6`            |
| `license`  | `proprietary`    |

## Capabilities `[Objective]`

| Field                | Value | Notes |
|-----------------------|-------|-------|
| `vision`               | true  | Image input only. |
| `audio`                | false | Audio not supported. |
| `image_generation`     | false | Text-only native output. |
| `tool_calling`         | true  | Function calling Supported. |
| `structured_output`    | true  | Structured outputs Supported. |
| `json_mode`            | true  | Inherited/curated. |

## Quality `[Editorial]`

| Field                    | Value    | Why |
|---------------------------|----------|-----|
| `reasoning`                | `high`   | Official: "roughly corresponds to the mini model tier used in earlier GPT-5 families" — matched to `gpt-5-mini`'s ratings, not inferred from price alone. |
| `coding`                   | `medium` | Same mini-tier correspondence. |
| `creative_writing`         | `medium` | Same. |
| `instruction_following`    | `high`   | Same. |

## Languages

Curated set reused from `gpt-5-6-sol` (Iteration #1).

## Operational `[Objective]`

| Field              | Value      |
|----------------------|------------|
| `context_window`      | 1,050,000  |
| `max_output`           | 128,000    |

Confirmed on the model page.

## Cost `[Objective]`

| Field                    | Value  |
|----------------------------|--------|
| `input_per_million`         | $2.00  |
| `output_per_million`        | $12.00 |

Confirmed on the model page and OpenAI's 2026-07-30 price-performance
announcement (Terra reduced to this rate).

## Ecosystem `[Editorial]`

| Field                | Value    | Why |
|------------------------|----------|-----|
| `integration_ease`      | `high`   | Same API surface as the GPT-5.6 family. |
| `maturity`              | `stable` | Generally available; still listed with a full model page and named as a deprecation replacement target. |

## Access

Standard OpenAI API. **Free access:** `false` (Free tier Not
supported on the model page).

**ChatGPT route removed, 2026-12-25.** OpenAI's Model Release Notes
([help.openai.com](https://help.openai.com/en/articles/9624314-model-release-notes)),
entry of December 23, 2026, "Retiring GPT-5.6 Sol and Terra in ChatGPT and
Codex": "We’ve retired GPT-5.6 Sol in Chat and GPT-5.6 Sol and Terra in Work
for eligible paid users." and "If you’re signed in with ChatGPT and have
access to a supported replacement, Codex switches models when you send your
next message in an affected thread." The same entry adds: "Daybreak Blue
users and workspaces keep their existing access to GPT-5.6 Sol and GPT-5.6
Terra. Workspaces with UAE inference residency keep GPT-5.6 Terra for now."
and "This change doesn’t affect the OpenAI API." The retirement was
announced on November 23, 2026 ("We’re targeting December 23 (starting at
10 AM PT) to retire GPT-5.6 Sol in Chat and GPT-5.6 Sol and Terra in ChatGPT
Work and Codex."). The [Codex changelog](https://developers.openai.com/codex/changelog),
entry of 2026-12-02, says Codex removed GPT-5.6 Sol and GPT-5.6 Terra from
the model picker for most users on December 2, 2026, and that from
December 23 Codex switches GPT-5.6 Sol to GPT-6.2 Sol and GPT-5.6 Terra to
GPT-6.1 Terra. The `gpt-5-6-terra-chatgpt-subscription` route is removed; the
model and its direct API route stay, `lifecycle` unchanged. Daybreak Blue
and the UAE-residency workspaces are not plans in this catalog.
Contradiction, re-read 2026-12-25: the plan comparison table on
[chatgpt.com/pricing](https://chatgpt.com/pricing/) still marks GPT-5.6
Terra as "Yes" on Plus and "Unlimited*" on Pro, the source this route was
built on (consulted 2026-10-14). The owner chose to follow the release
notes.

## Sources

- [GPT-5.6 Terra model page](https://developers.openai.com/api/docs/models/gpt-5.6-terra)
- [Advancing the price-performance frontier with GPT-5.6](https://openai.com/index/advancing-the-price-performance-frontier-with-gpt-5-6/)
- [OpenAI deprecations](https://developers.openai.com/api/docs/deprecations)

Accessed 2026-10-07, official OpenAI documentation only.

## Verification result

New dataset entry. Objective fields confirmed. Editorial ratings
aligned to OpenAI's explicit mini-tier correspondence.
