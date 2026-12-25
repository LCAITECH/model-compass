# IMPLEMENTATION_NOTES.md — Model Compass

This document is not one of the 7 official project documents. It is a
running log of friction discovered while implementing against
`SCHEMA.md` and `ARCHITECTURE.md`. It is allowed to be incomplete,
informal, and out of date — its only job is to keep observations from
being lost until there's enough evidence to act on them.

An observation here does not mean the schema or architecture is wrong.
It means something was noticed. Most observations should stay
observations. A schema or architecture change is a separate, deliberate
decision made in `SCHEMA.md` / `ARCHITECTURE.md` directly, only after a
pattern repeats — not on the first, second, or even third occurrence in
isolation.

---

## Iteration #1

**Observation**
Several providers (OpenAI, Anthropic, DeepSeek) don't publish an
explicit language list. Curated a reasonable list from public docs
and practical usage in those 3 cases.

**Current decision**
No schema change. Treat as a documentation/process gap, not a
schema gap — `languages` as a field is correct; what's missing (if
anything) is guidance for contributors on this edge case.

**Status**
Observation only. Review after ~20-30 dataset entries, once we can
tell a real pattern from a coincidence of which providers we loaded
first.

---

## Iteration #2

**Observation**
Third-party pricing/spec aggregators (OpenRouter, pricepertoken,
llm-stats, etc.) frequently mix up model versions — e.g. surfacing
GPT-5.4 figures under a GPT-5 search, or Mistral Large 2 figures under
"Mistral Large". Only the provider's own docs could be trusted to
identify which version was actually being described.

**Current decision**
No schema change. This isn't a gap in what fields exist — it's a
sourcing discipline problem. `SCHEMA.md` and `CONTRIBUTING.md` already
say objective fields must come from official provider documentation;
this is a data point confirming why that rule exists, not a reason to
add a new one.

**Status**
Observation only. Worth revisiting only if it turns into a recurring
contributor mistake once external Pull Requests start landing (Phase
5, Community & Governance) — at that point it might warrant an
explicit callout in `CONTRIBUTING.md` about not trusting aggregators.

---

## Iteration #3

**Observation**
`operational.max_output` is not always documented as a distinct,
explicit number. Some providers report it plainly (OpenAI, DeepSeek);
others report a context window without separately confirming the true
output ceiling, so it had to be inferred as equal to the context
window from what the model card actually stated (e.g. Mistral Large
3).

**Current decision**
No schema change. The field definition is correct; this is a
data-collection nuance (objective fields sometimes need reasonable
inference from adjacent published facts, not always a direct lookup)
rather than evidence the field is wrong or missing something.

**Status**
Observation only. Revisit if this inference pattern becomes common
enough that `SCHEMA.md` should say explicitly how to handle it.

---

## Iteration #4

**Observation**
Two of the five example models from `HANDOFF.md` had drifted by the
time they were actually loaded: DeepSeek V3 is no longer served by
DeepSeek's API (replaced by V4), and Mistral Large is now Mistral
Large 3 — Apache 2.0 / open-weights, not proprietary as the original
example assumed.

**Current decision**
No schema or architecture change. This is catalog drift, not a schema
gap — the schema handled both substitutions (DeepSeek V4 Flash,
Mistral Large 3) without any friction. It's a preview of an ongoing
reality: `dataset/` entries and even example model choices in docs
will keep drifting out from under the project over time.

**Status**
Observation only. Confirms the value of the planned dataset-update
pipeline noted in `HANDOFF.md` ("Ideas anotadas pero explícitamente NO
comprometidas todavía") — not an argument to build it now.

---

## Iteration #5

**Observation**
`cost.input_per_million` / `cost.output_per_million` assume one price
per model, but real provider pricing is frequently more granular than
that. This has now shown up independently at least three times:
Gemini 2.5 Flash prices audio input separately from text/image/video
input ($1.00/M vs $0.30/M); Claude Sonnet 5 has distinct 5-minute and
1-hour prompt-caching write rates plus a cache-hit rate, on top of base
input/output pricing; and Gemini 2.5 Pro charges a materially different
rate above a 200k-token prompt threshold ($2.50/$15.00 vs $1.25/$10.00).
In every case, the dataset entry uses the standard/base-tier price a
typical first request would hit, and the more granular real pricing is
documented in that model's `docs/models/*.md` file, not silently
dropped.

**Current decision**
No schema change yet, per this file's own discipline (2-3 independent
occurrences before proposing one) — this is the third, so it's now
explicitly on the table rather than a coincidence. Options if this
keeps happening as more models are added (not decided, just named for
whoever picks this up): (a) keep `cost.*` as a single "typical" price
and treat the granularity gap as `docs/models/`'s job, which is what's
happening today by default; or (b) add an optional `cost.notes` free-text
field to `SCHEMA.md` for exactly this kind of nuance, so it's visible
from the YAML itself and not only from the audit-trail doc. Not
proposing (b) yet — raise it with the project owner before acting on
it, per `AGENTS.md`.

**Status**
Observation, now with three independent occurrences. Worth an explicit
decision (not necessarily a schema change) next time schema/architecture
gets a deliberate look, rather than staying an open-ended "watch this."

---

## Iteration #6

**Observation**
Models surfaced through Google Antigravity (an IDE/agent product, not
the public Gemini API) — specifically "Gemini 3.1 Pro" and
Claude Sonnet 4.6 / Opus 4.6 "(thinking)" — don't cleanly meet the
model admission criteria in `CONTRIBUTING.md`. Two separate problems,
not one: (1) Antigravity's own docs (`antigravity.google/docs/models`)
don't publish per-token pricing at all, only subscription-tier rate
limits (Free/Plus/Pro/Ultra/Enterprise) — there's no objective number
to put in `cost.*`. (2) A thread on Google's own AI Developers forum
claims Antigravity's model labels don't reliably match what's actually
deployed (e.g. a labeled "Gemini 3 Pro" allegedly actually being
"Gemini 2.0 Flash" under the hood) — unverified, but exactly the kind
of reliability problem the "official docs only, no aggregators" rule
exists to guard against, even though Antigravity is Google's own
product. Separately: "(thinking)" isn't a distinct model on Anthropic's
own API — it's the `thinking.type: "enabled"` request parameter,
confirmed against Anthropic's official models table. Sonnet 4.6 and
Opus 4.6 *do* qualify on their own (see the dataset additions in this
same pass), just not as "-thinking" variants.

**Current decision**
No schema change. Not a schema gap — it's a sourcing gap, same
category as Iteration #2 (aggregators). These stay out of the
dataset until Google publishes real per-token pricing for
Antigravity-exposed models through an official channel, or until the
labeling-accuracy concern is resolved by a source better than one
forum thread.

**Status**
Observation only. Revisit if Google ever ships Antigravity models
through the standard token-priced Gemini API, which would make this
moot.

---

## Iteration #7

**Observation**
Two more models researched this pass didn't clear the admission bar,
plus one non-model that shouldn't be researched as one:

- **NVIDIA NIM** isn't a model at all — it's an inference-serving
  platform (like Bedrock, Vertex AI, or Antigravity) that re-hosts
  other providers' models (Llama, Mistral Large, and ~140 others) as
  hosted endpoints or self-hosted containers. Confirmed via NVIDIA's
  own developer docs. Nothing to add under this name; if a specific
  model NIM happens to host isn't already in the dataset, that model
  (e.g. a Llama release) is the right thing to research, not "NIM."
- **Mistral Medium 3.5** is real (confirmed via `docs.mistral.ai` and
  `mistral.ai/news`), but every pricing number findable for it came
  from third-party aggregators (OpenRouter, artificialanalysis.ai,
  pricepertoken.com, others) — explicitly disallowed as a source for
  `[Objective]` fields. Mistral's own model-card URL for it
  (`/models/model-cards/mistral-medium-3-5`) 404s, and the official
  pricing page only gives a worked example for Mistral Large, not
  Medium 3.5 specifically.
