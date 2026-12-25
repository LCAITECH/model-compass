# GPT-5.6 Sol

Dataset entry: [`dataset/models/gpt-5-6-sol.yaml`](../../dataset/models/gpt-5-6-sol.yaml)
Last verified: 2026-08-27 (Cost only — see Cost section; other fields
last verified 2026-08-10 as noted below)

See [README.md](README.md) for what this document is (and isn't) and
the sourcing rule it follows. Admitted from
the 2026-08-10 candidate research (internal branch
`research/model-candidates`, not published) — **replaced GPT-5 as OpenAI's current
flagship**, GA since 2026-07-09.

## Naming note

OpenAI's own model ID uses a dot (`gpt-5.6-sol`, confirmed on
`developers.openai.com/api/docs/models/gpt-5.6-sol`). No file in this
dataset uses a literal dot — the established convention converts
version dots to hyphens (`claude-sonnet-4-6` for "4.6"). This entry's
`id` follows that same convention: `gpt-5-6-sol`. "Sol" is a durable
capability-tier identifier (OpenAI's own framing: "the number
identifies a model's generation, while Sol, Terra, and Luna identify
durable capability tiers"), kept in `name`, not folded into a suffix
like "mini"/"nano".

---

## Identity

| Field      | Value          |
|------------|----------------|
| `id`       | `gpt-5-6-sol`  |
| `name`     | GPT-5.6 Sol    |
| `provider` | OpenAI         |
| `version`  | `5.6`          |
| `license`  | `proprietary`  |

## Capabilities `[Objective]`

| Field                | Value | Notes |
|-----------------------|-------|-------|
| `vision`               | true  | Model page: "Input: Text and image"; "Vision/image input ✓". |
| `audio`                | false | Model page: "Audio input ✗", "Audio output ✗". |
| `image_generation`     | false | Native output is text-only; image generation reachable only as a separate Responses API tool, same distinction already drawn for `gpt-5` — not a native output modality. |
| `tool_calling`         | true  | Model page: "Function calling ✓", plus web_search/file_search/code_interpreter/computer_use tools listed. |
| `structured_output`    | true  | Model page: "Structured outputs ✓". |
| `json_mode`            | true  | Not independently confirmed per-model this pass — same basis already used for `gpt-5` (structured_output confirmed, JSON mode specifically not itemized separately by OpenAI). Inherited/curated. |

## Quality `[Editorial]`

| Field                    | Value       | Why |
|---------------------------|-------------|-----|
| `reasoning`                | `very_high` | OpenAI's own official framing (`deploymentsafety.openai.com`, first-party domain): "our new flagship model," "sets a new standard for both intelligence and efficiency... outperforming previous and competing frontier models," "state-of-the-art results across coding, knowledge work, cybersecurity, and science." GPT-5 was already `very_high` here — this evidence supports Sol staying at that same ceiling as the new flagship, not exceeding a scale that has no higher rung. |
| `coding`                   | `very_high` | Same evidence — "state-of-the-art results across coding" explicitly named. |
| `creative_writing`         | `high`      | No official statement specifically addresses creative writing quality for this model — kept at the same catalog-wide ceiling already applied to `gpt-5` ("no model in this dataset is rated `very_high` on creative writing yet"), not bumped just because other dimensions were. |
| `instruction_following`    | `very_high` | Consistent with the flagship, tool-using, "state-of-the-art" positioning. |

Per `SCHEMA.md`'s evidence-based calibration principle: this rating is
identical to `gpt-5`'s, deliberately — the sourced evidence
("flagship," "outperforming... frontier models") supports Sol
remaining at the existing top of the 4-level scale, not an automatic
bump simply for being the newer release. A benchmark claim surfaced
during research (an "Agents' Last Exam" score allegedly beating Claude
Fable 5) was explicitly excluded here — it could not be confirmed
against a directly-fetched first-party OpenAI page, only a
WebSearch-indexed snippet, and this catalog does not use benchmark
scores as an editorial source regardless of confirmation status (see
`SCHEMA.md`'s Objective vs. Editorial section).

## Languages

Not independently reconfirmed this pass — OpenAI does not publish an
explicit per-model language list. Reused the same curated set as
`gpt-5`/`gpt-5-mini` (same provider family), itself a curated list, not
an OpenAI-published fact (see
[IMPLEMENTATION_NOTES.md, Iteration #1](../IMPLEMENTATION_NOTES.md#iteration-1)).

## Operational `[Objective]`

| Field              | Value      |
|----------------------|------------|
| `context_window`      | 1,050,000  |
| `max_output`           | 128,000    |

Confirmed directly against the official model page ("Context window:
1.05M tokens"; a 922K-token input sub-limit exists within that total,
same style of nuance already noted for `gpt-5`/`gpt-5-mini`'s
272,000-token input sub-limit).

## Cost `[Objective]`

| Field                    | Value                        |
|----------------------------|------------------------------|
| `input_per_million`         | $5.00                        |
| `output_per_million`        | $30.00                       |

**Promotional pricing ended, re-read 2026-12-01.** The promotional price
($4.00/$20.00) ran through 2026-11-30. OpenAI's pricing page
(`developers.openai.com/api/docs/pricing`, Standard, short context) now lists
`gpt-5.6-sol` at $5.00 input, $0.50 cached input, $30.00 output, and the model
page (`developers.openai.com/api/docs/models/gpt-5.6-sol`) shows $5.00 input,
$0.50 cached input, $30.00 output. Neither page carries the promotional
footnote any more. `cost.effective_until` and `cost.reverts_to` are removed and
`cost.*` holds the standard price (`CATALOG_BOT.md`, section 4). The history
below is kept as it was written.

**Promotional pricing, re-confirmed 2026-08-27.** OpenAI dropped
GPT-5.6 Sol's price on 2026-08-21; `developers.openai.com/api/docs/pricing`
states directly: "GPT-5.6 Sol's promotional pricing is available at
least through November 21, 2026." Read directly in-browser, not via
summarization tooling, against the live pricing table (standard,
short-context tier: $4.00/$20.00 shown explicitly next to `gpt-5.6-sol`).
The dataset entry now uses `cost.effective_until`/`cost.reverts_to`
(`SCHEMA.md`, added 2026-08-17 for `gemini-3.6-flash`/`gemini-3.7-flash`,
first applied to an OpenAI model here) instead of overwriting
`cost.*` with a bare number — same display-only pattern, same
manual-correction caveat once the date passes.

**Promotional end date, re-read 2026-11-19.** The pricing page
(`developers.openai.com/api/docs/pricing`) and the model page
(`developers.openai.com/api/docs/models/gpt-5.6-sol`, which shows $4 input
and $20 output) now both say "GPT-5.6 Sol's promotional pricing is
available until November 30, 2026." "November 21" appears on neither page;
the 2026-08-21 changelog entry still says "at least through November 21,
2026". OpenAI extended the offer, so `cost.effective_until` moves to
2026-11-30, the last day the price holds (`CATALOG_BOT.md`, section 4). The
standard $5.00/$30.00 in `cost.reverts_to` is unchanged: neither page prints
it, and it follows from the changelog entry, which describes $4/$20 as
"20% lower input pricing and 33% lower output pricing".

Additional tiers not represented in the schema (pricing table read
2026-12-01): cached input $0.50/M, 30-minute cache write $6.25/M, and
long-context $10.00/$45.00 (through 2026-11-30 they were $0.40, $5.00 and
$8.00/$40.00) —
same tiered-pricing friction already logged in `IMPLEMENTATION_NOTES.md`
Iteration #5, standard short-context tier used here consistent with
every other entry in this catalog.

## Ecosystem `[Editorial]`

| Field                | Value    | Why |
|------------------------|----------|-----|
| `integration_ease`      | `high`   | Same API surface as the rest of the GPT-5 family. |
| `maturity`              | `stable` | Generally available following a limited preview — GA rollout confirmed 2026-07-09. |

---

## Access

Standard OpenAI API at the pricing in `cost.*` above.

**Free access (`access.has_free_access`):** `false`. OpenAI's own
announcement (`openai.com`/`help.openai.com`) states free-tier ChatGPT
users are defaulted to GPT-5.6 Luna (a different, cheaper tier), not
Sol — Sol itself requires ChatGPT Plus or higher, or API billing. No
continuous free path to this specific model exists, same pattern as
every other OpenAI entry in this catalog.

**Note for the project:** with GPT-5.6 Sol confirmed GA and
explicitly framed by OpenAI as the flagship replacing GPT-5, the
existing `gpt-5.yaml` entry is now in the same "superseded, still
priced/available" position as the legacy Claude entries already in
this dataset. Flagging this as an observation for a future session —
out of scope for this admission, which only concerns the six
candidates approved this session.

**ChatGPT route removed, 2026-12-25.** OpenAI's Model Release Notes
([help.openai.com](https://help.openai.com/en/articles/9624314-model-release-notes)),
entry of December 23, 2026, "Retiring GPT-5.6 Sol and Terra in ChatGPT and
Codex": "We’ve retired GPT-5.6 Sol in Chat and GPT-5.6 Sol and Terra in Work
for eligible paid users." and "If you’re signed in with ChatGPT and have
access to a supported replacement, Codex switches models when you send your
next message in an affected thread." The same entry adds: "Daybreak Blue
users and workspaces keep their existing access to GPT-5.6 Sol and GPT-5.6
Terra." and "This change doesn’t affect the OpenAI API." The retirement was
announced on November 23, 2026 ("We’re targeting December 23 (starting at
10 AM PT) to retire GPT-5.6 Sol in Chat and GPT-5.6 Sol and Terra in ChatGPT
Work and Codex."). The [Codex changelog](https://developers.openai.com/codex/changelog),
entry of 2026-12-02, says Codex removed GPT-5.6 Sol and GPT-5.6 Terra from
the model picker for most users on December 2, 2026, and that from
December 23 Codex switches GPT-5.6 Sol to GPT-6.2 Sol and GPT-5.6 Terra to
GPT-6.1 Terra. The `gpt-5-6-sol-chatgpt-subscription` route is removed; the
model and its direct API route stay, `lifecycle` unchanged. Daybreak Blue is
not a plan in this catalog. Contradiction, re-read 2026-12-25: the plan
comparison table on [chatgpt.com/pricing](https://chatgpt.com/pricing/)
still marks GPT-5.6 Sol as "Yes" on Plus and "Unlimited*" on Pro, the
source this route was built on (consulted 2026-10-14). The owner chose to
follow the release notes.

## Sources

- [GPT-5.6 Sol model page](https://developers.openai.com/api/docs/models/gpt-5.6-sol) — capabilities, context window, max output, id.
- [OpenAI API pricing](https://developers.openai.com/api/docs/pricing) — cost fields.
- [GPT-5.6 system card](https://deploymentsafety.openai.com/gpt-5-6-preview) — flagship framing, "state-of-the-art" language (first-party OpenAI subdomain).
- OpenAI's GPT-5.6-in-ChatGPT announcement (`help.openai.com`) — free-tier routing to Luna, not Sol.

Accessed 2026-08-10, official OpenAI documentation only. Two pages
(`openai.com/index/gpt-5-6/`, one `help.openai.com` article) returned
HTTP 403 on direct fetch during this research pass — corroborated
instead via the first-party `deploymentsafety.openai.com` system card
and WebSearch-indexed snippets of the blocked pages, never via
aggregators.

## Verification result

New dataset entry. Objective fields confirmed against official
documentation. `json_mode` and `languages`/`language_quality` flagged
as inherited/curated, same recurring gap as `gpt-5`. `id` naming
resolved by explicit project convention (dot → hyphen), documented
above.

**2026-08-27 re-audit (Cost only):** price drop to $4.00/$20.00
confirmed directly against the live OpenAI pricing page; no other
field re-checked this pass.
