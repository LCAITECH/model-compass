# Gemini 4 Argon

Dataset entry: removed on its shutdown date, 2026-12-15. The last version of `dataset/models/gemini-4-argon.yaml` and its access routes (`gemini-4-argon-direct-api`, `gemini-4-argon-ai-studio`) is at commit `7c4477c`.
Last verified: 2026-10-14 (access routes re-read 2026-10-17); lifecycle updated 2026-12-03

See [README.md](README.md) for what this document is (and isn't) and
the sourcing rule it follows. Admitted from the bot's PR #6 note
(Iteration #25) about Google's 2026-10-13 general availability; that
note and a third-party AI-generated news digest were not used as
sources for any field below. Every value was read from Google's own
pages (raw HTML, not a summarizer): the model page, the pricing page
and the models index.

---

## Lifecycle

| Field | Value |
|-------|--------|
| Status | Deprecated |
| Shutdown date | 2026-12-15 |
| Recommended replacement | `gemini-4-carbon` (already in this catalog). Google also suggests `gemini-4-neon` for faster responses; Neon is not in this catalog. |

Source: [Gemini deprecations](https://aistudio.google.com/docs/deprecations) (read 2026-12-03), the [model page](https://aistudio.google.com/docs/models/gemini-4-argon) and the [1 December 2026 release notes](https://aistudio.google.com/docs/changelog). Google's wording: "`gemini-4-argon` is deprecated. Effective December 15, 2026, it will no longer be available to select in Google AI Studio. API requests to `gemini-4-argon` will automatically route to `gemini-4-carbon` at Gemini 4 Carbon rates." The table lists shutdown date 15 December 2026 and recommended replacement `gemini-4-carbon`. This is not a literal endpoint shutdown: the id keeps accepting requests and is billed at Carbon rates. The Decision Engine never recommends a `deprecated` model; this one is listed among the exclusions with that date and successor. The YAML and its access routes are removed on the shutdown date (`tests/test_catalog_dates.py` fails from that day).

**Other surfaces, checked 2026-12-03.** There is no Vertex / Gemini Enterprise Agent Platform route in this catalog. Google Cloud's model-versions page lists Argon's retirement there as "October 13, 2027 or later", a floor rather than a date, so it is not stored as `shutdown_date` (https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-versions). The Agent Platform model page was also read (https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-argon); it does not publish a different fixed date.

## Naming note

Google also ran an earlier invite-only preview of Argon under the
"Fairwind Program" for cyber defenders (announcement blog, 2026-09-30).
This entry is the generally available `gemini-4-argon` on the Gemini
API; nothing about the invite-only program is modeled.

## Identity

| Field      | Value             |
|------------|-------------------|
| `id`       | `gemini-4-argon`  |
| `name`     | Gemini 4 Argon    |
| `provider` | Google            |
| `version`  | `4`               |
| `license`  | `proprietary`     |

## Capabilities `[Objective]`

Source for all rows: https://aistudio.google.com/docs/models/gemini-4-argon

| Field               | Value | Notes |
|---------------------|-------|-------|
| `vision`            | true  | "Inputs: Text, Image, Video, Audio, and PDF." |
| `audio`             | true  | Audio **input**; output is text only ("Audio generation: Not supported"). |
| `image_generation`  | false | "Image generation: Not supported." |
| `tool_calling`      | true  | "Function calling: Supported." |
| `structured_output` | true  | "Structured outputs: Supported." |
| `json_mode`         | true  | Not itemized separately on the model page; same basis as `gemini-3.8-flash` (schema-constrained output is this feature under another name). |

Documented but not represented in the schema: code execution, search
grounding, Google Maps grounding, URL context, file search, computer
use (Preview), thinking levels low/medium/high, implicit caching only
(explicit caching "not supported"), Batch/Flex/Priority inference.

## Quality `[Editorial]`

**Judgment calls, proposed for owner review.** None derive from
benchmark scores.

| Field                   | Value       | Why |
|-------------------------|-------------|-----|
| `reasoning`             | `very_high` | Google's own description: "our flagship reasoning model, built for complex software engineering, deep mathematical and scientific problem solving, autonomous multi-step agents." The scale has no tier above `very_high`, so a flagship claim lands at the ceiling, same as `gemini-3.8-flash` and `gemini-3.1-pro-preview`. |
| `coding`                | `very_high` | Same source: "complex software engineering" is the first stated purpose. |
| `creative_writing`      | `medium`    | No creative-writing claim in anything read. Kept at the conservative default used for `gemini-3.8-flash`. |
| `instruction_following` | `high`      | No dimension-specific claim found; kept at the `gemini-3.8-flash` value rather than guessed upward. A flagship could justify `very_high` (as `gemini-3.1-pro-preview` has); needs a source or an owner call. |

## Languages

**Not stated** on the model page. Reused the curated Gemini set
(`gemini-3.8-flash` / `gemini-3.7-flash`), the same known gap as the rest
of the Gemini family
([IMPLEMENTATION_NOTES.md, Iteration #1](../IMPLEMENTATION_NOTES.md#iteration-1)).

## Operational `[Objective]`

| Field            | Value     | Source |
|------------------|-----------|--------|
| `context_window` | 1,048,576 | Model page: "Context window (unified input and output token limit): 1,048,576". |
| `max_output`     | 65,536    | Model page: "65,536 (default synchronous) / up to 1,048,576 (with long decode)". |

`max_output` stores the **default** limit. The higher maximum of
1,048,576 tokens applies with long decode and is documented here only,
same convention as a second price tier (Iteration #24, #26). Note the
context window is described as a unified input-plus-output budget.

Rate limits: the rate-limits page lists no RPM/TPM/RPD for this model
(it points to AI Studio); batch enqueued-token limits are 5,000,000
(Tier 1), 500,000,000 (Tier 2), 1,000,000,000 (Tier 3).

## Cost `[Objective]`

Paid Tier, Standard, USD per 1M tokens
(https://aistudio.google.com/docs/pricing, re-read 2026-12-01):

| Field                | Value  |
|----------------------|--------|
| `input_per_million`  | $4.00  |
| `output_per_million` | $20.00 |

**Introductory price ended, 2026-12-01.** The introductory $2.00 / $10.00
ran through 2026-11-30. The pricing page now shows $4.00 / $20.00 with no
end date, so `cost.effective_until` and `cost.reverts_to` are removed and
`cost.*` holds the standard price (`CATALOG_BOT.md`, section 4). Output
includes thinking tokens. The route's caveat no longer mentions the
introductory price.

Not represented in the schema: context caching $0.20 (implicit only; $0.10
during the introductory price), Batch $2.00/$10.00, Flex the same as Batch,
Priority $7.20/$36.00. A "Contributor" tab shows $2.00/$10.00 for Argon, but
the page describes it as a private-preview tier offered on an invitation
basis, so it is not the public price. No long-context tier is listed. Search
grounding is 5,000 free requests per month (shared across Gemini 3 and
newer), then $14 per 1,000.

## Ecosystem `[Editorial]`

| Field              | Value    | Why |
|--------------------|----------|-----|
| `integration_ease` | `high`   | Same Gemini API surface as the rest of the family; also on AI Studio. |
| `maturity`         | `stable` | The Gemini API models index (https://aistudio.google.com/docs/models) lists Gemini 4 Argon under "Stable" and the model page lists "Stable: gemini-4-argon". This is the explicit stability label the `gemini-3.8-flash` entry was waiting for; it applies from day one. Computer use is separately marked Preview. |

---

## Access

Three routes (`dataset/access_routes/google/gemini-4-argon-*.yaml`):

- **Gemini API**, with a billing-linked project, at the `cost.*` above.
  The pricing page says "Gemini 4 Argon is not available on the Free
  tier", so **`access.has_free_access` is `false`**.
- **Gemini app**, on Google AI Pro and both Ultra tiers (Google's AI Pro
  page lists the "Gemini app with Gemini 4 Argon").
- **Google AI Studio**, on Google AI Pro and both Ultra tiers. The plans
  page lists "premium models like Gemini 4 Argon" under AI Pro and
  "advanced frontier models like Gemini 4 Argon" with the highest limits
  under AI Ultra, and says the model "is not available on the Free
  plan". The plan's quota applies only in the AI Studio web interface;
  API use is billed separately.

**Correction, 2026-10-17.** The AI Studio route was first recorded as
Ultra-only, from a plans page that said Argon was not available on the
Free or Google AI Pro plans (the pricing page said the same). Google
updated both pages (the plans page reads "Last updated 2026-10-16 UTC"):
AI Pro now lists Argon, and both pages name only the Free plan/tier as
excluded. The AI Studio unlock dialog ("needs a Google AI plan or a
Gemini API key") agrees, without naming a tier. That dialog is a UI
screen, not a source; the plans page is. Vertex / Gemini Enterprise Agent
Platform availability was not verified, so no cloud route is added.

**Antigravity route, proposed 2026-10-22 (owner request, Iteration #37).**
Google now names the model in Antigravity on two of its own pages. The
Google One plans page: "Expanded access to Gemini 4 Argon in Google
Antigravity and Google AI Studio" (AI Pro) and "Higher access to Gemini 4
Argon in Google Antigravity and Google AI Studio" (AI Ultra).
Antigravity's models page, "Reasoning model" table: Argon is not
available on "Free & Google AI Plus", available on Google AI Pro
("non-trial subscriptions only") and on Google AI Ultra, and "Not
available in Antigravity IDE. Available in the Antigravity App,
Antigravity CLI, and IDE extensions." The route
`gemini-4-argon-antigravity` uses the same shape as the Gemini app route
(a `consumer_subscription` surface on the three plans, not for
production). Antigravity's quota is refreshed every five hours with a
weekly cap, not published in tokens (Antigravity plans page).

**Correction, 2026-10-27.** Re-read with the page rendered in a browser
(English), Argon's row on Antigravity's models page carries a dagger note,
not the Claude rows' note: "Available with paid Google AI Pro plans or on
trial with eligible premium devices." The "non-trial subscriptions only" text
quoted above belongs to the Claude rows, and the "Not available in
Antigravity IDE" sentence is not on the page. The route caveat and the
`google#antigravity` guide no longer say either.

**2026-12-03, Antigravity route removed.** Antigravity's models page,
re-read 2026-12-03, now lists Gemini 4 Argon as available on Enterprise
only: "❌" for Free & Google AI Plus, Google AI Pro and Google AI Ultra,
"✅" for Enterprise. The pricing page lists Argon only under the
Business plan via Google Cloud / Gemini Enterprise, not under Individual,
Pro or Ultra. The plans page names Neon, Carbon and Hydrogen for paid
Pro, and does not name Argon there. The Google One plans page, read the
same day, no longer names Argon under Antigravity. Gemini Enterprise is
not a consumer plan in this catalog, so the `gemini-4-argon-antigravity`
route is removed. The model stays, with its other routes.

**2026-12-03, deprecation and Gemini app route.** Google's deprecations
page, model page and 1 December 2026 release notes announce the
deprecation described in Lifecycle above. The Gemini API and AI Studio
routes stay until 2026-12-15, with caveats for the auto-route and the
loss of the AI Studio selector. The Gemini app route is removed: the
[About Gemini models](https://support.google.com/gemini/answer/18648722)
help page, read 2026-12-03, lists Hydrogen, Neon and (on Ultra) Carbon,
and does not name Argon; the [Google AI Pro](https://support.google.com/googleone/answer/14534406)
page now says "Gemini app with Gemini 4 Neon and Veo", and the
[Google AI Ultra](https://support.google.com/googleone/answer/16286513)
page says "Gemini app with access to Gemini 4 Carbon". None of those
official pages publishes a date for the app removal, so none is stored.

## Sources

- https://aistudio.google.com/docs/models/gemini-4-argon — identity, modalities, token limits, capabilities, stability (page updated 2026-10-13 UTC).
- https://aistudio.google.com/docs/pricing — prices, caching, free-tier exclusion (re-read 2026-10-17: prices unchanged, "AI Pro" no longer named as excluded).
- https://aistudio.google.com/docs/google-ai-plans — which plans include the model in AI Studio (read 2026-10-17, page updated 2026-10-16 UTC).
- https://support.google.com/googleone/answer/14534406 — Gemini app on AI Pro.
- https://aistudio.google.com/docs/models — "Stable" label.
- https://aistudio.google.com/docs/rate-limits — batch limits.
- https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-argon/ — positioning, Ultra mention, Fairwind context (dated 2026-09-30).
- https://antigravity.google/docs/models and https://antigravity.google/docs/plans — Antigravity availability by plan and quotas (read 2026-10-22).
- https://one.google.com/intl/en_us/about/google-ai-plans/ — Argon in Antigravity on AI Pro and Ultra (read 2026-10-22).
- https://aistudio.google.com/docs/deprecations — deprecation, 15 December 2026 date, Carbon replacement and auto-route wording (read 2026-12-03).
- https://aistudio.google.com/docs/models/gemini-4-argon — same deprecation wording (read 2026-12-03).
- https://aistudio.google.com/docs/changelog — 1 December 2026 release note (read 2026-12-03).
- https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-versions — Agent Platform retirement "October 13, 2027 or later" (read 2026-12-03).
- https://support.google.com/gemini/answer/18648722 — Gemini app model list, Argon not named (read 2026-12-03).
- https://support.google.com/googleone/answer/14534406 and https://support.google.com/googleone/answer/16286513 — Pro and Ultra app wording, Argon not named (read 2026-12-03).

All accessed 2026-10-14.

## Verification result

New entry. Objective fields confirmed against Google's own pages,
except `languages` (not published, curated set reused) and `json_mode`
(not itemized, inferred from structured outputs). Quality ratings are
editorial and flagged for owner review.

**2026-12-15, shut down and removed from the dataset:** Google's [deprecations page](https://aistudio.google.com/docs/deprecations), read as raw HTML on 2026-12-15, lists `gemini-4-argon` with shutdown date "December 15, 2026" and recommended replacement `gemini-4-carbon`: "`gemini-4-argon` is deprecated. Effective December 15, 2026, it will no longer be available to select in Google AI Studio. API requests to `gemini-4-argon` will automatically route to `gemini-4-carbon` at Gemini 4 Carbon rates." The shutdown date has been reached, so `dataset/models/gemini-4-argon.yaml` and its access routes (`gemini-4-argon-direct-api`, `gemini-4-argon-ai-studio`) are removed (`CATALOG_BOT.md`, section 4). This page stays as the record of the entry; it is no longer loaded by the engine.