- **Grok 4.5** (xAI) has an official, sourced context window (500,000
  tokens) and pricing (tiered above/below 200k tokens — a fourth
  independent instance of the Iteration #5 friction), but **no
  official source states `max_output`**, checked across both the
  model-specific page and the general models listing. `SCHEMA.md`
  requires every operational field, so this one field being unsourced
  blocks the whole entry, even though everything else about it is
  confirmed. Also noted, not fully resolved: the model's own docs page
  referred to the provider as "SpaceXAI" rather than the commonly known
  "xAI" — possible rebrand, possible page error, not chased down
  further this pass.

**Current decision**
No schema change — this is the admission-criteria policy from
`CONTRIBUTING.md` working exactly as designed. Neither model enters
`dataset/models/` until the missing objective field has an official
source.

**Status**
Pending. Revisit Mistral Medium 3.5 if Mistral publishes its own
pricing page entry. Revisit Grok 4.5 if xAI publishes a max-output
value, and resolve the "SpaceXAI" naming question at that point too.

---

## Iteration #8

**Observation**
A dedicated research pass (2026-08-09, prompted by the NVIDIA NIM
investigation in Iteration #7) looked at free/no-cost access paths
across six providers — NVIDIA NIM, Google Gemini, Anthropic, OpenAI,
DeepSeek, Groq — to see whether "free access" could be represented as
an objective schema field (e.g. `rpm`/`tpm`/`rpd` limits). It can't, at
least not as raw numbers, and the reason itself is the useful finding:

- **Groq** publishes a real, stable, per-model rate-limit table on its
  own docs (`console.groq.com/docs/rate-limits`) — the one case where a
  citable official number actually exists.
- **Google** explicitly does *not* publish a fixed table for the
  interactive API — its own rate-limits page states limits "depend on
  a variety of factors... can be viewed in Google AI Studio" and
  points to a dashboard, not a static doc. Any "5 RPM for Pro" figure
  in circulation comes from aggregators re-describing that dashboard,
  not from Google.
- **NVIDIA NIM** never publishes a rate-limit number anywhere in its
  own docs (`docs.api.nvidia.com/nim/docs/product` — checked directly,
  no mention at all). The "~40 RPM" figure that circulates is NVIDIA
  Developer Forum folklore, informally acknowledged by NVIDIA staff as
  "dependent on model, use-case, and current traffic" rather than a
  fixed guarantee. Confirmed independently by the project owner's own
  account dashboard, which does show "Up to 40 rpm" — real, but a
  per-account, logged-in view, not a public documented fact the way
  `SCHEMA.md`'s `[Objective]` fields require (sourced from public
  provider documentation, reproducible by anyone).
- **Anthropic** confirms in its own docs that new accounts get "a small
  amount of free credits" but deliberately never states the figure
  (commonly reported as $5 by third parties). No continuous free tier,
  trial only.
- **OpenAI**'s current docs mention a "Free" tier at "$100/month" for
  users in allowed geographies, which contradicts older third-party
  reports of a one-time $5 credit — ambiguous enough that it wasn't
  chased further this pass.
- **DeepSeek** confirms no free tier at all, anywhere in its official
  pricing docs.

Knowledge-cutoff dates came up in the same discussion: Llama 3.1 (Dec
2023) and GPT-OSS-120B (Jun 2024) — both official model cards — are
genuinely older, but that's a property of *those specific* open-weight
models being older, not a property of "NIM" or "free access" as a
category. DeepSeek V4 Pro, also hosted on NIM, has an April 2026
cutoff. Free/cheap access and stale cutoff correlate for older
commodity open-weight releases, but it isn't a rule of the hosting
platform.

**Current decision**
No schema change. Putting raw `rpm`/`tpm`/`rpd` numbers into `SCHEMA.md`
would violate the project's "never fabricate precision" principle for
5 of the 6 providers checked — citing a Groq number next to a NVIDIA
forum number next to a Google dashboard snapshot would misrepresent
all three as equally solid facts, when they aren't.

What was proposed instead, for the project owner to decide on
explicitly (not applied yet, per this file's own discipline of raising
before editing): a single boolean, `has_free_access`, with a
deliberately narrow definition — *"there currently exists an official,
documented way to use this specific model without paying for API
usage, even if rate-limited or otherwise restricted."* `true` only
when a specific model has demonstrable official free access (Groq's
documented free-tier models, Google AI Studio's free-tier models);
`false` by default, including for Anthropic (one-time trial credit
isn't continuous free access) and for any model where free access is
suspected but not officially confirmed — never `true` by inference.
This is a "does a documented path exist" fact, not a "how generous is
it" fact — the unstable part (exact limits, how long they last, what
conditions apply) stays out of the schema entirely and continues to
live in `docs/models/*.md`'s existing "Access" section, in prose, the
same place subscription-vs-API nuance already lives.

Proposed downstream use, also not implemented: `has_free_access` as a
*secondary* signal for `budget=LOW`, not a replacement for `cost_tier`
— e.g. surfacing "also has documented free access" alongside a
qualifying cheap model, never claiming a model "is free" outright
(which would misrepresent rate-limited access as if it were
unconditional).

Separately, NVIDIA NIM raised a genuinely different question that
doesn't fit this proposal at all: self-hosted / infrastructure-based
cost (GPU requirements → GPU-hour pricing → operational cost), which is
a different shape of data than token pricing entirely. Logged as its
own future direction in `FEATURES.md` ("Planned Capabilities") instead
of folded into this one, since mixing the two would force an API-shaped
cost model onto something that isn't priced per token at all.

**Status**
Proposal documented, not decided. Needs the project owner's explicit
go-ahead before touching `SCHEMA.md`, any YAML, or `decision/` — this
file's job is to keep the reasoning from being lost until that
decision happens, not to make it.

---

## Iteration #9

**Observation**
Meta Llama was researched as a dataset candidate (2026-08-10). Meta's
official developer docs (`llama.developer.meta.com/docs/llama-api-deprecation`
— confirmed via search-engine indexing, quoting the page directly:
*"Meta is winding down Llama API on July 6, 2026, which has remained in
public preview since launch. On that date the service shuts down and
API requests will return a sunset response with redirect guidance."*)
state the first-party Llama API was retired on **2026-07-06**.

Direct confirmation of the current state: Meta's docs domain was
restructured into "Meta Model API" (`ai.developer.meta.com`), the
successor product. Its live Models page
(`ai.developer.meta.com/docs/models`, fetched directly 2026-08-10)
lists exactly three models — `muse-spark-1.1`, `muse-spark-1.2`,
`muse-spark-1.2-contributor` — all from Meta's proprietary "Muse Spark"
family. The page shows only Muse models and does not list any Llama
model. Llama weights remain downloadable, and are servable only
through third-party hosts (AWS Bedrock, Google Cloud Vertex AI, Azure
AI, Groq, Together AI, Fireworks AI) — which fall under the same "no
aggregators/third-party rehosts" rule that already blocks other
candidates (Iteration #2).

**Current decision**
No schema change. This isn't the usual "no official source found yet"
gap — Meta operated a first-party API, discontinued it, and replaced
it with a product that serves a different, proprietary model family
instead. Llama doesn't enter `dataset/models/` on this basis.

**Status**
Closed unless Meta reintroduces first-party, token-priced Llama
access. If revisited, re-check `ai.developer.meta.com/docs/models`
directly — this is a fast-moving product surface (it already changed
URL structure and model lineup once during this research).

---

## Iteration #10

**Observation**
NVIDIA NIM was re-investigated (2026-08-10) against its own official
docs, fetched directly:

- **Day 0** (`docs.nvidia.com/nim/large-language-models/2.0.3/about-nim-llm/nim-offerings.html`):
  *"NIMs that are validated to be functional on a small set of NVIDIA
  GPUs and published within about 72 hours"* of a model's release.
  Free, aimed at experimenting with newly released models.
- **Certified** (same page): *"supports broad compatibility across the
  NVIDIA hardware installed base, documented refresh cadence, CVE
  handling"* — requires an NVIDIA AI Enterprise license. Aimed at
  production/regulated use.
- **Pricing**, quoted verbatim from NVIDIA's own FAQ
  (`docs.api.nvidia.com/nim/docs/faq`, fetched directly): *"NIM is
  available through a license of NVIDIA AI Enterprise for $4500 per
  GPU per year or $1 per GPU per hour in the cloud."*
- **No per-token pricing exists anywhere in NVIDIA's own docs**,
  confirmed explicitly by the same FAQ: *"Pricing is based on the
  number of GPUs, not the number of NIMs."* Checked specifically for
  the hosted `build.nvidia.com` endpoints too — NVIDIA's own docs
  describe only free access via the NVIDIA Developer Program for
  prototyping, no token-priced tier.

**Current decision**
No schema change — confirms the same verdict as Iterations #7 and #8,
now backed by direct quotes from NVIDIA's own docs rather than forum
reports. NIM is a GPU-licensed infrastructure platform, not a model
with a price per token — a fundamentally different data shape than
`cost.input_per_million`/`output_per_million`. Already logged as its
own future direction in `FEATURES.md` ("Self-Hosted / Infrastructure
Cost," Planned Capabilities).

**Status**
Closed as a dataset candidate under this name. Note for whoever reads
`FEATURES.md`: its "Self-Hosted / Infrastructure Cost" entry currently
cites this investigation as "Iteration #8" — that's the Free Access
iteration, not this one. That cross-reference is stale and should
point here instead (not corrected in this change — flagged for a
separate, explicitly-approved edit to `FEATURES.md`).

---

## Iteration #11

**Observation**
While researching DeepSeek V4 Pro as a dataset candidate (2026-08-10),
`capabilities.vision` produced conflicting signals depending on the
source. Multiple third-party sites (`chat-deep.ai`, `mydeepseekapi.com`,
`deepseek-v4pro.com`, and others — none on DeepSeek's own domain)
claimed `deepseek-v4-pro` accepts `image_url` content and processes
images. Four independent checks against DeepSeek's own official
sources said the opposite:

- The Chat Completions API reference (`api-docs.deepseek.com/api/create-chat-completion/`)
  defines message `content` as string-only — no `image_url` or any
  image content type in the schema.
- The full navigation index of `api-docs.deepseek.com` (every Quick
  Start and Guides link enumerated directly) contains no vision, image,
  or multimodal guide at all.
- The official model card (`huggingface.co/deepseek-ai/DeepSeek-V4-Pro`,
  DeepSeek's own Hugging Face org, not a third party) never mentions
  vision, image input, or multimodal capability — it describes the
  model exclusively as text-generation (reasoning, coding, math,
  long-context).
- The Responses API guide (`api-docs.deepseek.com/guides/responses_api`)
  states explicitly: *"Image and file inputs are not supported
  (`input_image` parts do not cause an error, but are replaced with a
  placeholder text)"* — the most direct evidence possible, since it
  describes the actual documented behavior of sending an image (silently
  dropped and replaced), not just silence on the topic.

**Current decision**
No schema change — this is a sourcing-discipline case, same category as
Iteration #2 (aggregators) and Iteration #6 (Antigravity labeling): when
official provider documentation and third-party sites disagree, the
official source wins, full stop, even when several third-party sites
independently repeat the same competing claim. `capabilities.vision`
for `deepseek-v4-pro` is set to `false`, backed by explicit official
confirmation (not merely an absence of a source) — this is a *resolved*
objective fact, not a pending one.

**Status**
Resolved as `false`. If DeepSeek's own documentation ever adds an
image-capable guide, an `image_url` content type to the Chat Completions
or Responses API reference, or an updated model card mentioning vision,
re-check this field then — third-party claims alone, however numerous,
are not sufficient grounds to revisit it. Kept as its own iteration
(not merged into a DeepSeek V4 Pro-specific note) because the pattern —
official docs contradicting a cluster of consistent third-party
claims — is reusable precedent for future dataset research, independent
of this specific model.

---

## Iteration #12

**Observation**
While researching the access catalog coverage patterns
(`research/access-catalog-coverage-2026-08-12`) and implementing them
(`feature/access-catalog-expansion`, merged 2026-08-13), three real
gaps surfaced in `decision/domain/access_route.py`'s closed
vocabulary, none blocking the 52+ routes actually shipped:

1. **Google AI Studio's free tier has no fitting `RequirementKind`.**
   6 of the 8 Gemini models in the dataset have
   `access.has_free_access: true` and are usable in AI Studio with
   just a Google account — no billing, no subscription, no gate at
   all. Every current `RequirementKind`
   (`api_billing_linked`/`cloud_account`/`consumer_subscription`/
   `program_membership`/`gpu_infrastructure`) implies some kind of
   gate the user has to clear; modeling ungated free access as
   `consumer_subscription` (the way the existing paid AI Studio route
   does for `gemini-2.5-pro`/`gemini-3.1-pro-preview`) would misrepresent
   it as requiring a subscription it doesn't need.
2. **Vertex AI's relationship to the plain Gemini API route is
   unconfirmed.** `docs/models/*.md`'s Access sections and Google's
   own partner-models pages bundle "Google AI Studio and Vertex AI"
   together without distinguishing billing/quota mechanics. The
   catalog currently has no Vertex-specific route for any Gemini
   model (only for the 9 Claude models, where Vertex's partner-model
   docs are unambiguous) — adding one would need a real sourcing pass
   against Vertex's own Gemini documentation, not an inference from
   the Gemini API pricing page.
3. **Claude Fable 5's consumer-subscription access is confirmed but
   still genuinely volatile.** The route now exists
   (`claude-fable-5-claude-subscription.yaml`, added same session
   after reopening an earlier exclusion — see Iteration below and
   `HANDOFF.md`), sourced to `claude.com/pricing`'s comparison table.
   But that source's own numbers (Free/Pro/Max usage-credit split)
   had already changed at least three times in the month before this
   pass, per an earlier session's research, and Team Standard/Premium
   plans were never independently confirmed to follow the same
   pattern — the route's `evidence.caveat` flags both, but this is a
   route that needs its own re-verification cadence, not a one-time
   entry that silently goes stale.

**Current decision**
No `SCHEMA.md`/`decision/domain/` change for any of the three — same
discipline as every other entry in this log: don't edit the schema
reactively, log the friction, and only propose a change once it's
recurred independently 2-3 times. #1 and #2 are each single
occurrences so far. #3 doesn't need a schema change at all, just
disciplined re-sourcing on a cadence this project doesn't currently
have a mechanism for (no scheduled dataset re-verification exists
yet, for any field).

**Status**
Open, none blocking. #1 (AI Studio free tier) is the most likely to
recur — the dataset has 6 Gemini models today that would qualify for
it, so it's the one closest to hitting the "2-3 times" bar for a real
schema proposal (e.g. a `RequirementKind.NONE`/ungated marker, or a
dedicated `Surface` distinction between gated and ungated
`playground_or_studio` access) if another provider's free-tier
playground access comes up in future research. #2 (Vertex
distinctness for Gemini) and #3 (Fable 5 re-verification cadence) stay
exactly as flagged until someone does the dedicated sourcing pass —
not improvised here.

---

## Iteration #13

**Observation**
While auditing Gemini 3.7 Flash as a dataset candidate (2026-08-13,
not yet admitted — see below), its official model card
(`deepmind.google/models/model-cards/gemini-3-7-flash/`, published
2026-08-13) disclosed, in a footnote on its benchmark pricing table,
that **Gemini 3.6 Flash's own price is introductory and expires on a
known date**: *"For 3.6 and 3.7 Flash, introductory price expires on
December 31, 2026. Starting January 1, 2027, $1.50/1M input tokens and
$7.50/1M output tokens will apply."* Current price for both: $0.75
input / $3.75 output.

`gemini-3.6-flash.yaml` (loaded 2026-08-07) had `$1.50`/`$7.50` — the
correct price *at the time*, sourced directly against Google's pricing
page before the promotional rate took effect, not a sourcing error.
The price genuinely changed under the entry. Corrected in this same
session to $0.75/$3.75 (the current live price), with the 2027-01-01
reversion documented in prose in
[`docs/models/gemini-3.6-flash.md`](models/gemini-3.6-flash.md#cost-objective).

This is a different shape of friction than Iteration #5 (which is
about multiple simultaneous prices for different request types on the
*same* date). Here there's one price, but it has a **known future
expiration and a known future replacement value** — a time axis, not a
request-type axis. `SCHEMA.md`'s `cost.*` fields have no way to
represent "current value" vs. "future value + effective date"; a
single dataset entry can only ever state one number, which is
correct today and will silently become wrong on 2027-01-01 unless
someone remembers to revisit it.

**Current decision**
No schema change — first occurrence of this specific pattern, same
2-3-occurrences discipline as every other entry here. `cost.*` keeps
storing the current live price; the expiration date and future value
live in that model's `docs/models/*.md` Cost section, in prose, the
same convention Iteration #5 already established for pricing nuance
that doesn't fit a single number.

**Status**
Observation, one occurrence at the time this was first written.

**Update (2026-08-17) — schema change implemented**
User asked for this to be surfaced honestly in the web UI (the
Pricing card on a result page), not just documented in prose — a
concrete product need that closes the "if this recurs" condition
above, since both `gemini-3.6-flash` and `gemini-3.7-flash` already
carry this exact pattern (same expiration date, same reverted price).
Added `cost.effective_until` (ISO date string) and
`cost.reverts_to.{input,output}_per_million` to `SCHEMA.md`/
`decision/domain/ai_model.py` (`CostReversion`, new), both optional
and both required together — enforced in `decision/loader/loader.py`
(`cost.effective_until and cost.reverts_to must both be present or
both absent`). Display-only by design: `Cost.blended` and every
ranking/tiering path keep reading the current `input_per_million`/
`output_per_million` exactly as before; `decision/evaluator/` never
sees `reverts_to`. `interfaces/web/templates/result.html`'s Pricing
card now shows "Introductory price, in effect until 2026-12-31 —
reverts to $1.50 input / $7.50 output per 1M tokens afterward" for
both models, absent for every other model in the dataset. The
`docs/models/*.md` prose note stays as-is (human-readable context),
now backed by structured data instead of being the only place this
lived.

167/167 tests green (added `test_gemini_3_6_flash_has_introductory_price_reversion`,
`test_claude_sonnet_5_has_no_price_reversion`, three loader validation-error
tests, and two `test_web.py` tests covering the note's presence/absence).

**Still unresolved, unchanged by this update:** nothing re-checks
`effective_until` automatically. When 2027-01-01 passes,
`gemini-3.6-flash.yaml`/`gemini-3.7-flash.yaml` still need a manual
edit to move `reverts_to.*` into `input_per_million`/
`output_per_million` and clear both `effective_until` and
`reverts_to` — this schema change makes the fact visible to users, it
doesn't automate the eventual correction.

---

## Iteration #14

**Observation**
Two related pieces of friction surfaced while admitting Gemini 3.7
Flash (2026-08-13):

1. **Editorial provenance metadata was proposed for `quality.*`/
   `ecosystem.*`** — instead of a plain enum (`reasoning: very_high`),
   a structured object per field (`value`/`basis`/`confidence`), so the
   dataset itself answers "why does this model have this rating"
   without reading `docs/models/`. Rejected for this pass, not because
   the goal is wrong, but because it's a `SCHEMA.md` shape change
   affecting all 26 already-loaded models plus unknown blast radius in
   `decision/evaluator/` (does it read `quality.reasoning` as a plain
   enum today? not checked), raised from a single case. Same discipline
   as every other entry here: the existing convention — plain enum in
   the YAML, a "Why" column in that model's `docs/models/{id}.md`
   Quality/Ecosystem tables — already gives the same traceability
   without a schema change, and was used for this entry instead (see
   `docs/models/gemini-3.7-flash.md`).
2. **Third-party AI-generated "audits" of official model cards are not
   a valid source, confirmed with a concrete counter-example, not just
   in principle.** One such audit's content — labeled by the auditing
   tool used (Gemini 3.1 Pro, via its web interface), not by which
   model the claim was about — stated that Gemini 3.1 Pro (the
   product, same name as the auditing tool, coincidentally) has a
   `~2M`-token context window. This project's own
   `dataset/models/gemini-3.1-pro-preview.yaml` already had
   `context_window: 1048576` (1M), sourced independently in an earlier
   session. To settle it with current, not just previously-recorded,
   evidence, Gemini 3.1 Pro's own official model card
   (`deepmind.google/models/model-cards/gemini-3-1-pro/`) was re-fetched
   directly in this same session (2026-08-13): *"a token context window
   of up to 1M."* Explicit, current, primary-source confirmation — the
   `~2M` figure is wrong, not merely uncorroborated, and the error is
   scoped to that one specific claim, not a judgment that the audit
   tool or its other findings are broadly unreliable.
   Cross-checking multiple independent AI-generated audits against
   each other ("4 audits agree") was proposed as a way to build
   confidence before loading data. Rejected: multiple LLMs summarizing
   the same underlying official page are not independent evidence of
   anything — they share the same failure mode (hallucinating specific
   numbers) and can agree with each other while being wrong, the way
   this context-window figure would have if it had gone unchecked. Same
   category as Iteration #11 (official source wins over any number of
   agreeing third parties, no matter how many).

**Current decision**
No `SCHEMA.md` change for #1 — logged as a real proposal, not
implemented, pending either a second independent occurrence or a
deliberate look at `decision/evaluator/`'s actual handling of
`quality.*` before committing to a shape change. For #2, no process
change needed — this project's existing sourcing rule (official docs
only) already covers AI-generated summaries; this is a confirmation of
why that rule holds, same as Iteration #2's aggregator finding.

**Status**
#1 open, revisit if a second, independently-motivated case for
provenance metadata comes up (or before scoring `decision/evaluator/`
impact deliberately). #2 closed as a confirmation, not a new
finding, kept as its own iteration for the concrete counter-example
(reusable precedent, same reasoning as Iteration #11).

---

## Iteration #15

**Observation**
`Context.use_case` (free text) has never influenced the recommendation
— `decision/explainer/explainer.py` only interpolates it verbatim into
the opening reason sentence. `FEATURES.md`'s "Use Case Analysis" Core
Capability ("interprets the type of application the developer is
building... as a core input to the recommendation") has never actually
been implemented; this gap was flagged but not addressed at the close
of Fase 9 (`HANDOFF.md`).

An architecture discussion (2026-08-17) considered how to close this
gap. Two options were rejected outright, both for the same reason —
they'd make the recommendation non-deterministic or fabricate
precision the input doesn't support:
- **LLM-in-the-loop classification** of the free text at request time.
  Breaks `Deterministic Results` (same input, same output, always) and
  the standing rule that `decision/` never reasons with AI. Also a
  direct operating-cost concern raised by the user (unbounded per-
  request inference spend, no budget to absorb it at scale).
- **Silent keyword classification that directly influences the
  ranking.** Matching a handful of keywords in free text and treating
  the result as ground truth for scoring would be exactly the
  fabricated-confidence problem this project has declined everywhere
  else (Iteration #14's AI-audit rejection, the "92% confidence" badge
  rejected in `FEATURES.md`'s Recommendation Confidence section) — a
  guess about intent presented as understood intent.

**Current decision**
Built a deterministic keyword matcher
([`interfaces/web/use_case_matcher.py`](../interfaces/web/use_case_matcher.py))
that never touches `decision/`, at the same architectural tier as the
pre-existing `interfaces/web/use_cases.py` preset shortcuts (whose 8
categories it reuses and extends to 14 — see the table in
`use_case_matcher.py`). Rules, not inference:

- Each of the 14 categories has a curated list of specific keyword
  phrases (multi-word wherever possible; bare single words kept only
  when unambiguous in this domain, e.g. `telegram`, `sql`, `rag`,
  `django`). No phrase is repeated across categories — enforced by
  `test_no_keyword_phrase_is_shared_across_categories`, not just
  discipline at edit time, since a shared phrase would force a
  permanent tie wherever it appears.
- Score = count of distinct matching phrases per category (word/phrase-
  boundary regex, never substring). A category is only suggested if it
  has a **unique** maximum score; a real tie between two or more
  categories returns no winner and the tied category names instead, so
  the UI can say *why* nothing was suggested rather than going quiet.
- Served via a new read-only endpoint (`GET /use-case-suggestion`,
  `interfaces/web/app.py`) that the free-text field calls (debounced,
  `interfaces/web/static/form.js`), rendering a dismissible suggestion
  the developer must explicitly accept (`Use these priorities` button)
  before any `priority_N` `<select>` changes — same "always editable,
  never silently applied" pattern the existing preset pills/dropdown
  already use. `Context.use_case` itself is untouched; the suggestion
  only ever pre-fills `priority_N` selects, exactly like a preset pill.

This is the first of two ambition levels discussed and explicitly
deferred: promoting the matched category to a real `Context` field that
`decision/evaluator/` can weigh (not just a UI pre-fill suggestion)
would close `FEATURES.md`'s promise more completely, but needs its own
scoping pass — schema shape, evaluator impact, and how a wrong
match then differs from a wrong priority `decision/` can't itself
audit. Not started.

**Status**
Level 1 shipped: 157/157 tests green, 14 categories, verified live via
the dev server (`/use-case-suggestion` returns the correct JSON for a
unique match, a real tie, and no match; the accept button correctly
pre-fills the priority selects; no console errors). Level 2
(structured `Context` input) logged as the next real candidate if this
proves valuable in practice, same "second occurrence" gate as
Iteration #14's provenance-metadata proposal — not decided, not
scoped.

**Follow-up (same day, live user testing)**
Manually testing the shipped feature against a real phrase ("i have a
trading community with a bot") correctly produced no suggestion —
by design, since none of the 14 categories had crypto/trading
vocabulary and the bare word "bot" was deliberately excluded as too
generic. Not a bug, but a real dataset gap: added a 15th category,
**Crypto / trading bot** (`Priority.COST`, `Priority.REASONING` —
chosen over Instruction Following on the reasoning that following
market logic/signals matters more here than a generic support bot's
instruction-following need), with keywords `crypto`, `trading bot`,
`crypto community`, `crypto trading`, `defi`. Deliberately not folded
into the existing "Telegram / WhatsApp bot" category (same surface,
different priorities) to avoid fabricating a priority match without
evidence either way had it been forced under Cost + Instruction
Following. A genuinely ambiguous phrase like "telegram trading bot"
now correctly reports a real tie between the two categories rather
than guessing which one the developer meant. 159/159 tests green
(added `test_crypto_trading_bot_match` and
`test_telegram_crypto_bot_is_a_real_tie`).

**Second follow-up (same day, requested evolution of the matcher)**
User asked whether `use_case` detection could get "smarter." Scoped
down explicitly before touching code, same discipline as the original
design conversation: no LLM (cost, determinism — same reasons as
before), and specifically **no automatic stemming/fuzzy matching** —
user's own call, preferring hand-curated phrases per variant
("chatbot" *and* "chatbots" as two separate dictionary entries) over a
generic pluralization rule, on the reasoning that an explicit phrase
list stays auditable at a glance while a stemming rule's behavior
doesn't. Also confirmed staying English-only for now, same as the
original scoping decision — not revisited.

Added ~50 phrases across all 15 categories: plurals (`chatbot(s)`,
`sql quer(y/ies)`, `readme(s)`, `docstring(s)`, etc.), verb-form
variants (`refactor`/`refactoring`, `translate`/`translating`), and a
few missing synonyms per category (`help desk` alongside `helpdesk`,
`copywriter` alongside `copywriting`, `vector database` alongside
`vector search`). The no-shared-phrase invariant
(`test_no_keyword_phrase_is_shared_across_categories`) caught zero
collisions on this pass — ran clean on the first attempt. Added
`test_plural_variant_matches_same_as_singular` covering four of the
new entries as a representative sample, not each individually (each
phrase update doesn't need to double as a golden test in
`test_web.py`; unit-level coverage in `test_use_case_matcher.py` is
where phrase-level correctness belongs, per the existing test split in
that file).

**Status**
Both follow-ups shipped same day as the original feature. 160/160
tests green, verified live against the restarted dev server for two
of the new plural entries (`chatbots`, `readmes`). "Level 2" (making
the matched category a real `decision/evaluator/` input, discussed
again when this evolution was proposed) stays explicitly deferred —
the user chose to scope this round to dictionary breadth only.

---

## Iteration #16

**Observation**
Admitting Claude Fable 5.1 (2026-09-01, GA the same day) from a Grok
tip surfaced two things worth recording, distinct from Iteration #14's
"Grok is not a source" finding (which still held — the tip was used
only as a pointer to go verify, same as every prior Grok tip this
project has received):

1. **A specific factual claim in the tip didn't survive direct
   verification.** The tip described `claude-fable-5` as moving to a
   `"legacy_still_available"` status once 5.1 shipped. Anthropic's own
   model-deprecations lifecycle page, read directly the same day, lists
   `claude-fable-5` as `Active` — not `Legacy` — with an unchanged
   retirement date. Not adopted; `docs/models/claude-fable-5.md` notes
   the correction rather than the original claim. Second concrete
   instance of a Grok tip containing a real (if narrow) factual error,
   after Iteration #14's context-window case — same pattern, different
   field.
2. **New model access surfaces don't all confirm on the same day.**
   Direct API, consumer subscription, AWS Bedrock, and Microsoft
   Foundry all explicitly listed Claude Fable 5.1 by name when checked
   2026-09-01 (the GA day itself). Google Cloud's Claude-on-Vertex
   partner-models page did not — it still only described Claude Fable
   5, no mention of 5.1 anywhere on the page. Same category of
   documentation lag as Gemini 3.7 Flash's `maturity: experimental`
   finding (Fase 9), but applied here to one access route instead of
   the whole model: `claude-fable-5-1-gcp-vertex.yaml` was not created
   this pass, rather than fabricating a route on the assumption that
   "it'll surely work the same as Fable 5."

**Current decision**
No process change — both findings confirm existing rules (reject
Grok-as-source; don't infer an access route without seeing it
documented) rather than requiring a new one. Recorded so a future
session doesn't need to re-discover that Grok tips can be
narrowly wrong even when mostly right, and that a model's access
surfaces can go GA on different, provider-independent schedules.

**Status**
Closed. Revisit `claude-fable-5-1`'s Vertex access if/when Google's
partner-models page is updated to mention it.

---

## Iteration #17

**Observation**
Admitting Gemini 3.8 Flash (2026-09-02, GA the same day, again from a
Grok tip used only as a pointer) reinforced two already-established
patterns with fresh evidence, rather than raising anything new:

1. **Which official page actually has the pricing is model-specific,
   not consistent even within one provider's own Flash line.**
   `gemini-3.7-flash`'s price came from its model card (Iteration #13);
   `gemini-3.8-flash`'s model card has no pricing table at all — the
   number and its expiration footnote live only in Google's
   announcement blog post. The generic Gemini Developer API pricing
   page (`ai.google.dev/gemini-api/docs/pricing`) doesn't list this
   model either, confirmed by checking the raw HTML, not just the
   rendered text (which has its own extraction quirks on that page's
   table markup, unrelated to this finding). Same lesson as every
   prior iteration here: check the specific page for the specific
   field, don't assume yesterday's source still applies today.
2. **`gemini-3.7-flash` still isn't in the Gemini API models catalog**
   (`ai.google.dev/gemini-api/docs/models`), three weeks after its own
   `maturity: experimental` call (Fase 9) was made on exactly that
   absence. `gemini-3.8-flash` isn't there either, so it got the same
   `experimental` rating for the same reason. Confirms the maturity
   principle wasn't a one-off judgment call for a single new-that-day
   model — it's holding as a real, checkable, recurring signal.

Also declined to admit **Gemini 3.8 Flash Cyber**, the cybersecurity-
specialized sibling announced the same day: invite-only (Google's
"Fairwind Program"), no public price on either the announcement blog
or the pricing page. Same bar every other invite-only/unpriced model
in this catalog has failed to clear (Claude Mythos 5/5.1, Gemini 3.5
Flash Cyber) — not a new decision, a repeated application of one.

**Current decision**
No process change. Both findings confirm existing rules rather than
requiring new ones — recorded so a future session sees the maturity
principle has now held up on a second independent case, not just the
one it was invented for.

**Status**
Closed. Revisit `gemini-3.8-flash`'s `maturity` and
`access.has_free_access` once it appears in the Gemini API models
catalog and/or pricing/rate-limits pages.

---

## Iteration #18

**Observation**
GPT-6 Astra (OpenAI, admitted 2026-09-04 from a Grok tip) didn't fit
either of this catalog's two existing access patterns. It isn't a
permanently invite-only research program like Claude Mythos 5/5.1 or
Gemini 3.8 Flash Cyber (all three never admitted to the dataset at
all) — its price is public, on the standard Flagship pricing table.
But it also isn't ordinary self-serve access like every other model
currently in this catalog: OpenAI's own model page states it's
"rolling out today for enterprises in our Trusted Access Program, with
access through API and our Plus, Pro, Business and Enterprise plans
coming in the coming days" — a real gate, with broader access
announced but not yet documented as live.

`RequirementKind.PROGRAM_MEMBERSHIP` has existed in the closed
vocabulary (`decision/domain/access_route.py`) since Fase 7, with
working eligibility logic in `decision/access/advisor.py` and even a
form checkbox in `interfaces/web/templates/index.html` (for the NVIDIA
Developer Program) — but no access route in this catalog had ever
actually used it. NVIDIA NIM itself was researched and logged as a
non-candidate (Iteration #8), so the checkbox has sat unused since
Fase 7.

**Current decision**
Asked the project owner directly rather than assuming either "exclude
it, same as Mythos/Cyber" or "admit it as ordinary self-serve access."
Decided: **admit the model, model the real gate honestly** using
`program_membership` — the first real exercise of that requirement
kind. A route with an unmet `program_membership` requirement resolves
to `REQUIRES_ONBOARDING`, never `CURRENTLY_ELIGIBLE` or excluded
outright, which is the accurate state for a developer without Trusted
Access Program membership today. Added a second form checkbox
("OpenAI Trusted Access Program") alongside the existing NVIDIA one so
the route is actually reachable through the web form, not just
theoretically expressible in YAML. No separate route added for the
announced-but-not-yet-live Plus/Pro/Business/Enterprise access — an
announcement isn't documentation of something that exists yet, same
discipline as every other "coming soon" claim this catalog has
declined to get ahead of.

**Status**
Closed. `program_membership` now has a real, working example beyond
its original design intent. Revisit `gpt-6-astra`'s route if/when
OpenAI's own documentation confirms broader plan-based access has
actually shipped — add a second route then, don't upgrade this one in
place (the Trusted Access Program path and a future Plus/Pro path
would have different eligibility requirements, not the same route with
a relaxed gate).

## Iteration #19

**Observation**
Three days after Iteration #18 closed, a Grok tip (2026-09-07)
reported that OpenAI removed the Trusted Access Program rollout
paragraph from `developers.openai.com/api/docs/pricing`. Verified
directly, same discipline as every prior tip: the paragraph is gone
from the pricing page, this model's own page, and the models index —
all three, live. GPT-6 Astra is now presented as the default
recommended flagship model with no access caveat anywhere, and its
rate-limits table lists standard usage tiers (Tier 1-5) identical in
shape to every other self-serve OpenAI model in this catalog. Prices
unchanged ($10/$50 short, $20/$75 long).

This isn't the scenario Iteration #18's closing note anticipated
("OpenAI's own documentation confirms broader plan-based access has
actually shipped" via Plus/Pro/Business/Enterprise) — there's no
mention of ChatGPT-plan-based access anywhere in what changed. What
actually happened: the *direct API route's own gate* was lifted.
OpenAI never published a reason; the tip and this project's own
re-verification only confirm the "before" and "after" states, not
why.

**Current decision**
Edited `dataset/access_routes/openai/gpt-6-astra-direct-api.yaml` in
place — `eligibility.requirements` changed from `program_membership`
(`openai_trusted_access_program`) to `api_billing_linked`, matching
`gpt-5-6-sol`'s own direct-api route exactly. This does *not*
contradict Iteration #18's "add a second route, don't upgrade this
one in place" guidance: that guidance was specifically about a
*different, future* consumer-subscription surface (Plus/Pro/Business/
Enterprise via ChatGPT plans) potentially appearing *alongside* the
still-gated API route. What happened instead is the API route's own
condition changed — same `surface: direct_api`, same access method,
one different requirement. Editing in place is the accurate
representation; adding a second `direct_api` route for the exact same
surface would have been the actual duplication.

Verified directly with `recommend_access()`, both directions:
`has_api_billing=True` with no `program_memberships` now resolves to
`CURRENTLY_ELIGIBLE`; holding `openai_trusted_access_program` in
`program_memberships` with no billing info still resolves to
`REQUIRES_ONBOARDING` — the membership genuinely has zero effect on
this route anymore.

This reopens the same question Iteration #18 raised about the NVIDIA
Developer Program checkbox, now for both: the "OpenAI Trusted Access
Program" checkbox (`interfaces/web/templates/index.html`) has no
access route backing it again. `RequirementKind.PROGRAM_MEMBERSHIP`
is back to zero real usages in the catalog, same as before Iteration
#18 — it had exactly one working example for three days.

**Status**
Closed. The route fix is applied and verified. Asked the project
owner directly about the checkbox rather than assuming: keep it,
same reasoning as the NVIDIA Developer Program checkbox — OpenAI
could gate another future model with Trusted Access Program again,
and the mechanism (`RequirementKind.PROGRAM_MEMBERSHIP`) is proven to
work end-to-end now, not just theoretical. Unlike NVIDIA (which never
had a real admitted candidate), this program did have one real,
working route for three days (2026-09-04 to 2026-09-07) — that's
signal the pattern is worth keeping reachable, not evidence it's
dead weight.

## Iteration #20

**Observation**
A Grok tip (2026-09-08) mentioned Qwen3.8-Max and Meta Muse Spark 1.3
listings on OpenRouter — an aggregator, never a source per this
project's dataset discipline, and the tip explicitly said so itself
("OpenRouter not in Compass providers — optional note only"). The
project owner asked to add whichever of these could genuinely be
added on its own merits, evaluated independently against each
provider's own official documentation, not the OpenRouter listing.

Researching Qwen3.8-Max surfaced a real complication: Alibaba ships
*two different things* under overlapping "Qwen3.8-Max" naming --
the hosted API product (`qwen3.8-max`, Alibaba Cloud Model Studio:
vision input, 1,000,000-token context) and a separately-released
open-weights checkpoint (`Qwen/Qwen3.8-2.4T-A95B` on Hugging Face,
under a custom `qwen3.8-max` license, text-only, no vision, a
smaller context window). Per `SCHEMA.md`'s own rule ("does the
provider's own API documentation assign it a distinct model ID?"),
these are two different model IDs with two different capability
sets, not one model reachable two ways.

**Current decision**
Admitted only the hosted API product as `dataset/models/qwen3.8-max.yaml`
(first Alibaba Cloud entry in this catalog), with one direct-API
access route (`api_billing_linked`, ordinary self-serve — no program
gate found, unlike `gpt-6-astra`'s history). Pricing: International
(Singapore) scope ($2.00/$6.00), since Alibaba Cloud prices per
region and the cheaper China (Beijing) scope requires a Mainland
China account. Did **not** add a second entry or a self-hosted route
for the open-weights checkpoint this pass — its different, lower
capability set would misrepresent either this entry (if folded in)
or a self-hosted route built against it (if added under this
model_id). Left as an explicit open question for the project owner
(`docs/models/qwen3.8-max.md`) rather than resolved by assumption
either way.

Full docs at `docs/models/qwen3.8-max.md`; new access guide at
`Docs/access-guides/alibaba.md`.

**Status**
Open on one point: whether the open-weights checkpoint
(`Qwen/Qwen3.8-2.4T-A95B`) is worth a second dataset entry later, with
its own accurate (lower) capability set and a self-hosted access
route. Not blocking — the API entry stands on its own regardless of
that decision. Muse Spark 1.3 evaluation is covered separately (see
Iteration #21) — it hit a different, harder blocker and was not
admitted this pass.

## Iteration #21

**Observation**
Evaluating Meta Muse Spark 1.3 (see Iteration #20 for how this came
up) confirmed it's a real, well-documented product — Meta Model API
(`ai.developer.meta.com`), first-party, OpenAI-SDK- and
Anthropic-Messages-compatible, standard tier priced at $1.25/$4.25
per 1M tokens (confirmed on the official pricing page, matching the
tip exactly), 1,048,576-token context window (confirmed on multiple
official pages).

`SCHEMA.md` requires `operational.context_window` and
`operational.max_output` as two separate positive integers. Every
official Meta Model API page checked (the models overview, the
individual model page, the getting-started guide, the chat
completions feature/API-reference pages) publishes exactly one
combined figure -- "a 1,048,576-token context window" -- and never a
distinct output-token ceiling. One page states plainly that all three
Muse Spark IDs "share... a 1,048,576-token context window," reinforcing
that this is the only number Meta documents, not an oversight on one
page. A third-party aggregator claims a specific max-output figure
(943,718 tokens), but that number appears nowhere in Meta's own
documentation and this project's sourcing discipline treats aggregator
figures as unusable for `[Objective]` fields, full stop -- doubly so
here, since Meta's own docs suggest there may not even be a distinct
output cap to source (a shared input+output budget, not a split one).

**Current decision**
Did not admit `muse-spark-1.3` this pass. Writing a fabricated or
aggregator-sourced `max_output` value would violate this project's
core rule against fabricating precision the engine doesn't actually
have -- worse here than a normal missing-field gap, because the
underlying reality (a combined token budget) may not map onto
`SCHEMA.md`'s two-separate-integers shape at all, not just be
undocumented. Flagged to the project owner rather than guessed.

**Status**
Update 2026-10-15: `muse-spark-1.3` admitted (Iteration #33). Meta's
setup guides now give an output figure, 131,072, which is what the entry
stores.

Update 2026-10-14: the underlying friction is resolved by Iteration #26
(`max_output` may be `null`), so `muse-spark-1.3` is no longer blocked
on this field. Original status follows, unchanged.

Closed. Asked the project owner directly: hold `muse-spark-1.3` out of
the dataset entirely rather than treat `max_output` as equal to
`context_window` with a caveat. Revisit if Meta publishes a distinct
output-token figure on its own documentation (not an aggregator), or
if some other first-party source confirms one (e.g. an API error
message that states a real ceiling). Not a `SCHEMA.md` migration on
its own (see `AGENTS.md`'s "wait for the same friction to recur 2-3
times" rule) -- this is the first time a provider's documented limits
genuinely don't split into `context_window`/`max_output`, so it's
logged here, not proposed as a schema change yet.

## Iteration #22

**Observation**
On 2026-10-04 the project owner reported new models (Claude Sonnet 5.5,
Claude Opus 5.5, "Gemini 4"); four research agents were sent out
(read-only), and every field going into the dataset was then re-read
by hand on the provider's own pages, since the agents read through a
page summarizer. Findings:

- Claude Sonnet 5.5 and Claude Opus 5.5 are real, Active, and priced
  at standard rates ($2/$10 and $4/$20, no introductory pricing).
  Admitted, with four routes each (direct API, Bedrock, Vertex,
  Foundry), each confirmed on the cloud's own documentation, not just
  Anthropic's model page (the rule applied to Claude Fable 5.1's
  Vertex route in Iteration #16). No Claude-subscription route:
  Anthropic's pages mention the Claude apps but name no plan tier.
- "Gemini 4" is a single model, Gemini 4 Argon, announced 2026-09-30
  and rolling out only to trusted cyber defenders (Fairwind Program).
  It is absent from Google's model catalog, pricing page and
  deprecations page; no model id exists, and the blog's "1 million
  token limit" is ambiguous between context window and output cap. No
  Gemini 4 Pro/Flash/Flash-Lite exists in any Google source.

**Current decision**
Admitted the two Claude models. Did **not** admit Gemini 4 Argon: it
has neither a public catalog entry nor the objective fields the schema
requires, and the same rule that excluded the invite-only cyber models
applies. Quality ratings for both Claude models mirror their
predecessors (`claude-sonnet-5`, `claude-opus-5`) — the evidence
supports the existing ceiling, not a rating above it.

**Status**
Partially closed by the 2026-10-05 and 2026-10-07 catalog passes:

- Gemini 4 Argon — still open; revisit when it appears in
  `ai.google.dev/gemini-api/docs/models` with a model id and limits.
- `claude-sonnet-4-5` — **Docs lifecycle noted 2026-10-05** (deprecated
  2026-09-30, retires 2026-11-30, replacement `claude-sonnet-5-5`).
  Entry remains in `dataset/models/`; **remove-vs-flag policy still open**.
- `claude-haiku-4-5` — **Docs lifecycle refreshed 2026-10-07:** still
  Active; floor "not sooner than 2026-10-15" is not a formal deprecation.
- `gpt-5` / mini / nano snapshots + `gpt-4o-2024-05-13` — **Docs
  lifecycle noted 2026-10-07** (shutdowns 2026-12-11 and 2026-10-23).
- `gemini-3.1-flash-lite` — **Docs lifecycle noted 2026-10-07**
  (shutdown 2027-05-07, replacement `gemini-3.5-flash-lite`).
- DeepSeek V4.1-Flash — **acted on 2026-10-05.**
- GPT-6.1 Sol, GPT-6 Luna, GPT-5.6 Terra/Luna — **admitted 2026-10-07**
  (see Iteration #23). Still open as candidates: Qwen3.8-Flash,
  Qwen3.7-Plus/Flash.

**Update 2026-10-14:** Gemini 4 Argon was admitted in Phase 16. The
remove-vs-flag policy is decided (Iteration #28): `lifecycle` block,
deprecated models excluded from recommendations, YAML removed on the
shutdown date. `claude-haiku-4-5` re-checked the same day: still Active,
same floor.

## Iteration #23

**Observation**
2026-10-06/07 daily audits flagged `gemini-3.8-flash` free-tier drift
and four missing OpenAI models (GPT-6.1 Sol, GPT-6 Luna, GPT-5.6 Terra,
GPT-5.6 Luna). Re-read every objective field on the providers' own
pages (pricing + per-model docs + deprecations), not via aggregators.

**Current decision**
- Flipped `gemini-3.8-flash` `access.has_free_access` to `true` once
  `ai.google.dev/gemini-api/docs/pricing` listed Free Tier "Free of
  charge" for that model id (was correctly `false` at 2026-09-02
  admission when the pricing page omitted it).
- Admitted the four OpenAI models with one `api_billing_linked`
  direct-API route each. Dataset ids: `gpt-6-1-sol` (API `gpt-6.1-sol`),
  `gpt-6-luna`, `gpt-5-6-terra`, `gpt-5-6-luna`. Did **not** admit the
  older `gpt-6-sol` alias this pass — its model page defers to 6.1 Sol
  and the Flagship pricing table lists `gpt-6.1-sol`.
- Lifecycle prose only for Gemini 3.1 Flash-Lite, GPT-5 family
  snapshots, gpt-4o-2024-05-13, and Haiku 4.5 refresh — YAML not
  removed (Iteration #22 remove-vs-flag still open).

**Status**
Closed for the scoped audit items. Catalog policy (remove vs flag
deprecated/scheduled-shutdown entries) remains open under #22.

**Update 2026-10-14:** the remove-vs-flag policy is decided; see
Iteration #28.

## Iteration #24

**Observation**
Admitting Claude Haiku 5.5 (2026-10-08) hit Iteration #5's friction
again: Anthropic prices it by prompt length ($0.10/$0.50 per million
tokens up to 100k-token prompts, $0.50/$2.50 above), the first Claude
model with a long-context tier. Fourth independent instance of
"one `cost.*` rate can't hold the real price" (after Gemini 2.5 Flash
audio input, Claude Sonnet 5 cache tiers, Gemini 2.5 Pro's >200k tier).
This one matters more for ranking: the ≤100k tier puts the model in the
`low` cost band ($0.60 blended), while a >100k workload pays $3.00
blended (`medium` band).

**Current decision**
Same convention as before: `cost.*` holds the tier a typical first
request hits (≤100k), the other tier lives in
`Docs/models/claude-haiku-5-5.md`. No schema change proposed here; per
Iteration #5 that's a decision for the project owner.

**Status**
Open, folded into Iteration #5's pending decision (now four occurrences).

## Iteration #25

**Observation**
2026-10-14 daily audit, official pages only:

- **Gemini 4 Argon is now public.** Google's Gemini API changelog
  (2026-10-13) lists `gemini-4-argon` as generally available, and it
  now appears on the models, pricing and rate-limits pages, which is
  the revisit condition Iteration #22 set. Objective facts from
  https://ai.google.dev/gemini-api/docs/models/gemini-4-argon and
  https://ai.google.dev/gemini-api/docs/pricing: input text, image,
  video, audio and PDF; output text; 1,048,576-token context; max output
  65,536 (default synchronous), up to 1,048,576 with long decode;
  function calling, structured outputs, search grounding, code
  execution supported; implicit caching only. Paid tier
  only (no Free tier, not on the Google AI Pro plan). Standard price
  $2.00 / $10.00 per 1M tokens **through 2026-11-30**, then
  $4.00 / $20.00 from 2026-12-01 (this maps onto
  `cost.effective_until` / `cost.reverts_to`, like Gemini 3.8 Flash).
- **GPT-4o fully deprecated.** OpenAI's 2026-10-14 notice deprecates
  `gpt-4o-2024-08-06` and `gpt-4o-2024-11-20` (shutdown 2027-01-14,
  replacement `gpt-6-luna`), on top of `gpt-4o-2024-05-13` (2026-10-23).
  The GPT-4o model page now labels the model "Deprecated".
- Google's 2026-10-12 wording for `gemini-3.7-flash` /
  `gemini-3.5-flash` (shutdown N/A, endpoint not shutting down) is now
  reflected in `Docs/models/` (it landed after PR #4 was written).

**Current decision**
- Docs-only lifecycle updates for `gpt-4o`, `gemini-3.7-flash`,
  `gemini-3.5-flash`. No YAML touched.
- `gpt-4o` `ecosystem.maturity` stays `stable` (editorial). Its doc
  rationale ("OpenAI's docs describe it as not deprecated") is now
  marked as superseded instead of being rewritten.
- Gemini 4 Argon **not admitted** by the bot. Admitting it adds a
  model plus a route, which changes hardcoded counts in `tests/`
  (the bot contract forbids touching them). It also needs editorial
  ratings and a language set that Google doesn't publish, the same
  gap that closed PR #5.

**Status**
Open, waiting on the owner:
1. Admit Gemini 4 Argon (needs a scoped tests exception like
   2026-10-08's Haiku 5.5, plus sign-off on editorial fields).
2. Whether `gpt-4o` `maturity` should move off `stable` now that
   OpenAI labels it deprecated. This folds into Iteration #22's
   remove-vs-flag policy.

**Update 2026-10-14:** item 1 was done in Phase 16 (Argon admitted).
Item 2 is resolved by Iteration #28: deprecation lives in the new
objective `lifecycle` block, so `gpt-4o`'s editorial `maturity` stays
`stable` and no longer has to carry that meaning.

## Iteration #26

**Observation**
`operational.max_output` hit the same friction three independent times:
Muse Spark 1.3 (Iteration #21: Meta publishes one combined 1,048,576
figure and no separate output ceiling), Muse Wonder (2026-10-13: the
bot's PR #5 stored a made-up `8192` just to satisfy the loader, and was
closed for it), and Gemini 4 Argon (2026-10-13: Google documents a
65,536 default and a higher maximum of 1,048,576 with long decode, so a
single integer is ambiguous). The engine never reads `max_output`
(`decision/evaluator/` and `decision/explainer/` do not touch it); it
was only ever a required display field, so forcing a number onto it
could only add fabricated precision.

**Current decision**
Owner-approved (2026-10-14, "Option A"): `operational.max_output` is
`integer | null`. `null` means the provider publishes no output ceiling.
The key must still be present (omission stays a validation error, so a
forgotten field is distinguishable from an explicit "not published").
Where a provider documents a default and a higher maximum, store the
default and record the maximum in `Docs/models/<id>.md` (same convention
as the two Haiku 5.5 price tiers, Iteration #24). Changed:
`decision/domain/ai_model.py`, `decision/loader/loader.py`,
`Docs/SCHEMA.md`, `tests/test_loader_max_output.py`. No evaluator,
explainer or web code changed.

**Status**
Closed. Unblocks Muse Spark 1.x, Muse Wonder and Gemini 4 Argon;
admitting them is separate work (each still needs official-source
verification and editorial ratings).

## Iteration #27

**Observation**
The four-level quality scale saturates at `very_high`, and the engine
cannot tell a newer flagship from the models it ties with. Four
independent instances where a model's own provider called it a flagship
and the rating still had nowhere to go: `gemini-3.8-flash` (2026-09-02,
"a rating this 4-level scale has no room above"), `gpt-6-astra`
(2026-09-04, same wording), the Sonnet/Opus 5.5 pair (Iteration #22,
mirrored from their predecessors), and `gemini-4-argon` (2026-10-14).
Running the real engine on the 39-model dataset on 2026-10-14 shows the
effect: with `coding` then `reasoning` as priorities, Argon ranks #14 of
39 at a `very_high` budget and #12 of 36 at a `high` one, behind
cheaper models that carry the same `very_high` ratings. With context
window first it lands #7. `gpt-6-astra` has the same shape (it never
takes #1 against `gpt-5-6-sol`).

The cause is the tie-break, not a bug: when every ranked dimension ties,
the cheaper model wins, so a more expensive flagship with identical
ratings is outranked by design.

**Current decision**
Owner decision (2026-10-14): leave it as it is. "Practically the same
models, tie broken by price" is an honest answer given what the schema
can express; adding a fifth tier or a finer scale would mean inventing a
distinction no provider source supports (and ratings are never derived
from benchmarks, `SCHEMA.md`). No `SCHEMA.md`, `decision/` or dataset
change. Per `AGENTS.md`, a schema proposal waits until the owner asks
for one; four instances is above the threshold for raising it, not for
making it.

**Status**
Open, accepted limitation. Revisit if the owner wants the engine to
separate top-tier models: that needs an evidence source for "better than
`very_high`" first, then a schema decision. A static model comparator
(`FEATURES.md`, "Static Model Comparator") is the non-engine way to show
the differences the scale cannot rank.

**Update 2026-10-19 (the cause above was wrong)**
"The cheaper model wins" holds only when the developer ranks `cost`. Checked
with the real engine on the 43-model dataset (English, `very_high` budget,
`coding` then `reasoning`): 17 of the 33 qualifying models tie at the top
score (1.0000), because every ranked dimension sits at `very_high`, and ties
keep the dataset's load order, which is the file-name alphabetical order of
`dataset/models/` (the tied candidates came out in exactly that order). So
`claude-fable-5-1` ($60 blended per million tokens) is first,
`deepseek-v4-pro` ($5.28) ninth, `gemini-4-argon` twelfth, `gpt-6-1-sol`
fourteenth and `gpt-6-astra` ($60) fifteenth: price does not decide it, and
the models ahead of Argon are not all cheaper, contrary to the Observation. Price
enters the ranking only when `cost` is one of the developer's ranked
priorities. The tie-break is the alphabetical one already seen when Budget
was redesigned (Fase 6 in `HANDOFF.md`), which "Also strong options" was
built to soften. That list holds the runners-up within 2% of the winner's
score whose quality is at most one level below the winner's on every
dimension (`ALSO_STRONG_SCORE_GAP` and `_passes_quality_floor` in
`decision/explainer/explainer.py`): in this context it has 11 models,
including `gpt-6-1-sol` and `gpt-6-astra`, but not a tied model that sits two
levels lower on a dimension the developer did not rank, such as
`gemini-4-argon` (`medium` in creative writing against the winner's
`very_high`). Where the models qualify at all is a separate matter: the
budget bands are on input plus output price per million tokens, so
`gpt-6-astra` ($60) only qualifies at a `very_high` budget and `gpt-6-1-sol`
($12) from `high`.

Owner decision (2026-10-19): leave the tie-break as it is, with "Also strong
options" as the safety net. No `SCHEMA.md`, `decision/` or dataset change.
Wherever the decision above says "tie broken by price", read "tie broken by
dataset order". Status unchanged: open, accepted limitation.

## Iteration #28

**Observation**
Deprecation kept showing up with nowhere to go in the schema: Claude
Sonnet 4.5 (Iteration #22), the GPT-5 snapshots and Gemini 3.1
Flash-Lite (#23), GPT-4o and Gemini 3.5/3.7 Flash (#25). Each time the
lifecycle went into `Docs/models/{id}.md` as prose and the YAML stayed
untouched, because `ecosystem.maturity` is editorial and the engine does
not read it. The consequence, checked against the engine on 2026-10-14:
deprecated models still competed and could win. `gpt-5-nano`, which
OpenAI shuts down on 2026-12-11, was the #1 recommendation for any
cost-first context with a `medium` or looser budget.

All 39 entries were re-checked that day against each provider's own
page (Anthropic model deprecations, OpenAI deprecations, Gemini
deprecations, DeepSeek Models & Pricing, Mistral models overview,
Alibaba Model Studio recommended models). The dates already recorded in
`Docs/models/` all matched.

**Current decision**
Owner decision (2026-10-14), from three options (flag and exclude, flag
and keep ranking, delete now): a new objective `lifecycle` block
(`status`, `shutdown_date`, `replacement`; `SCHEMA.md`, Lifecycle),
required in every entry, and a hard filter in `decision/evaluator/`: a
`deprecated` model never qualifies, and its exclusion reason names the
provider's date and successor. It still appears in the result's
exclusions, the decision graph and the comparator. On its shutdown date
the YAML and its access routes are removed.

Seven entries are `deprecated`: `claude-sonnet-4-5` (2026-11-30),
`gpt-5`, `gpt-5-mini`, `gpt-5-nano` (2026-12-11), `gpt-4o`
(2027-01-14), and `gemini-3.5-flash`/`gemini-3.7-flash` (no shutdown
date; Google routes their endpoints to 3.6/3.8 Flash). Two calls in this
pass that the owner may want to revisit:

- `gemini-3.1-flash-lite` stays `active` with `shutdown_date:
  "2027-05-07"` and a replacement: Google lists the date and a successor
  but has announced no deprecation (a GA model with a dated lifespan).
  It keeps qualifying.
- `deepseek-v4-flash` is `active`: DeepSeek retired the V4-Flash model
  but still accepts the name and serves V4.1-Flash, which is what the
  entry has described since 2026-10-05.

Also decided with it: a dated alarm. `tests/test_catalog_dates.py`
fails from the first day a `cost.effective_until` or
`lifecycle.shutdown_date` has passed and warns during the 30 days
before. The engine itself never reads the calendar, so determinism
holds; the suite is the reminder that `HANDOFF.md` used to be.

Tests whose expected values changed were re-derived from real engine
runs, not guessed: 29 models qualify instead of 36 under a `high`
budget, `gemini-2.5-flash-lite` replaces `gpt-5-nano` as the cheapest
winner, and `gemini-3.8-flash` replaces `gemini-3.7-flash` in the
reasoning-then-cost case.

**Status**
Closed. Resolves Iteration #22's remove-vs-flag policy and Iteration
#25's open `gpt-4o` question. Next dates the alarm will raise:
`gpt-5-6-sol` price (wrong from 2026-11-22), `claude-sonnet-4-5` and
`gemini-4-argon` price (2026-11-30 / from 2026-12-01), the three GPT-5
snapshots (2026-12-11).

## Iteration #29

**Observation**
On 2026-10-14 Google's Gemini deprecations page says, for both the
Gemini 2.5 Pro and the 2.5 Flash tables: access to the 2.5 models is
limited "to users who have actively used them in the past"; they "are
not deprecated and will continue to be served until further notice",
and new projects should use 3.5 Flash-Lite or 3.8 Flash. None of
`gemini-2.5-pro`, `gemini-2.5-flash` or `gemini-2.5-flash-lite`
recorded this, and none of their access routes model it: for a new
developer, the route is not actually available.

It matters more after Iteration #28: with `gpt-5-nano` excluded,
`gemini-2.5-flash-lite` is now the cheapest qualifying model and the #1
recommendation for cost-first contexts.

**Current decision**
Owner decision (2026-10-14): record it and move on, as a first
instance. Lifecycle stays `active` (Google says "not deprecated"); the
restriction is noted in the three `Docs/models/` entries. No schema,
access-route or engine change.

**Status**
Open. Candidates when it is taken up: an access requirement (prior use
of the model) in Access Advisor, which keeps the recommendation
untouched, or a lifecycle status of its own, which would filter. A
second provider doing the same would make it a schema question.

**Update 2026-10-15:** the owner decided to stop recommending them and
approved the schema change: `lifecycle.status` gains `restricted`
(`SCHEMA.md`, Lifecycle), set on the three Gemini 2.5 models, and the
evaluator excludes it by attribute with the reason "limited by its
provider to developers who already used it". Owner calls on the open
details: the name `restricted`; a successor per model even though
Google gives only general advice (`gemini-2.5-flash-lite` ->
`gemini-3.5-flash-lite`, `gemini-2.5-flash` -> `gemini-3.8-flash`,
`gemini-2.5-pro` -> none), each YAML comment saying the pick is the
owner's; their own "Existing users only" badge on the site, not the
"leaving the catalog" notices, since Google keeps serving them; the
unsourced `gemini-2.5-pro-ai-studio` route removed. Rankings changed and
the affected tests were re-derived from real runs: `claude-haiku-5-5`
now wins cost-first contexts (tied with `gpt-6-luna` at $0.60 blended,
first by dataset order), and 26 models qualify under a high budget
instead of 29. Two tests no longer exercised what they claimed and were
replaced: the also-strong quality-floor case (the old model was 22%
behind on score, so it never reached the floor check) and the low-budget
free-access chip (no active free-access model wins under a low budget
any more, so the chip's rule is now tested on the real winner with only
its flag set). Status: closed.

## Iteration #30

**Observation**
The owner asked for prominent notices on the site: models about to stop
being recommended, introductory prices, and models that are new. The
first two were already in the dataset (`lifecycle`, Iteration #28;
`cost.effective_until`/`reverts_to`, Iteration #13). "New" was not:
nothing recorded when a model came out, and a "New" badge without that
date would be invented.

**Current decision**
Owner decision (2026-10-14), offered against "show only what is already
sourced": add `lifecycle.release_date` (`SCHEMA.md`, Lifecycle),
objective, required, `null` allowed. All 39 dates were read on
2026-10-14 from first-party pages and are cited in each YAML comment:
Anthropic's per-model pages ("Released"), the release-date column of
Google's Gemini deprecations page (Gemini 4 Argon from the Gemini API
release notes, GA 2026-10-13), OpenAI's API changelog, DeepSeek's and
Alibaba's release notes, Mistral's model card. One judgment call:
`deepseek-v4-pro` uses its first API availability (2026-04-24, "V4
Preview") rather than its GA date (2026-08-13), the same rule as
`gemini-3.1-pro-preview`.

The notices themselves are presentation (`interfaces/web/catalog_notices.py`):
"New" means released in the last 30 days, a promo is shown until its
`effective_until`, and a retiring model until its `shutdown_date`; the
only computation is days between a published date and today, and no
percentage or progress bar is shown because no total exists to measure
against. `decision/` reads none of it. A deprecated model shows neither
a promo nor a "New" badge (gemini-3.7-flash still stores an introductory
price, but it is no longer an offer).

The same pass confirmed Iteration #28's call on Gemini 3.5/3.7 Flash
with Google's own words: the Gemini API release notes of 2026-10-08 say
each "is deprecated and has been replaced by" its successor (now cited
in both YAML comments).

**Status**
Closed.

---

## Iteration #31

**Observation**
While researching the "Subscription or API?" section (owner request,
2026-10-14), every plan in `dataset/subscriptions/` and the four
`consumer_subscription` routes were re-read on the providers' own pages.
Four facts had drifted or were wrong:

- Claude Max includes monthly Claude API credits since 2026-10-07 (USD
  100 on Max 5x, USD 200 on Max 20x; a separate Console balance with no
  rollover that does not cover Claude Code). The plan's
  `documented_exclusions` said it documented none.
- Google AI Pro and Ultra include monthly Google Cloud credits (USD 10 /
  40 / 100) that apply to the Gemini API. Both plans said they documented
  none. Whether the credits already existed when those YAMLs were
  verified (2026-08-11 and 2026-08-27) could not be determined.
- Both Fable subscription routes listed `claude-pro` with
  `billing_scheme: subscription_quota`. On Pro, Fable runs on
  pay-as-you-go usage credits at API rates, outside the plan's limits;
  only Max includes it. `Docs/models/claude-fable-5.md` already said so,
  and the routes contradicted it.
- `gemini-2.5-pro-ai-studio`: no current plan page names Gemini 2.5 Pro,
  and Google limits the 2.5 models to existing users (Iteration #29).

Also: Max and Ultra are two tiers each, with separate prices (Max 5x/20x
USD 100/200, Ultra 5x/20x USD 99.99/199.99), and free-text
`documented_exclusions` cannot express included credits in a form a page
can compute with.

**Current decision**
Corrections without a schema change, on their own branch, merged before
the section (owner decision, 2026-10-14): the four plans'
`documented_exclusions` rewritten and re-dated, with the sources in YAML
comments; both Fable routes now require `claude-max` only; the 2.5 Pro
studio route keeps its requirement, with evidence status
`not_determined` and a caveat saying why. The access guides and
`Docs/models/claude-fable-5-1.md` say the same.

For the section itself the owner approved, the same day, an extension of
the plan schema: a required monthly US list price, an optional usage
multiplier in the provider's own words (never converted to tokens), and
optional included API credits; Max and Ultra split into 5x and 20x
plans; ChatGPT Plus and Pro added; and coverage routes only where an
official page names the exact model, never a family. Not applied yet.

**Status**
Corrections applied. Plan-schema extension approved, pending
implementation.

**Update 2026-10-15:** the plan-schema extension is implemented
(`SCHEMA.md`, "Subscription plans"): 10 plans, 95 routes, and
`decision/access/plan_compare.py` behind the new `/plans` page. One
deviation from the approved coverage, by the approved rule itself:
Gemini 3.1 Pro Preview gets no Gemini app route, because Google's plan
pages name "Gemini 3.1 Pro", not the catalog's "Gemini 3.1 Pro
Preview"; whether the app model is the preview is not stated. Also
found, not applied (owner decision: separate fix later): Claude Haiku
5.5 and Sonnet 5.5 are usable on Claude.ai Free and GPT-6 Luna on
ChatGPT Free, yet all three store `access.has_free_access: false`.
Status: closed.

**Update 2026-10-15 (later):** both open points are resolved, the free
access in Iteration #32 and the Gemini 3.1 Pro app route in Iteration
#34.

---

## Iteration #32

**Observation**
Iteration #31's update left a finding open: Claude Haiku 5.5 and Claude
Sonnet 5.5 are usable on Claude.ai's Free plan and GPT-6 Luna on
ChatGPT's Free plan, yet all three stored `access.has_free_access:
false`. Re-read on the providers' own pages on 2026-10-15: Anthropic's
Haiku page ("Free, Pro, Max, Team, and Enterprise users can select Haiku
5.5 on Claude.ai"), its Sonnet page ("Anyone can chat with Claude using
Sonnet 5.5 on Claude.ai"; claude.com/pricing marks Sonnet as included in
Free), ChatGPT's plan table (GPT-6 Luna "Sí" on Free; the es-419 page,
the only one served from the reviewer's region). None of the three has
a free API tier: Anthropic gives a one-time starter credit, and OpenAI's
Luna model page lists the Free tier as "Not supported".

The data was not wrong under the field's wording at the time: "without
paying for API usage" had been read as "a free API tier", which is why
the only `true` entries were Gemini models with a free tier in Google's
Gemini API, and why `Docs/models/gpt-6-luna.md` called ChatGPT Free "a
different surface". The open question was what the field means.

**Current decision**
Owner decision (2026-10-15), from three options (free API only, any free
path, free API plus the app shown as a separate route): the field counts
a free API tier, even with low rate limits, **or** the provider's free
consumer plan when the provider's own page names that exact model. A
paid plan never counts, however cheap. `SCHEMA.md`'s Access definition
says so, and so does `Docs/CATALOG_BOT.md`. The three models are now
`true`; each YAML comment and `Docs/models/{id}.md` Access section says
the path is the consumer app, not the API, because a free chat app is
not a way to build an application on the model.

Consequence on the site: Claude Haiku 5.5 wins cost-first contexts under
a low budget, so its result now shows the "Free access also documented"
chip, which links to those Access notes. The ranking is unchanged; the
field never affected it. The one test that asserted the old fact on the
real page (`tests/test_web_budget.py`) was updated to the new fact, same
scenario.

The same reading was applied to the rest of the catalog, read on the
providers' pages the same day, and two borderline cases went to the
owner. `deepseek-v4-pro` is now `true` too ("V4 Pro is now available on
app/web. Try it via 'Expert Mode'", DeepSeek's 2026-08-13 release note,
and the DeepSeek app announced as "100% FREE"). `gpt-5-6-terra` stays
`false` (owner decision): ChatGPT Free gives it only "limited access in
Work and Codex in the desktop app", not the model in the app at large.
`deepseek-v4-flash` stays `false`: its release note names the API only.
No change either: Mistral's Free
plan names "our latest models", not Mistral Large 3; no Alibaba page
found names Qwen3.8-Max on a free consumer surface; Gemini 4 Argon is
"not available on the Free tier"; Gemini 3.1 Pro Preview waits on the
app naming question (Iteration #31's update).

**Status**
Applied: four models `true` (the three above and `deepseek-v4-pro`).
Closed.

---

## Iteration #33

**Observation**
The admissions pass of 2026-10-15 (owner request) covered the candidates
left open since Phase 14: Mistral Large 4, Meta's Muse models, and
Qwen3.8-Flash, Qwen3.7-Plus and Qwen3.7-Flash. All read on the providers'
own pages the same day. Four frictions:

1. **Mistral Large 4** (`mistral-large-4`, public preview since
   2026-10-06): its model card shows the license as "Coming soon" and
   Mistral's announcement says "Weights drop end of this month", so
   `license: open-weights` would state something not yet true. Its
   price is a "Temporary sale price" ($0.68/$2.09 against a list
   $1.36/$4.18) with no end date, and `cost.effective_until` needs a
   published one.
2. **Meta publishes no supported-language list** for the Muse models
   (its model card is a PDF download, not read). The same gap as Claude,
   Qwen and Mistral, which carry curated lists.
3. **Muse Spark 1.3's output limit**: Meta's quickstart and
   coding-agents guide tell agents to register it with "Limits: context
   1048576, output 131072". The first output figure Meta publishes, which
   Iteration #21 had set as its revisit condition, but inside a
   recommended configuration rather than a limits table. Meta gives none
   for Muse Wonder.
4. **Audio**: Meta's models page says every Muse model takes audio input,
   then that "Audio understanding in Muse Spark 1.3 is currently not fully
   supported" (use 1.2 for audio). Muse Wonder's launch post adds that
   "audio-dependent use cases require confirmation of audio support on
   the release surface", while the API docs list audio for it.

Also: Muse Spark has Contributor-mode ids (`-contributor`), the same
model at a lower price in exchange for Meta training on your content;
Muse Spark 1.2 and 1.1 are earlier versions still served; Muse Wonder
Full is subscription-only with no API id. Qwen3.7-Flash is not in Model
Studio's catalog.

**Current decision**
Owner decisions (2026-10-15):
- Mistral Large 4 is not admitted yet. Re-check after 2026-10-31, when
  Mistral says weights and license will be out; it stays on the bot
  contract's "Owner work in progress" list until then.
- Admitted: `muse-wonder-1.0` (preview, `maturity: experimental`,
  `max_output: null`), `muse-spark-1.3` (`max_output: 131072` from Meta's
  agent configuration, `audio: false` on Meta's caveat), `qwen3.8-flash`
  and `qwen3.7-plus` (International scope; 3.7-Plus stores its <=256k
  tier, Iteration #24). Contributor ids, Spark 1.2/1.1 and Wonder Full
  stay in the docs, not the dataset.
- Meta's languages are curated, conservatively: English `very_high`;
  Spanish, Portuguese, French, German, Italian `high`. A short list keeps
  the models out of contexts they may serve, the safer error. The Qwen
  entries reuse `qwen3.8-max`'s curated list.
- Muse Wonder keeps `audio: true` per the API docs, the surface the entry
  describes; the launch post's hedge is in its doc.
- Editorial ratings were proposed by Claude with the provider's own
  words as evidence and approved by the owner before the commit.

First Meta entries: `Docs/access-guides/meta.md` and
`dataset/access_routes/meta/` are new.

**Status**
Four admitted (43 models, 98 routes). Mistral Large 4 pending, re-check
after 2026-10-31.

---

## Iteration #34

**Observation**
Iteration #31's update left `gemini-3.1-pro-preview` without a Gemini app
route: Google's plan pages say "Gemini 3.1 Pro" ("Expanded access to
Gemini 3.1 Pro" on AI Pro, "Higher access" on AI Ultra) and the catalog
entry is "Gemini 3.1 Pro Preview", so the exact-name rule did not match.
Re-read on Google's pages on 2026-10-15: the Gemini API model list
(`ai.google.dev/gemini-api/docs/models`) shows the name "Gemini 3.1 Pro"
with the id `gemini-3.1-pro-preview`, and there is no other 3.1 Pro id
(the model card lists only "Preview" versions). "Gemini 3.1 Pro Preview"
is the model card's title, which this catalog took as the display name.
The free Gemini app names only "our Flash-Lite model".

**Current decision**
Owner decision (2026-10-15): the plan pages name the model, because the
provider's own API model list gives that same name to this id. New route
`gemini-3.1-pro-preview-gemini-app` (AI Pro, Ultra 5x, Ultra 20x; not for
production), with the usual caveat that Google does not say the app
serves the API snapshot. A plan page's name matches a catalog entry when
it is the exact name the provider's own model list gives that entry's
id; a family name still does not count. `has_free_access` stays
`false`. `Docs/CATALOG_BOT.md` says the same.

**Status**
Applied (99 routes). Closed.

---

## Iteration #35

**Observation**
The full audit of 2026-10-15 (owner request) re-read the dataset against
what the site shows and found two data problems:

- `mistral-large-3` stored `max_output: 262144`, the same number as its
  context window. `Docs/models/mistral-large-3.md` said both values had
  never been matched to a source (the model card returned a 404 on
  2026-08-07). The card resolves now: context "256k" (262,144), no
  output ceiling published. A copied context window is the placeholder
  Iteration #26 rules out.
- 43 of 99 routes had `evidence.caveat` text written as an audit note
  ("primary evidence.source_url", "see docs/models/...", "read directly
  2026-10-08", "Corrects an earlier pass in this catalog"), and the
  result page shows caveats to visitors as they are. Two were also out of
  date (Gemini 4 Argon's said its Gemini app access was not modeled; it
  has been since 2026-10-14).

**Current decision**
Owner decisions (2026-10-15): `mistral-large-3` gets `max_output: null`,
and the caveats are rewritten for a developer, keeping billing,
requirements, region, limits and the app-versus-API snapshot note. The
audit trail they carried is either already in each model's
`Docs/models/{id}.md` or moved there (`claude-fable-5.md`: how its cloud
routes were added). New rule in `Docs/CATALOG_BOT.md`: caveats are
user-facing text, the audit trail belongs in `Docs/models/`. No schema
change.

**Status**
Applied. Closed.

---

## Iteration #36

**Observation**
Iteration #33 (2026-10-15) did not admit Qwen3.7-Flash, recording:
"Qwen3.7-Flash is not in Model Studio's catalog." On 2026-10-22 Alibaba
Cloud's own pages list it:

- A model page, `model-studio/qwen3-7-flash` ("Last Updated:Oct 11,
  2026"), under Model List, Text Generation: capabilities, context
  limits (1,000,000 context, 131,072 output), pricing by scope, rate
  limits and the snapshot `qwen3.7-flash-2026-07-15`.
- Model Studio's pricing page lists `qwen3.7-flash` ("Currently
  equivalent to qwen3.7-flash-2026-07-15"), International scope, in three
  tiers by input length: $0.03/$0.13 up to 32k, $0.10/$0.40 to 256k,
  $0.20/$0.80 to 1M.
- "Model lifecycle and updates" (`newly-released-models`) dates its
  International release 2026-07-21, and adds a US deployment scope on
  2026-10-08 ("qwen3.7-flash is now available with the US deployment
  scope in the US (Virginia) region").

The release date shows the model was on Model Studio before Iteration
#33's pass, so that pass most likely missed it rather than Alibaba
adding it since. Model Studio's "Recommended models" overview does not
list it (it lists `qwen3.8-flash`), which may be where it was looked for.

**Current decision**
Proposed, not decided: the owner asked on 2026-10-22 for every open
owner-decision item to be proposed in the bot PR for review. The entry
follows the existing Qwen choices: International (Singapore) scope, the
lowest price tier as the one a typical first request hits (Iteration
#24), the curated Qwen language list (Iteration #33), `json_mode` on the
same basis as `qwen3.8-max`. The quality ratings are the bot's judgment
from Alibaba's own description, recorded with their evidence in
`Docs/models/qwen3.7-flash.md`: `coding: high` on its explicit coding
claim, `medium` elsewhere for lack of any claim.

**Status**
Proposed in the bot PR of 2026-10-22, pending the owner's review.

---

## Iteration #37

**Observation**
Iteration #6 kept models surfaced through Google Antigravity out of the
dataset for two reasons: Antigravity's docs published "only
subscription-tier rate limits", no per-token price, and a forum thread
claimed that "Antigravity's model labels don't reliably match what's
actually deployed". Its revisit condition: "Revisit if Google ever ships
Antigravity models through the standard token-priced Gemini API".

On 2026-10-22 Google names an existing entry in Antigravity on two of its
own pages:

- The Google One plans page: "Expanded access to Gemini 4 Argon in Google
  Antigravity and Google AI Studio" (AI Pro), "Higher access to Gemini 4
  Argon in Google Antigravity and Google AI Studio" (AI Ultra), and an
  "Access to Gemini 4 Argon" row under Google Antigravity.
- Antigravity's models page, "Reasoning model" table: Gemini 4 Argon not
  on "Free & Google AI Plus", on Google AI Pro ("Available on Google AI
  Pro for non-trial subscriptions only") and on Google AI Ultra; "Not
  available in Antigravity IDE. Available in the Antigravity App,
  Antigravity CLI, and IDE extensions."

Iteration #6 was about admitting models that only Antigravity exposes.
Gemini 4 Argon is already an entry, priced and sourced on the Gemini API,
so the first reason does not apply to a route: routes carry no price. The
second is about labels; Google's own Gemini API model list gives
`gemini-4-argon` the exact name both pages use, which is the match rule
of Iteration #34. As with the Gemini app, Google does not say Antigravity
serves the API snapshot.

**Current decision**
Proposed, not decided (owner request, 2026-10-22): one route,
`gemini-4-argon-antigravity`, with the shape the schema already has for
the Gemini app (`consumer_subscription` surface; requirement
`consumer_subscription` on `google-ai-pro`, `google-ai-ultra-5x`,
`google-ai-ultra-20x`; `subscription_quota`; not for production). No
schema or code change. A new `google#antigravity` section in the Google
access guide. The Pro trial exclusion and the IDE exclusion are in the
caveat, since the schema has no field for either.

Not proposed: the same table lists other entries in Antigravity (Gemini
3.8 Flash on every plan, Claude Sonnet 5.5 and Opus 5.5 "(Thinking)" on
Pro and Ultra). They were not part of the owner's request.

**Status**
Proposed in the bot PR of 2026-10-22, pending the owner's review.

**Update 2026-10-27 (owner accepted; caveat corrected)**
The owner merged the route. Before merging, the page was re-read rendered in
a browser: Argon's dagger note says "Available with paid Google AI Pro plans
or on trial with eligible premium devices", the "non-trial subscriptions
only" text belongs to the Claude rows, and the "Not available in Antigravity
IDE" sentence is not on the page. The caveat and the guide were corrected, so
the Pro trial exclusion and the IDE exclusion described above are no longer
in the caveat. Status: accepted.

---

## Iteration #38

**Observation**
On 2026-10-27 OpenAI's pages list a model the catalog does not have:
GPT-6.1 Terra (`gpt-6.1-terra`). The API changelog dates it "Oct 26 ...
Released GPT-6.1 Terra"; the models index lists it under Flagship models
between GPT-6.1 Sol and GPT-6 Luna; the pricing page's Flagship table
gives $1.00 / $5.00 short context and $2.00 / $7.50 over 272K input
tokens; the model page gives text and image input, text output, a
1,050,000-token context and 128,000 max output tokens. It is not on the
deprecations page, and GPT-5.6 Terra is not deprecated by it.
`Docs/IMPLEMENTATION_NOTES.md` has no earlier record of the model.

**Current decision**
Proposed, not decided: `gpt-6-1-terra` with a direct API route, on the
same choices as `gpt-6-1-sol` (short-context tier, Iteration #24; curated
OpenAI language list; `json_mode` on structured outputs). The quality
ratings are the bot's judgment from OpenAI's positioning against
GPT-5.6 Terra and GPT-6.1 Sol, recorded with their evidence in
`Docs/models/gpt-6-1-terra.md`. `has_free_access: false`: no free API
tier, and the announcement names only paid ChatGPT plans. No ChatGPT
route: ChatGPT's plan page returned HTTP 403 to the audit, and the
announcement is not a plan page (section 5 of `CATALOG_BOT.md`).

With the model in the catalog, two engine tests change their result:
`test_each_priority_order_is_offered_once` now also offers "Creative
writing as your first priority", and
`test_alternatives_section_is_omitted_when_every_alternative_is_also_strong`
no longer finds "Also strong options". Neither test was edited.

**Status**
Proposed in the bot PR of 2026-10-22, pending the owner's review.

## Iteration #39

**Observation**
On 2026-10-29 OpenAI's API changelog has a new entry, "Oct 28 ... API
credits for ChatGPT subscribers": "Eligible ChatGPT Pro and Business
subscribers can now claim up to $500 per month in free API credits as a
subscription benefit." Its guide
(`developers.openai.com/api/docs/guides/chatgpt-api-credits`, read as raw
markdown) gives the amounts per tier ("Pro ($100 tier) | $100", "Pro ($200
tier) | $200", "Pro ($500 tier) | $500"), the conditions (a paid
subscription at least seven days old, no free trials; one link to an API
organization the subscriber owns, with the same email; a prorated first
grant; "Unused credits expire at the end of the billing cycle and don't
roll over") and the exclusions ("Codex usage through API keys is not
supported by this benefit"; the credits "don't increase your ChatGPT or
signed-in Codex usage limits"). Plus, Go and Free are named as ineligible.
The three `chatgpt-pro-*` plans had `api_credits: null` and an exclusion
saying API usage is not included, from the Pro tiers help article read on
2026-10-14; that article returns HTTP 403 to the audit.

**Current decision**
Proposed, not decided: `api_credits` on `chatgpt-pro-100`, `-200` and
`-500` with the tier's amount, `surface: direct_api` and the conditions
above, the same shape as Claude Max (Iteration #31). The exclusion line is
rewritten from the developer guide, and the OpenAI access guide says the
Pro tiers include the credits. `chatgpt-plus` is unchanged. Business is
not a plan in the catalog.

**Status**
Proposed in the bot PR of 2026-10-29, pending the owner's review.

## Iteration #41

**Observation**
On 2026-11-06 Google's deprecations page says `gemini-2.5-pro` and
`gemini-2.5-flash` are deprecated, with shutdown date 2026-12-01 and
recommended replacements `gemini-3.8-flash` and `gemini-3.5-flash-lite`.
From that date the API routes requests and bills the successor's rates.
Both entries were `restricted` (Iteration #29), Flash with the owner's
stand-in successor `gemini-3.8-flash` and Pro with `replacement: null`.
`gemini-2.5-flash-lite` is still "not deprecated" on that page.

The same day, Mistral's Large 3 card says the model is deprecated as of
2026-10-31 and names Mistral Large 4. No shutdown date. Large 4's own
card is GA (2026-10-06), id `mistral-large-4`, context 1M, $0.70/$2.10,
license "Mistral Ecosystem Open Weight License". Iteration #33 held it
out because the license and weights were not published yet.

**Current decision**
Pro and Flash are `deprecated` with the dates and replacements Google
names. Flash-Lite stays `restricted`. Large 3 is `deprecated` with
`shutdown_date: null` and `replacement: null`, because Large 4 is not
in the dataset and a replacement must name a model that is. Large 4
is still not admitted: the license blocker is gone, and an admission
still needs a full entry, including editorial ratings.

**Status**
Applied for the three deprecations. Large 4 remains owner work in
progress.

## Iteration #40

**Observation**
On 2026-10-31 Anthropic's pricing page (`claude.com/pricing`) lists
"Max ... $100 Per month ... 5x Pro usage every 5 hours and every week*"
and "Ultra ... $200 Per month ... No 5-hour limit ‡ 10x Pro usage every
week* $200 a month in API credits", with "‡ No 5-hour limit for verified
accounts." Its help articles agree: Max gives "five times the Pro plan's
usage every five hours and every week"
(`support.claude.com/en/articles/11049741-what-is-the-max-plan`); Ultra
gives "10 times the Pro plan's usage every week", and "Verified Ultra
accounts don't have a five-hour limit. If your account isn't verified
yet, a temporary limit applies"; "The Max 20x plan is now called the
Ultra plan" (`.../17728952-what-is-the-ultra-plan`). The Claude Code
article says "Pro and Max plans have a five-hour session limit and a
weekly limit. Ultra plans have a weekly limit, and verified Ultra
accounts don't have a five-hour session limit"
(`.../11145838-use-claude-code-with-your-pro-max-or-ultra-plan`). The
API-credits article moved to
`.../17154008-monthly-api-credits-for-max-ultra-and-team-plans`: "Max |
$100", "Ultra | $200". The catalog stored `claude-max-20x` ("Claude Max
20x", 20x Pro per 5-hour session) and `claude-max-5x` ("Claude Max 5x",
5x per 5-hour session), from the pages read on 2026-10-14. The Opus 5.5,
Haiku 5.5 and Fable pages and the Fable-by-plan article now name Ultra
next to Max.

**Current decision**
The owner's decision of 2026-10-31: rename `claude-max-20x` to
`claude-ultra` ("Claude Ultra") and store its multiplier as factor 10,
scope "weekly usage", relative to `claude-pro`. Price (USD 200) and API
credits (USD 200 a month) are unchanged. The verified-account condition
on the no-5-hour-limit is a documented exclusion of the plan. By the same
decision `claude-max-5x` keeps its id; its name becomes "Claude Max" and
its scope "usage every 5 hours and every week" (factor 5, USD 100). Both
plans cite the new API-credits article. The four Claude subscription
routes name `claude-ultra`, and the Anthropic access guide, the Haiku
5.5 and Fable 5.1 model docs are updated. Under the owner's one-off
exception of 2026-10-31, the `Docs/SCHEMA.md` example and the seven tests
that named the old id or multiplier were updated for the rename only.

**Status**
Proposed in the bot PR of 2026-10-29 (PR #9, commit of 2026-10-31),
pending the owner's review.
Owner's one-off test exception of 2026-10-31: the seven tests and the `Docs/SCHEMA.md` example were updated for the rename only; the suite passes.

## Iteration #42

**Observation**
The bot's audit of 2026-11-10 found three models that are not in the
dataset. All three were read on the providers' own pages that day.

- **Claude Fable 5.2** (`claude-fable-5-2`). Model page: "Released
  November 9, 2026", 1M context, 128K output, $8 / $40. Deprecations page:
  "Active | N/A | Not sooner than November 9, 2027". It is on Bedrock,
  Foundry (Anthropic-hosted, Preview) and Vertex AI (GA), and on Claude
  Max and Ultra per the Fable-by-plan article. Fable 5.1 left the
  overview's compare table for its "Legacy models (still available)"
  list, but the deprecations page still says "Active".
- **Gemini 4 Carbon** (`gemini-4-carbon`). The release notes say GA on
  November 10, 2026. Pricing: "$2.00 through November 30, 2026. $4.00
  starting December 1, 2026" (input) and $10.00 → $20.00 (output), "not
  available on the Free tier". AI Studio needs AI Ultra; the Gemini app
  and Antigravity list it on Ultra only. The review log of 2026-10-31
  recorded that it was "still not on Google's models page"; it is on that
  page now.
- **Muse Ember** (`muse-ember-1.0`). Meta's new small model line, in
  Standard mode only. Two price tiers by input length ($0.10 / $0.50 up
  to 200K input tokens, $0.30 / $1.50 above it, billed in full).
  1,048,576 context, 524,288 output, text, image, video, audio and PDF
  input. Released November 9, 2026 (Meta AI Research post).

`IMPLEMENTATION_NOTES.md` had no earlier record of any of the three
being refused. Muse Ember is none of the Meta ids Iteration #33 keeps
out (Contributor ids, Spark 1.2/1.1, Wonder Full) and is not
open-weight.

**Current decision**
Owner decision (2026-11-10): add all three ("Todos"), with the
editorial ratings marked as the bot's criterion. The bot proposed the
entries on the existing conventions. Fable 5.2 uses the Claude routes
and curated Claude languages, with `shutdown_date: null` because a "not
sooner than" floor is not a date (`CATALOG_BOT.md`, section 3). Carbon
uses the Argon shape: the default `max_output`, the introductory price
with `effective_until` and `reverts_to`, and Ultra-only subscription
routes. Muse Ember uses the lower price tier (Iteration #24) and the
curated Meta languages (Iteration #33). Fable 5.1's lifecycle is not
changed, because Anthropic publishes no deprecation for it. The quality
ratings and their reasoning are in each `Docs/models/{id}.md`. Fable
5.2's `creative_writing` is `high`, not Fable 5.1's `very_high`,
because no page claims creative writing and 5.1's value was inherited.

Adding the models changes eleven engine tests' results (new entries in
budget-tier sets, qualifying counts, "Also strong options" and what-if
headlines, and the catalog notices). Only the catalog counts were
updated (`CATALOG_BOT.md`, section 6). The others were left as they are.

**Status**
Proposed in the bot branch of 2026-11-10, pending the owner's review of the
ratings and the eleven red tests.

## Iteration #43

**Observation**
The 2026-11-10 branch never opened a pull request. Re-read on 2026-11-11,
the objective fields match the pages the entries cite: Fable 5.2 is
$8 / $40, 1M context, 128K output, released 2026-11-09, "Not sooner than
November 9, 2027". Carbon is GA on 2026-11-10 at $2 / $10 through
2026-11-30, then $4 / $20, default output 65,536. Ember is
`muse-ember-1.0` at $0.10 / $0.50 up to 200K input tokens and $0.30 /
$1.50 above that, context 1,048,576, output 524,288, released 2026-11-09.

**Current decision**
Keep the bot's editorial ratings as proposed. Re-derive the eleven tests
from runs of this dataset. One scenario changed on purpose: cost then
context window at a low budget now ties GPT-6 Luna with Muse Ember, so
the "unmatched winner" check uses context window then cost, which still
has no tie.

**Status**
Applied on the review branch. Ratings still want the owner's eye.

## Iteration #44

**Observation**
Google's release notes of 2026-11-02 (`aistudio.google.com/docs/changelog`)
and its deprecations page (`aistudio.google.com/docs/deprecations`) say
`gemini-2.5-pro` and `gemini-2.5-flash` are deprecated, no longer
selectable in Google AI Studio, and that from December 1, 2026 their API
requests "automatically route to" `gemini-3.8-flash` and
`gemini-3.5-flash-lite` respectively, billed at the new model's rates. The
deprecations table gives "December 1, 2026" as the shutdown date and those
two ids as the recommended replacements. `gemini-2.5-flash-lite` "is not
deprecated and remains available through the API until further notice".
The Gemini API docs moved from `ai.google.dev/gemini-api/docs/*` to
`aistudio.google.com/docs/*`; the old addresses answer with a 301 to the
new ones.

**Current decision**
The owner's decision of 2026-11-03, which changes the Iteration #29
decision for these two models: `gemini-2.5-pro` and `gemini-2.5-flash` go
from `restricted` to `deprecated`, and their successors follow Google:
`gemini-2.5-pro` → `gemini-3.8-flash` (was `null`), `gemini-2.5-flash` →
`gemini-3.5-flash-lite` (was `gemini-3.8-flash`, the owner's earlier
pick). Both replacement ids exist in `dataset/models/`. `gemini-2.5-flash-lite`
stays `restricted` with `gemini-3.5-flash-lite`. `shutdown_date` stays
`2026-12-01` for now: the owner has not yet decided whether to read the
deprecations table's "earliest possible dates" as a floor.

By the same decision, every Gemini API source URL in `dataset/`,
`Docs/models/` and `Docs/access-guides/google.md` was rewritten from
`ai.google.dev/gemini-api/docs/...` to the `aistudio.google.com/docs/...`
address the old one redirects to, after checking that the new address
answers HTTP 200 (`quickstart` became `get-started`; query strings such
as `?hl=es-419` were kept). All 23 distinct addresses had a working
equivalent, so no old URL was kept as a source. The only remaining
`ai.google.dev` mentions are prose (the domain named as a source family,
and the "formerly ... which now redirects" notes in the two 2.5 YAML
comments). The routes' `consulted_at` dates were not changed: the pages
were not re-read for their content, only their address was checked.
Older entries in `CHANGELOG.md`, `IMPLEMENTATION_NOTES.md` and
`CATALOG_NEWS_LOG.md` keep the old URLs.

Under the owner's one-off exception of 2026-11-03, the six tests that
hard-coded the old status or successors were updated for this change only:
`test_lifecycle.py::test_the_real_dataset_marks_exactly_the_provider_deprecated_models`
(the two models added to the deprecated set),
`test_restricted.py::test_the_real_dataset_marks_exactly_the_gemini_2_5_models`
and `::test_restricted_models_are_not_listed_as_leaving_the_catalog`
(`RESTRICTED` is now `gemini-2.5-flash-lite` alone),
`test_catalog_notices.py::test_retiring_lists_dated_shutdowns_first_then_routed_ones`
(the two models at 48 days, the active entry now at index 7) and
`::test_result_page_dock_explains_the_winners_introductory_price`
("9 models deprecated") and
`test_restricted.py::test_successors_follow_the_owners_per_model_pick`
(its two expectations only: `gemini-2.5-flash` → `gemini-3.5-flash-lite`,
`gemini-2.5-pro` → `gemini-3.8-flash`; the owner extended the exception
to it the same day). The suite passes.

**Status**
Proposed in the bot PR of 2026-11-03 (PR #10), pending the owner's review.

**Update 2026-11-19:** merged into `main` as PR #10 (merge `a37ca55`). The
deprecations, the successors and the test edits this iteration describes had
already landed in Iteration #41 (2026-11-06) with the same values, so only
the source-URL move was new; the nine conflicts were resolved in favor of
`main`, and this iteration was renumbered from #41 to #44 because #41 was
taken. `gemini-2.5-pro` and `gemini-2.5-flash` keep `deprecated`, shutdown
2026-12-01 and the replacements Google names, so the reading of the
deprecations table's "earliest possible dates" stays as `2026-12-01`. The
owner confirmed on 2026-11-03 that the successor decision and the test edits
in this iteration are theirs. All 24 distinct `aistudio.google.com/docs`
addresses in `dataset/`, `Docs/models/` and the access guides, which include
the Carbon pages added on 2026-11-10, returned HTTP 200 on 2026-11-19, and
no source link remains on `ai.google.dev`; the few mentions left are prose
about the move.

## Iteration #45

**Observation**
On 2026-11-03 the three conditions Iteration #33 set for Mistral Large 4
hold on Mistral's own pages. The weights are public
(`huggingface.co/mistralai/Mistral-Large-4-1T-A52B`, released with the
announcement of 2026-10-29); the license, which the card showed as
"Coming soon", is the Mistral Ecosystem Open-Weight License; and the
price is stated as permanent: "Starting today, Mistral Large 4 is priced
at $0.70 input / M, $0.07 cached input / M, and $2.10 output / M
tokens", with the docs card showing those figures and no sale marker
(the October 6 launch pricing was "50% off for 2 weeks"). Five frictions:

1. **A license with a condition.** The license is a modified MIT: free
   to use, modify, fine-tune and commercialize, except that a business
   that operates a "Model as a Service" offering needs a separate
   commercial license from Mistral (internal use, end-user products with
   the model embedded and use through Mistral's own products are exempt).
   The schema's `license` offers `proprietary`, `open-weights` and
   `open-source`, with no field for conditions.
2. **Context size.** The docs card says "1M" and has no token count. The
   exact figure, 1,048,576, is `max_position_embeddings` in the
   `config.json` of Mistral's own Hugging Face repository.
3. **Status.** The docs card, dated October 6, 2026, still says "Public
   Preview", and the announcement calls the weights "this improved
   Mistral Large 4", a later checkpoint than the preview. The models
   overview lists the model in its public catalog.
4. **Other places it is served.** The announcement lists Microsoft
   Foundry, NVIDIA-hosted endpoints and OpenRouter. No route was added:
   a cloud route needs the cloud's own docs and a hosting platform is the
   owner's call.
5. **Mistral Large 3 is now listed as deprecated.** The "Deprecated &
   retired models" table of Mistral's models overview lists Mistral Large
   3 (`mistral-large-2512`) with deprecation 10/31/2026, retirement
   4/30/2027 and Mistral Large 4 as the alternative. The dataset has it
   `active` (read on 2026-10-14 under the generalist models). Mistral
   Medium 3.5 has the same dates and alternative; it is not in the
   catalog.

**Current decision**
The owner's decision of 2026-11-03: admit `mistral-large-4` with every
field filled from Mistral's pages (`Docs/models/mistral-large-4.md`).
`license: open-weights`, the condition written in the self-hosted
route's caveat; `release_date: 2026-10-06` (the card's date, first API
availability in Public Preview); `context_window: 1048576`;
`max_output: null` (Iteration #26); `cost` $0.70/$2.10, the price in
force, with no `effective_until` because Mistral states no end date;
`has_free_access: false` (Iteration #32); `maturity: experimental`,
because the card's label outweighs the catalog listing. Two routes, the
Mistral API and self-hosted open weights, and a new access-guide
section, `mistral#self-hosted-large-4`, since the existing self-hosted
section describes Large 3's repository and hardware. Editorial ratings:
`reasoning` high, `coding` high, `creative_writing` medium,
`instruction_following` high, `integration_ease` medium, and the
language ratings of the model doc, proposed with Mistral's own words as
evidence and approved by the owner before the commit.

Mistral Large 3 is not changed in this iteration. Marking it
`deprecated` (shutdown 2027-04-30, replacement `mistral-large-4`) would
stop the engine recommending it and touches the tests that name it, so
it is the owner's decision.

Counts: 46 models, 106 routes, 46 models with a direct-API route. Four
expectations that list catalog members were updated for the new entry
(`test_evaluator`'s Korean-language set gains the model;
`test_explainer_alternatives_outranked` expects 33 qualifying and 29
outranked; `test_whatif` expects 33 qualifying before the change). No
winner changed and no assertion was weakened.

**Status**
Mistral Large 4 admitted (46 models, 106 routes). Mistral Large 3's
deprecation: owner decision pending.

**Update 2026-11-04:** the owner decided to mark `mistral-large-3`
`deprecated`: `shutdown_date` `2027-04-30`, `replacement` `mistral-large-4`.
Sources: Mistral's model card ("This model is deprecated. Use Mistral Large
4 for new integrations.", deprecation date 10/31/2026), the retirement date
in the "Deprecated & retired models" table of its models overview, and its
lifecycle policy (`docs.mistral.ai/inference/model-lifecycle`), which defines
Deprecated as "Retirement announced. Still accessible until the retirement
date." So the date is a firm one, not a floor, and a General Availability
model gets six months' notice (10/31 to 4/30). The same policy says a Public
Preview model allows silent updates and has no guaranteed path to General
Availability, which supports `maturity: experimental` for `mistral-large-4`.
Nothing else in the Large 3 entry changes; its two routes stay until the
retirement date.

Twelve tests failed with the catalog change and were updated to what the
engine returns over the real dataset. A thirteenth kept passing for the wrong
reason. Three of the thirteen needed more than a number:
- `test_recommend_shows_also_strong_options_when_practically_tied` kept
  passing, but only because "Mistral Large 3" is still named on the page as
  an excluded and retiring model. It now checks the options that are tied
  (`Qwen3.7-Plus`, `Qwen3.8-Flash`).
- `test_excluded_models_carry_their_disqualification_reasons` required a
  language reason on every excluded model. Large 3 supports Korean and is
  excluded as deprecated, so the check exempts it and requires its
  deprecation reason; every other excluded model must still lack Korean.
- `test_a_mixed_group_says_which_option_is_an_exact_tie` moves from context
  window alone to instruction following then context window (budget low). It
  gives the same sentence; with Large 3 out, context window alone leaves only
  the exact tie, because scores are relative to the models that qualify.
No assertion was weakened. Over 216 engine scenarios Large 3 was the winner
in 24 and a top-three alternative in 80; 45 winners change in all.

Status after the update: Mistral Large 3 deprecated (owner decision of
2026-11-04); counts unchanged at 46 models and 106 routes.

**Update 2026-11-19:** integrated with `main`, which had moved on:
Iterations #41 to #44 were taken, so this one is #45. Three things changed
under it. (1) `main` marked `mistral-large-3` `deprecated` on 2026-11-06
(Iteration #41) from the model card alone: no retirement date, and
`replacement: null` until Large 4 was admitted. The `shutdown_date`
2027-04-30 and `replacement: mistral-large-4` above apply on top of that;
the card, the overview table and the lifecycle policy were read again on
2026-11-19 and say what they said on 2026-11-04. (2) Mistral's card for
`mistral-large-4` was read again the same day: it now carries the label GA
and the date November 5, 2026 (on 2026-11-03: Public Preview, October 6,
2026); price, license and context are unchanged. `release_date` stays
2026-10-06, the first API availability (Mistral's changelog of that day), by
the rule of Iteration #30 that a preview date wins over the GA date, as for
`deepseek-v4-pro`. With the label gone, the reason for `maturity:
experimental` is gone too, so `maturity` is now `stable`, which Mistral's
lifecycle policy backs (GA is "production-ready and stable", no silent
updates); the owner approved the change on 2026-11-19 and the other ratings
stand. The direct-API route caveat dropped its Public Preview sentence. (3)
Counts and ranking tests were re-derived from engine runs over the dataset
with Claude Fable 5.2, Gemini 4 Carbon and Muse Ember: 49 models, 116 routes
and 49 models with a direct-API route, and 34 models qualifying at a high
budget instead of 33. Six test files changed for it (`test_loader`,
`test_access_loader`, `test_catalog_notices`, `test_evaluator`,
`test_explainer_alternatives_outranked` and `test_whatif`), each to what the
engine returns; no assertion about a winner changed and none was weakened.
The edits this branch had made to the same tests before `main` re-derived
them (2026-11-06 and 2026-11-10) were dropped in favor of `main`'s versions,
which already covered Mistral Large 3's deprecation more strictly.

## Iteration #46

**Observation**
The catalog bot's branch `bot/catalog-2026-11-13` (two commits, no PR)
adds Gemini 4 Hydrogen (`gemini-4-hydrogen`, generally available
2026-11-12) with four routes and, on 2026-11-16, a Vertex AI route. Read
on Google's own pages on 2026-11-20 (model page, pricing, deprecations,
release notes, "What's new", the AI Studio plans page, the Google One
plans page, the Agent Platform pricing page and developer's guide, and
Antigravity's models page rendered in a browser): every objective value
matches the branch. Three things did not carry over as they were:

1. **Antigravity.** The branch records Hydrogen as "✅" in all four plan
   columns of Antigravity's "Reasoning model" table, free plan and Google
   AI Plus included. The page as read on 2026-11-20, in English and in
   Spanish, says "❌" for Free & Google AI Plus, "✅" with the footnote
   "Available on Google AI Pro for non-trial subscriptions only" for Pro,
   and "✅" for Ultra and Enterprise. The page was not archived on
   2026-11-13, so whether it changed or the bot misread it is unknown.
2. **Ratings.** The bot rated reasoning and coding `high`. The catalog
   rates `gemini-3.8-flash` `very_high` on both, Google's migration guide
   moves workloads from it to Hydrogen, and the "What's new" page says
   Hydrogen "Writes cleaner code" and "cuts fabricated claims by more than
   5x compared to Gemini 3.8 Flash". A `high` would put the newer model
   below the one it improves on.
3. **Iteration numbers and shared files.** The branch's Iterations #44
   and #45, its CHANGELOG entries and its Google-guide edits collide with
   `main`'s (#44 and #45 exist, and the guide moved its links to
   `aistudio.google.com` with PR #10), and the test counts conflict. The
   branch cannot be merged as it is.

The Free plan is not a subscription entry in `dataset/subscriptions/`, so
a route for a model that Google gives to the Free plan (AI Studio, here)
cannot name it: it lists the paid plans the pages name and documents the
Free plan in its caveat. First appearance of this friction in this
log; it is not a proposal to change `SCHEMA.md`.

**Current decision**
Assembled by hand on `main` from the branch's files, not merged (the same
approach as PR #7 and Iteration #44's renumbering). Five routes:
`gemini-4-hydrogen-direct-api`, `-ai-studio`, `-gemini-app`,
`-antigravity` and `-gcp-vertex`. The Antigravity route lists Google AI Pro
(non-trial), Ultra 5x and Ultra 20x, and its caveat says the free plan and
Google AI Plus do not have the model there. `has_free_access` stays
`true`: the Gemini API's free tier and the AI Studio free plan both name
the model, which is what Iteration #32 counts. `cost.*` is $1.50/$7.50
with no end date; `max_output` is the default 65,536 (the 1,048,576 with
long decode is in the model doc, as in Iterations #24 and #26).

Ratings: the owner set reasoning and coding to `very_high` on 2026-11-20,
matching `gemini-3.8-flash`. Creative writing `medium`, instruction
following `high`, `integration_ease: high` and `maturity: stable` are the
bot's judgment and have not been reviewed by the owner. A
`google#gcp-vertex` section was added to the Google access guide so the
Vertex route's `guide_ref` resolves; no other Gemini model has a Vertex
route, and none was backfilled.

Tests re-derived from engine runs over the dataset: the model and route
counts (50, 121) and the direct-API count (50) in `test_loader` and
`test_access_loader`; and five expectations in
`test_explainer_also_strong` (15 also-strong options with Hydrogen in the
set), `test_explainer_alternatives_outranked` (Hydrogen excluded for
Korean; 35 qualifying and 31 outranked at a high budget) and
`test_whatif` (35 qualifying; Hydrogen takes Claude Sonnet 5.5's place in
the origin's top alternatives). No assertion about a winner changed and
none was weakened.

**Status**
Hydrogen admitted (50 models, 121 routes, 365 tests). The sibling bot
branches `bot/catalog-2026-11-12` (Gemini Decision) and
`bot/catalog-2026-11-16` (Qwen4-Max, GPT-6.2 Astra and Sol, Gemini 4 Neon)
remain unmerged and also use Iterations #44 and #45. Whether the owner
reviews the remaining ratings is pending.

---

## Iteration #47

**Observation**
On 2026-11-23 Anthropic deprecated Claude Opus 4.5 and set a retirement
date of 22 January 2027 on the Claude API, with `claude-opus-5-5` as the
replacement (https://platform.claude.com/docs/en/about-claude/model-deprecations,
checked 2026-11-24). The same page says those dates apply to
Anthropic-operated platforms, including Microsoft Foundry, and that
partner-operated platforms (Amazon Bedrock and Google-managed Claude on
Google Cloud) set their own schedules.

The cloud pages do not agree with a single date:

1. **Amazon Bedrock** (partner-operated): the model card says the model
   is in the Legacy stage in all Regions, public extended access starts
   on 23 February 2027, and end of life is 23 May 2027
   (https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-anthropic-claude-opus-4-5.html).
2. **Microsoft Foundry**: Microsoft's retirement schedule lists
   `claude-opus-4-5` version 1 (hosted on Anthropic infrastructure) as
   GA, retiring 22 February 2027, replacement `claude-opus-5-5`
   (https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirement-schedule).
   That is 31 days later than Anthropic's Foundry claim.
3. **Google Cloud / Vertex AI** (Google managed): the model page only
   says "Retirement Date: Not sooner than Nov 24, 2026", a floor rather
   than a specific date
   (https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/opus-4-5).
   The partner-models page still lists the model as available.

The schema has one `lifecycle.shutdown_date` on the model, not per
route. If that field is Anthropic's 2027-01-22, `tests/test_catalog_dates.py`
will demand the YAML and every route be removed on that day, including
the Bedrock route that AWS says stays until 23 May 2027 and the Foundry
route that Microsoft says stays until 22 February 2027. Access-route
YAML has no shutdown field, so the platform dates go in each caveat.

The same case is due first with Claude Sonnet 4.5, which retires on the
Claude API, Microsoft Foundry and Vertex AI on 2026-11-30 while Amazon
Bedrock's model card (read 2026-11-24) puts its end of life on 2027-04-08
(2027-04-27 in AWS GovCloud (US)). The dataset's Sonnet 4.5 routes record
none of this. Two independent instances of the same friction: the owner
decides what to do with a route that outlives its model's shutdown date,
and a change to `SCHEMA.md` or to the removal rule of Iteration #28 would
be a proposal to the owner, not an edit made here.

**Current decision**
No schema change. The model entry follows the same pattern as Claude
Sonnet 4.5 (Iteration #28): `status: deprecated`, `shutdown_date:
"2027-01-22"`, `replacement: claude-opus-5-5`, from Anthropic's
deprecations page. The Bedrock caveat records AWS's 23 May 2027 EOL;
the Foundry caveat records Microsoft's 22 February 2027 date, because a
cloud route comes from that cloud's own docs; the Vertex caveat records
only the published floor, with no invented date. What to do on 22
January 2027 with the still-live cloud routes is left to the owner, and
it comes due first on 2026-11-30 with Sonnet 4.5 (above).

**Status**
Opus 4.5 marked deprecated on `bot/catalog-2026-11-24`. No PR opened
(the owner will review with Claude first). On the bot's branch pytest
gave 6 failed, 359 passed: the failing tests pin the deprecated set, the
retiring radar, the "10 models deprecated" copy and two qualifying counts
(35 becomes 34), and were not edited, per section 6 of `CATALOG_BOT.md`.

**Update 2026-11-24:** applied to `main` by hand, not merged (the branch
commit's title says DO NOT MERGE). The dataset, route and model-doc edits
are the bot's, as it wrote them; this iteration's note on later cloud
dates was corrected with the Sonnet 4.5 case above. Six tests were
re-derived from engine runs: the deprecated set (11
models with this one), the retiring list (Opus 4.5 sorts between GPT-4o
and Mistral Large 3, 100 days from the pinned date), the "11 models
deprecated" copy, and 34 qualifying instead of 35 at a high budget (30
outranked, ranks 5 to 34). No winner changed and no assertion was
weakened. 365 pass.

## Iteration #48

**Observation**
Claude Sonnet 4.5 reached its shutdown date, the first model to do so
since the `lifecycle` block exists (Iteration #28). Anthropic's
deprecations page, read as raw HTML on 2026-11-29
(https://platform.claude.com/docs/en/about-claude/model-deprecations),
still gives November 30, 2026 as the retirement of
`claude-sonnet-4-5-20250929` on the Claude API, including the dateless
`claude-sonnet-4-5`, with `claude-sonnet-5-5` as the replacement.

Iteration #47 left one question open for the owner: what to do with a
route whose platform keeps the model after the model's
`shutdown_date`. Two independent cases: Sonnet 4.5 on Amazon Bedrock
(end of life 2027-04-08, 2027-04-27 in AWS GovCloud (US), model card
read 2026-11-24) and Claude Opus 4.5 on Bedrock (2027-05-23) and
Microsoft Foundry (2027-02-22) after Anthropic's 2027-01-22. That met
the two-to-three-case threshold for proposing a schema change.

**Current decision**
Owner decision (2026-11-29): Iteration #28 applies as written. On
`shutdown_date` the YAML and every one of its access routes leave the
dataset, including a cloud route whose platform still serves the model.
No change to `SCHEMA.md` and no route-level shutdown field. The reason:
a `deprecated` model is a hard filter in the evaluator, so a route that
outlives the API date could never reach a recommendation; keeping it
would only keep the model in the exclusions, the comparator and the
catalog notices. A platform's later date goes in `Docs/models/{id}.md`,
which stays as the model's history (`CATALOG_BOT.md`, section 4). Claude
Opus 4.5 follows the same rule on 2027-01-22.

Removed: `dataset/models/claude-sonnet-4-5.yaml` and its four routes
(direct API, Amazon Bedrock, Google Cloud Vertex AI, Microsoft Foundry).
`Docs/models/claude-sonnet-4-5.md` gets a dated note with the Bedrock
date and a pointer to the last commit that held the entry.

**Status**
Closed. 49 models (10 deprecated, 1 restricted, 38 active), 117 routes,
11 plans. Tests re-derived from engine runs: model count 50 to 49, route
count 121 to 117, models with a direct-API route 50 to 49, the
deprecated set, the retiring list (`gemini-2.5-flash` leads at 48 days
from the pinned date, replacement Gemini 3.5 Flash-Lite), the "10
models deprecated" copy and the Korean cost-first excluded set; the
result-page successor check now uses `mistral-large-3` (2027-04-30, the
latest dated shutdown), so it outlives the next removals. One
parametrized loader case went with the model. A sweep of 432 engine
contexts (four budgets, one or two priorities, `en`, `ko` and `es`) with
and without the entry gave the same winner, alternatives, also-strong
options and qualifying set in every one. 364 pass.

## Iteration #49

**Observation**
The catalog bot pushed `bot/catalog-2026-12-01` (six commits from
2026-12-01 to 2026-12-04, based on `33bb978`, no pull request, every
title marked "DO NOT MERGE (bot)", 35 tests red at its tip). It filed all
of them under an "Iteration #48", which `main` already uses for Claude
Sonnet 4.5, and its second commit repeats that removal. What it records:

1. **Dates reached on 2026-11-30 / 2026-12-01.** Gemini 2.5 Pro and 2.5
   Flash shut down on 2026-12-01; Google now routes their requests to
   `gemini-3.8-flash` and `gemini-3.5-flash-lite`. The introductory prices
   of Gemini 4 Argon and Carbon ($2/$10) and the promotion of GPT-5.6 Sol
   ($4/$20) ended on 2026-11-30.
2. **OpenAI's successors for the GPT-5 snapshots** (shutdown 2026-12-11)
   changed: `gpt-6.2-sol` for `gpt-5`, `gpt-6.1-terra` for `gpt-5-mini`,
   `gpt-6-luna` for `gpt-5-nano`.
3. **Antigravity plans:** Carbon gains Google AI Pro, Hydrogen is on every
   plan (the free plan and Google AI Plus included) and Argon is on
   Gemini Enterprise only.
4. **Gemini 4 Argon deprecated** on 2026-12-01: from 2026-12-15 it leaves
   the AI Studio picker and API requests to it route to `gemini-4-carbon`
   at Carbon's price. Google's plan pages no longer name it in the Gemini
   app.
5. **Qwen4-35B-A3B**, a new Model Studio entry with the bot's own ratings.

Re-read by the reviewer on 2026-12-06: Google's pricing page (raw HTML:
Argon and Carbon $4.00 / $20.00, Paid Tier, Standard) and deprecations
page (Argon "Effective December 15, 2026", replacement `gemini-4-carbon`;
`gemini-2.5-pro` and `gemini-2.5-flash` shutdown December 1, 2026);
OpenAI's pricing page (raw HTML, `gpt-5.6-sol` $5 / $0.50 cached / $30)
and deprecations page (the three successors above); Antigravity's models
page rendered in a browser in English (Carbon "❌ ✅† ✅ ✅", Hydrogen
"✅ ✅ ✅ ✅", Argon "❌ ❌ ❌ ✅" for Free & Plus, Pro, Ultra, Enterprise);
the Google AI Pro help page (raw HTML: "Gemini app with Gemini 4 Neon and
Veo", no Argon); and Alibaba's Qwen4-35B-A3B page (raw HTML: 1,000,000
context, 128K / 256K output, $0.06 / $0.36 International). Not re-read:
the Gemini app model list and the Google AI Ultra help page, Google
Cloud's Agent Platform pages, and the Gemini 2.5 model pages.

The Hydrogen row also settles the open question of Iteration #46: on
2026-11-20 the table showed "❌" on Free & Plus and a non-trial footnote on
Pro; by 2026-12-03 it showed "✅" in all four columns. The page changed.

**Current decision**
Points 1 to 4 are applied by hand on `main`, not merged, as with the
branches of 2026-11-13 and 2026-11-24: the dataset, route and model-doc
files are the bot's as written (one sentence added to the Hydrogen note
on the page change), and this iteration replaces the branch's. Gemini
2.5 Pro and Flash leave with their API routes; their notes stay (Iteration
#28). Argon is `deprecated`, `shutdown_date: "2026-12-15"`, `replacement:
gemini-4-carbon`, the same reading of a routed shutdown as Gemini 2.5
(Iteration #41); its Antigravity route goes because Enterprise is not a
plan in the catalog, and its Gemini app route because no Google page
names it there. `gpt-5` has `replacement: null`, since `gpt-6-2-sol` is
not in the dataset (`SCHEMA.md`); it is on `bot/catalog-2026-11-16`,
still unapplied.

Point 5 is not applied: the editorial ratings (reasoning, coding and
instruction following `high`, creative writing `medium`) wait for the
owner, and so does `license: open-source`, which the bot took from
Alibaba's "open-source version" wording; no license is named on the
pages read, and the catalog's other open models are `open-weights`.

**Status**
Closed for points 1 to 4. 47 models (9 deprecated, 1 restricted, 37
active), 113 routes, 11 plans. 30 failing tests re-derived from engine
and app runs; none was weakened. Counts: 47 models, 113 routes, 47 with a
direct-API route. The Korean cost-first exclusions lose the two Gemini
2.5 entries. At a high budget 32 models qualify instead of 34 (GPT-5.6
Sol back over the band at $35 blended, Argon deprecated), the reasoning
"also strong" group is 13 instead of 15, and the what-if headline says
32. The deprecated set swaps the two Gemini 2.5 entries for Argon (9
deprecated models on the result page). Where Argon stood in as a new
model on an introductory price (badges, ticker, compare header, Released
and Price change rows, monthly amount) the tests use Muse Wonder
(released 2026-10-12) and Gemini 3.8 Flash (introductory price through
2026-12-31, which will move them again on 2027-01-01); the plan and
access-row checks use Hydrogen, whose app and Antigravity routes share
the same plans. A sweep of 432 contexts against `main` before this
change: 16 winners change, all from `gpt-5-6-sol` to `gpt-6-1-sol` under
a high budget; GPT-5.6 Sol keeps its 12 wins under a very high budget. 362
pass on 3.11 and 3.13.

## Iteration #50

**Observation**
Bot branches stopped opening pull requests on 2026-11-12, and since then
the daily review has not seen them. Branches from the same base (the 12,
13 and 16 of November) each added a `Docs/CHANGELOG.md` entry and an
iteration to this file numbered from the base they were cut from, so none
could merge after another: every one conflicted in those two files and in
the two count tests, and every review started by re-numbering. On
2026-12-09 `origin` held 14 `bot/*` branches: seven already contained in
`main` (no commits ahead of it), and seven with commits `main` does not
have, applied by hand, left unapplied on purpose, or still waiting.

**Current decision**
The owner and the bot's own account of the problem agreed on three
changes, all in `Docs/CATALOG_BOT.md`, which the bot reads from `main`:
the bot stops editing `Docs/CHANGELOG.md` and this file (the person
applying a branch writes both, with the correct number, in the commit that
applies it); it delivers one findings file per branch in
`Docs/catalog-findings/`, with the source and the provider's exact words
for each change and also what it left out and what needs the owner; and
only one bot branch lives at a time, a new one cut from `main` after the
previous is applied. The count edits in the two loader tests stay with the
bot. No schema, engine or dataset change. `deploy/update.sh` was added in
the same change so that applying a branch ends in one command on the host,
with a rollback if the site does not answer.

**Status**
Open until the first branch with the new format arrives. `bot/catalog-2026-12-01`
(Qwen4-35B-A3B and Muse Ember 1.1, not applied yet) predates it and is
applied as it comes. Deleting the old remote branches is the owner's; they
are listed in the phase handoff, not touched here.

## Iteration #51

**Observation**
The last two commits of `bot/catalog-2026-12-01` admit Qwen4-35B-A3B
(2026-12-04) and Muse Ember 1.1 (2026-12-09). The rest of that branch was
already on `main` (Iterations #48 and #49). Both entries' objective values
match the providers' own pages, re-read in the browser pane on 2026-12-09
(Alibaba Model Studio: model page and model-release notes; Meta Model API:
Muse Ember and pricing pages). Three points were the owner's: the license of
Qwen4-35B-A3B, its ratings, and Muse Ember 1.1's ratings.

Applying Muse Ember 1.1 exposed a latent bug, not a data problem: a model
priced at $0 (free launch window, until 2026-12-15) made the result page
return HTTP 500 when a monthly budget in dollars was typed, because
`estimated_input_capacity` and `estimated_output_capacity` divided the
budget by the price. The comparison page and `price_ratio` already treated
a $0 price as "nothing to state"; the result, savings and plans code did not.
No catalog entry had been free before.

**Current decision**
- Qwen4-35B-A3B: `license: open-weights`, the catalog's value for its other
  open models (DeepSeek, Mistral). The bot's `open-source` came from
  Alibaba's wording; no page names a license. Ratings as proposed (high,
  high, medium, high), equal to `qwen3.8-flash`. No self-hosted route, per
  `CATALOG_BOT.md`'s open-weights item.
- Muse Ember 1.1: all four ratings stay at Muse Ember 1.0's `medium`. Meta
  says 1.1 improves agentic tasks, coding subtasks and document and image
  understanding, but calls Muse Ember "the efficient execution model" and
  sends hard single-shot coding to Muse Spark. At `high` it would tie
  `muse-spark-1.3` on reasoning and coding at a fraction of its price. The
  price is stored as the current one, $0.00 with `effective_until:
  "2026-12-15"` and `reverts_to` $0.07 / $0.35, as for the Gemini
  introductory prices.
- The capacity functions return `None` for a $0 price; every caller handles it
  (result page hides the capacity block, the savings figure leaves the cheaper
  model's capacity out, the plans page prints "No per-token charge listed" as
  the comparison page does).
- 18 failing tests re-derived from engine and app runs; none was weakened.
  Counts: 49 models (39 active, 9 deprecated, 1 restricted), 115 routes, 49
  with a direct-API route, 11 plans. The winner changes in 255 of 1,872
  contexts (every language, budget band, one or two priorities); 190 once Muse
  Ember 1.1's price reverts. Tests that name a cost-first winner now name
  `muse-ember-1.1` and flip back to `qwen3.7-flash` on 2026-12-16:
  `test_evaluator_scoring.py::test_cost_priority_picks_the_cheapest_qualifying_model`,
  `test_explainer_reasons.py::test_cost_priority_explains_the_cheapest_model_and_its_weaknesses`,
  and in `test_explainer_alternatives_outranked.py` the standout-reasons,
  total-qualifying and outranked tests, plus the promos list in
  `test_catalog_notices.py`. The web and what-if tests (share link, tie-break
  sentence, price multiple, headlines, neighbors) run in Japanese, where Muse
  Ember is not offered, so they do not depend on that date.

**Status**
Closed for the two models. On 2026-12-16 `test_catalog_dates.py` fails for
`muse-ember-1.1`: set `cost.*` to `cost.reverts_to`, drop `effective_until` and
`reverts_to`, and re-derive the tests named above. Not tried: Python 3.11
(the environment's `python` has FastAPI below the `pyproject` floor).

## Iteration #52

**Observation**
OpenAI shuts down `gpt-5`, `gpt-5-mini` and `gpt-5-nano` (and their
dated snapshots `-2025-08-07`) on 2026-12-11. Its deprecations page,
read as raw HTML on 2026-12-06
(https://developers.openai.com/api/docs/deprecations), lists all three
as Deprecated with that shutdown date; the replacements it names
(`gpt-6.2-sol`, `gpt-6.1-terra`, `gpt-6-luna`) are those recorded in
Iteration #49. No other entry names any of the three as its
`replacement`, so the loader keeps passing without them.

Removing them broke 18 test functions, almost all because the
comparator's tests used `gpt-5-nano` as their example of a deprecated
model with a successor, and other tests used `gpt-5-mini` or `gpt-5` as
a convenient real model.

**Current decision**
Iteration #28 as written: on 2026-12-11 the three YAML files and their
three direct-API routes leave the dataset, and their model notes stay
with a dated line. The comparator's deprecated-model example moves to
`mistral-large-3` (shutdown 2027-04-30, replacement `mistral-large-4`),
the latest dated shutdown in the catalog, so those checks outlive the
next removals (Argon on 2026-12-15, GPT-4o on 2027-01-14, Opus 4.5 on
2027-01-22). The examples that were only a convenient real model move to
active ones: `gpt-6-1-terra` for the advisor's empty-state check and for
the claim that a newer, cheaper model dominates `gpt-4o` (it matches or
beats it on all four quality dimensions at less than half the blended
price, which `gpt-6-luna` does not, being `low` on creative writing).

Prepared on 2026-12-06 on branch `catalog/retire-gpt-5-2026-12-11`, to be
landed on `main` on the shutdown date: before that, the models are still
served.

**Status**
Closed on the branch. 44 models (6 deprecated, 1 restricted, 37 active),
110 routes, 11 plans. Tests re-derived from engine and app runs: counts
(44 models, 110 routes, 44 with a direct-API route), the deprecated set,
the Korean cost-first exclusions, the retiring list (`gemini-4-argon`
leads at 62 days from the pinned date), the "6 models deprecated" copy,
the graph's dated mark, and the comparator checks above. Three
parametrized loader cases went with the models. A sweep of 432 engine
contexts against `main` gave the same winner and alternatives in every
one: the three were deprecated, so they never qualified. 359 pass.

Landed on the branch on 2026-12-11 by merging `main` (Iterations #50 and
#51, the shutdown notice and the header logo); this iteration was
renumbered from #50 to #52. The deprecations page, checked again that
day, had the same dates and replacements. Counts are now 46 models (39
active, 6 deprecated, 1 restricted) and 112 routes, replacing the 44 and
110 above. The sweep was run again against `main`: 1,872 contexts, no
difference. The shutdown notice's tests used the three models as their
examples: they now pin 2026-12-23 (`gpt-4o`, `claude-opus-4-5`). Two
cases no longer occur in the real catalog and are set up in the test: a
dated shutdown with no successor (`gpt-4o` with its `replacement`
cleared) and more than three shutdowns inside the horizon (the horizon
widened to 145 days). 374 pass on 3.11 and 3.13.

## Iteration #53

**Observation**
`bot/catalog-2026-12-12` admits GPT-6.3 Astra, released 2026-12-11. It is
the first bot branch in the format of Iteration #50: dataset files, model
note, count edits and one findings file, with `CHANGELOG.md` and this file
untouched. Its objective values match OpenAI's model, pricing, changelog
and deprecations pages and ChatGPT's plan table, read again on 2026-12-12.
It arrived with two tests red, both lists of excluded models that the new
entry joins.

**Current decision**
Applied by hand onto `main`. The owner accepted the bot's ratings, equal to
`gpt-6-astra`'s. The two expected sets gained `gpt-6-3-astra`; no assertion
was loosened. 47 models, 114 routes, 47 with a direct-API route. Over 1,872
contexts no winner changes; the new entry is among the alternatives in 60.
GPT-6 Astra is not deprecated by OpenAI and stays.

**Status**
Closed. The new hand-off format worked on its first branch, which closes
the open point of Iteration #50.

## Iteration #54

**Observation**
`gemini-4-argon` reached its shutdown date, 2026-12-15. Bot PR #12
(`bot/catalog-2026-12-15`, commit `28a921a`) removes it with its two routes.
Google's deprecations page, read on 2026-12-15, matches. The removal turned
21 tests red, all using Argon as their example, 14 of them in the comparator.

**Current decision**
Applied by hand onto `main`. The comparator's examples move to
`gemini-4-carbon` (same price and limits, active). The notices' dated shutdown
moves to `gpt-4o`, and a made-up model keeps the "deprecated while still
recent" case, which no real model shows any more. The banner test widens its
horizon from 145 to 150 days, so the fourth shutdown is
`gemini-3.1-flash-lite`. `google-ai-plus.yaml` drops its Argon exclusion and
the comment that sourced it.

**Status**
Closed. 46 models, 112 routes, 11 plans. A 1,872-context sweep against the
previous dataset gives the same winner and alternatives in every one. 373
tests pass and one fails: the date alarm for `muse-ember-1.1`, whose
introductory price ended on 2026-12-15. That change is the same PR's second
commit (`8bf0896`) and waits for the owner.

## Iteration #55

**Observation**
Muse Ember 1.1's free launch period ended on 2026-12-15. Bot PR #12's second
commit (`8bf0896`) sets the price Meta announced, $0.07 / $0.35, and the new
rate limits. Both match Meta's pricing and rate-limits page, read on
2026-12-16. Five tests named the model as the cheapest or as a promotion.

**Current decision**
Applied by hand onto `main`. `effective_until` and `reverts_to` leave the
entry. The expected winners return to `qwen3.7-flash`, as the tests' own notes
of 2026-12-09 predicted. The "unmatched winner" page test moves to creative
writing then reasoning at a medium budget: Muse Ember 1.1's price now ties it
with `gpt-6-luna` in the old context, and the new one does not depend on
price. The model page's cost table, which the bot left at $0, is updated.

**Status**
Closed. 46 models, 112 routes. Over 1,872 contexts the winner changes in 60
and only the alternatives in 36. 374 pass, and the date alarm is green again,
which closes the point left open in Iteration #54.

## Iteration #56

**Observation**
GPT-6.2 Sol, Qwen4-Max and Gemini 4 Neon had waited on
`bot/catalog-2026-11-16` since November; the owner decided on 2026-12-09 to
admit them after the GPT-5 removal. The branch predates the findings-file
format. Re-reading ChatGPT's plan table for GPT-6.2 Sol also showed GPT-6.1
Terra on the Free plan, while the entry said there was no free access: the
page had returned HTTP 403 when Terra was admitted.

**Current decision**
Applied by hand onto `main`, with every objective value re-read on
2026-12-16. The owner set GPT-6.2 Sol's `instruction_following` to
`very_high`, equal to `gpt-6-1-sol`; the other ratings are the bot's. GPT-6.2
Sol gains a ChatGPT route the branch did not have. `gpt-6-1-terra` becomes
`has_free_access: true`, the reading of Iteration #32, and gains its ChatGPT
route.

With equal ratings, price and limits, `gpt-6-1-sol` and `gpt-6-2-sol` tie in
every context both are offered in, and dataset order puts 6.1 first. The
engine has no attribute for "newer", so the model OpenAI now recommends is an
alternative and never the winner. Likewise `gemini-4-neon` is never
recommended: `gemini-4-hydrogen` has the same ratings at half the price, and
speed has no attribute. Neither is worked around here.

**Status**
Closed. 49 models, 121 routes. Over 1,872 contexts the winner changes in 6
(`qwen3.8-max` to `qwen4-max`). Eight tests with counts or full sets were
re-derived. 377 pass.

## Iteration #57

**Observation**
Bot PR #13 (`bot/catalog-2026-12-17`) carries three runs: two route caveats
on 2026-12-17, findings only on 2026-12-21, and Claude Opus 5.6 and Claude
Sonnet 5.6 on 2026-12-22. The new models match their 5.5 predecessors field
for field except identity and release date, and Anthropic keeps the 5.5
models active at the same prices.

**Current decision**
Applied by hand onto `main`; the owner accepted the bot's ratings, equal to
5.5's. Five tests that count qualifying or also-strong models were
re-derived.

Over 1,872 contexts no winner changes. In every one the 5.6 model ties with
its 5.5 predecessor and dataset order puts 5.5 first, so the model Anthropic
now leads with is never recommended. This is the third case of the same
friction after `gpt-6-2-sol` against `gpt-6-1-sol` (Iteration #56): the
engine has no attribute that prefers the newer of two otherwise equal
models. Raised with the owner; nothing in `decision/` is changed here.

**Status**
Closed. 51 models, 130 routes. 379 pass. Open: the tie between same-priced
successors, Gemini Helium, Mistral 5 Flash and Nano.

## Iteration #58

**Observation**
Iteration #27 left exact ties to dataset order (owner decisions of 2026-10-14
and 2026-10-19). Iterations #56 and #57 then gave three cases where a
successor kept at its predecessor's price and ratings could never win
(`gpt-6-2-sol`, `claude-sonnet-5-6`, `claude-opus-5-6`). Measured on
2026-12-22 over 1,836 contexts (every language, budget band and one or two
priorities): 1,029 (56%) end in an exact tie at the top, with a median of
five tied models and up to 25, so file order was choosing most winners.

**Current decision**
Owner decision of 2026-12-22, from three measured options: equal scores are
ordered by `cost.blended`, lowest first, then by `lifecycle.release_date`,
newest first, then dataset order (`_rank` in `decision/evaluator/evaluator.py`).
Both are attributes, so no name enters the engine. Scores are rounded to nine
decimals before comparing, so two models with the same ratings never split on
floating-point noise. Rejected: newest first alone (904 winners change and the
last launch wins whatever its price) and newest first only at an equal price
(365 change, and file order still decides most ties).

The result card's wording changed to say how ties are ordered. Fifteen tests
that named a winner decided by file order were re-derived from engine runs;
two new tests pin the rule.

**Status**
Closed. The winner changes in 815 contexts and only the alternatives in 475
more. 13 models win somewhere, down from 22. `claude-opus-5-6` still never
wins: `claude-sonnet-5-6` has its ratings at half the price, which is the
ratings' doing, not the tie-break's. Also noted in the same review and left
for the owner: `language_quality` never enters the ranking (in 34 exact ties
another tied model has a better rating in the chosen language), and the
four-level scale still saturates at `very_high` (Iteration #27).

## Iteration #59

**Observation**
OpenAI retired GPT-5.6 Sol and Terra in ChatGPT and Codex on 2026-12-23,
while the plan comparison table on `chatgpt.com/pricing`, the source of their
ChatGPT routes, still listed both on Plus and Pro on 2026-12-25. A route can
end before the plan table changes.

**Current decision**
The owner chose the release notes. The two ChatGPT route files are deleted,
as for `gemini-4-argon`'s app routes (Iteration #49): the schema has no
retired state for a route. Both models keep their API routes and stay
`active`. The Codex successors are not written as `lifecycle.replacement`,
which is for a model's shutdown.

**Status**
Closed. 51 models, 128 routes. No result changes over 1,836 contexts.
381 pass.
