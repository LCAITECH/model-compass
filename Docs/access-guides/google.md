# Access guide — Google

Curated pointer, not a step-by-step tutorial: it says what you need
and where to start, and links to the official documentation for the
steps, which would go stale every time a provider redesigns its
console. Model Compass does not replace that documentation (`VISION.md`).

## `google#direct-api`

Requires a Google Cloud project with Cloud Billing linked for paid
tiers.

1. Create/use a Google Cloud project.
2. Link a Cloud Billing account (a small prepay may be required).
3. Generate an API key via Google AI Studio or the Cloud Console.
4. Follow the official docs for your first call: [Gemini API docs](https://aistudio.google.com/docs?hl=es-419).

Source: [Billing](https://aistudio.google.com/docs/billing?hl=es-419), consulted 2026-08-11.

## `google#gemini-app`

The Gemini app (web and mobile) under a Google AI plan. Usage draws from
the app quota, which Google does not publish in tokens; Ultra 5x and
Ultra 20x give 5x or 20x the AI Pro quota.

1. Subscribe to Google AI Pro or one of the two Ultra tiers (Google One),
   at [Google AI plans](https://one.google.com/intl/en_us/about/google-ai-plans/).
   Google AI Plus (US $4.99 a month) also includes the Gemini app, with
   Gemini 3.6 Flash and Gemini 4 Hydrogen but not Gemini 4 Neon.
   Official Gemini Apps model lists (read 2026-12-16) name Hydrogen and
   Neon on Google AI Pro, and Hydrogen, Neon and Carbon on Ultra.
   Gemini 4 Carbon is on the Ultra tiers only, "in select countries".
   Google AI Pro and Ultra include everything in Plus, so they include
   Gemini 4 Hydrogen as well.
2. Open the Gemini app with that account and pick the model.
3. The app quota is not usable through the Gemini API; API use is billed
   separately (see `google#direct-api`), although the plans include
   Google Cloud credits that apply to it.

Sources: [Google AI Pro](https://support.google.com/googleone/answer/14534406?hl=en) and [Google AI plans](https://one.google.com/intl/en_us/about/google-ai-plans/), consulted 2026-10-14, Pro page re-read 2026-12-03; Google AI Plus from the same plans page and [Google AI Plus](https://support.google.com/googleone/answer/16548195), consulted 2026-10-22; Gemini 4 Carbon from the same plans page, consulted 2026-11-10; Gemini 4 Hydrogen from the same plans page, consulted 2026-11-13 and 2026-11-20; current Gemini app model list from [About Gemini models](https://support.google.com/gemini/answer/18648722) and [Google AI Ultra](https://support.google.com/googleone/answer/16286513), consulted 2026-12-03, the first one again 2026-12-16.

## `google#ai-studio`

Currently listed as a Google AI Pro/Ultra benefit.

1. Subscribe to Google AI Pro or one of the two Ultra tiers (Google One). Ultra has the highest limits for the newest models; the free plan does not include them. Gemini 4 Carbon needs an Ultra plan in AI Studio; it is not on the Free or AI Pro plans. Gemini 4 Neon is available on AI Pro and Ultra. Since 2026-12-17 the plans page requires a paid AI Pro or AI Ultra subscription (or a paid API key) for Neon in AI Studio: free trials and promotional or partner-bundled AI Pro offers get Gemini 4 Hydrogen and standard AI Studio models instead. Gemini 4 Hydrogen is available on all plans in AI Studio, including the Free plan.
2. Open Google AI Studio with that account.
3. If you link a paid API key inside AI Studio, its usage is billed
   separately as API usage.
4. The plan's AI Studio quota covers the AI Studio web interface only.
   AI Pro and Ultra do include monthly Google Cloud credits (USD 10 on
   Pro, 40 on Ultra 5x, 100 on Ultra 20x, through the Google Developer
   Program) that apply to Cloud services, including the Gemini API.

Sources: [Google One restrictions](https://support.google.com/googleone/answer/16105039?hl=en-en), consulted 2026-08-11; [Google AI plans and the Gemini API](https://aistudio.google.com/docs/google-ai-plans), consulted 2026-10-17; the Carbon requirement from the same page, consulted 2026-11-10; Gemini 4 Hydrogen from the same page, consulted 2026-11-13 and 2026-11-20; Gemini 4 Neon from the same page, consulted 2026-12-16. Trial and promotional-plan restriction for Neon re-read on the same page, 2026-12-17.

## `google#antigravity`

Google Antigravity, Google's agentic development platform (app, CLI, IDE
and IDE extensions), signed in with a Google AI plan. Which models you
can pick depends on the plan; usage draws from a quota refreshed every
five hours and capped weekly, not published in tokens.

1. Subscribe to a Google AI plan. Which models you can pick depends on
   the plan. Gemini 4 Hydrogen is on every plan, including the free plan
   and Google AI Plus. Gemini 4 Neon and Gemini 4 Carbon are on Google AI
   Pro (a paid plan, or a trial on eligible premium devices), Google AI
   Ultra and Enterprise; not on the free plan or Google AI Plus.
2. Install Antigravity and sign in with that account
   ([Quickstart](https://antigravity.google/docs)).
3. Pick the model in the model selector.
4. On Pro and Ultra, usage beyond the quota can draw on purchased AI
   credits. Antigravity offers no bring-your-own-key option, and its quota
   is not usable through the Gemini API.

Sources: [Antigravity models](https://antigravity.google/docs/models), [Antigravity plans](https://antigravity.google/docs/plans) and [Antigravity pricing](https://antigravity.google/pricing/), consulted 2026-12-03; the models page again 2026-12-16.

## `google#gcp-vertex`

Gemini models on Google Cloud Vertex AI (Model Garden / Gemini
Enterprise Agent Platform) are billed through Google Cloud, not through
a Gemini API key.

1. Create/use a Google Cloud project with Cloud Billing enabled.
2. Call the model through the Vertex AI / Agent Platform API, using
   Google Cloud authentication (for example Application Default
   Credentials) and a supported location (`global`, `us`, or `eu`).
3. Follow the official docs for your first call: [Developer's guide to Gemini 4 Hydrogen](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/guides/gemini-4-hydrogen).

Standard Global pricing matches the Gemini API paid tier for the
models that publish both. Non-global regions, Priority, Flex and Batch
are billed at different rates. Google limits some models, such as
Gemini 4 Neon, to verified enterprise customers in select regions; the
model page says so. See [Agent Platform Pricing](https://cloud.google.com/model-garden/pricing).

Sources: [Agent Platform Pricing](https://cloud.google.com/model-garden/pricing) and [Developer's guide to Gemini 4 Hydrogen](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/guides/gemini-4-hydrogen), consulted 2026-11-16 and 2026-11-20; [Gemini 4 Neon](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-neon), consulted 2026-12-16.
