# Findings — bot/catalog-2026-12-25

Run: 2026-12-25 13:06 (UTC-3) · base: `main` at e4d7885
Files in this branch:
- `dataset/access_routes/openai/gpt-5-6-sol-chatgpt-subscription.yaml` (removed)
- `dataset/access_routes/openai/gpt-5-6-terra-chatgpt-subscription.yaml` (removed)
- `Docs/models/gpt-5-6-sol.md` (dated note under Access; the rest untouched)
- `Docs/models/gpt-5-6-terra.md` (dated note under Access; the rest untouched)
- `tests/test_access_loader.py` (route count 130 → 128)
- `Docs/catalog-findings/bot-catalog-2026-12-25.md` (new, this file)

The owner asked for this change on 2026-12-25 ("Mándale"), after the
2026-12-25 morning report offered to follow the release notes of
2026-12-23 or wait for the plan table on `chatgpt.com/pricing`.

## Objective changes
| Entry | Field | `main` → new | Source URL | Exact words on the page |
|---|---|---|---|---|
| route `gpt-5-6-sol-chatgpt-subscription` | route file | present (`evidence.status: confirmed`, `source_url: https://chatgpt.com/pricing/`, `consulted_at: "2026-10-14"`, plans chatgpt-plus, chatgpt-pro-100, chatgpt-pro-200, chatgpt-pro-500) → removed | https://help.openai.com/en/articles/9624314-model-release-notes | December 23, 2026, "Retiring GPT-5.6 Sol and Terra in ChatGPT and Codex": "We’ve retired GPT-5.6 Sol in Chat and GPT-5.6 Sol and Terra in Work for eligible paid users." · "If you’re signed in with ChatGPT and have access to a supported replacement, Codex switches models when you send your next message in an affected thread." |
| route `gpt-5-6-terra-chatgpt-subscription` | route file | present (`evidence.status: confirmed`, `source_url: https://chatgpt.com/pricing/`, `consulted_at: "2026-10-14"`, plans chatgpt-plus, chatgpt-pro-100, chatgpt-pro-200, chatgpt-pro-500) → removed | https://help.openai.com/en/articles/9624314-model-release-notes | same entry: "We’ve retired GPT-5.6 Sol in Chat and GPT-5.6 Sol and Terra in Work for eligible paid users." The release notes of October 26, 2026 (GPT-6.1 Terra) say "In ChatGPT, Terra is available in Work and Codex, not Chat.", which suggests the Terra tier is not offered in Chat, but that sentence is about GPT-6.1 Terra. |
| route `gpt-5-6-sol-chatgpt-subscription`, route `gpt-5-6-terra-chatgpt-subscription` | Codex side of the same ChatGPT sign-in | (routes present) → removed with the routes above | https://developers.openai.com/codex/changelog | 2026-12-02, "Retiring GPT-5.6 Sol and Terra in Codex": "On December 2, 2026, Codex removed GPT-5.6 Sol and GPT-5.6 Terra from the model picker for most users." · "You can keep working in your existing threads. Starting December 23, Codex will automatically switch models the next time you send a message in an affected thread." · "GPT-5.6 Sol → GPT-6.2 Sol" · "GPT-5.6 Terra → GPT-6.1 Terra" |
| `tests/test_access_loader.py` | `len(routes)` | 130 → 128 | (count of route files) | — |

How a retired subscription route is modeled: the dataset has no retired
state for a route (all 130 routes on `main` have `evidence.status:
confirmed`, and the schema has no retirement field for routes). Earlier
cases deleted the route file: `gemini-4-argon-antigravity` (commit
0324f28, Enterprise only) and `gemini-4-argon-gemini-app` (commit
9a5aeac). The same is done here.

## Lifecycle and dated facts
| Entry | Field | `main` → new | Source URL | Exact words on the page |
|---|---|---|---|---|
| `gpt-5-6-sol`, `gpt-5-6-terra` | `lifecycle` | unchanged (`active`, `shutdown_date: null`, `replacement: null`) | https://help.openai.com/en/articles/9624314-model-release-notes | "This change doesn’t affect the OpenAI API." Both models stay, with their direct API routes. |
| retirement date | dated fact | — | https://help.openai.com/en/articles/9624314-model-release-notes | Announced November 23, 2026: "We’re targeting December 23 (starting at 10 AM PT) to retire GPT-5.6 Sol in Chat and GPT-5.6 Sol and Terra in ChatGPT Work and Codex." Done on December 23, 2026 (entry above). |

## Editorial (judgment, needs the owner's OK)
None.

## Not included, and why
- `gpt-5-6-luna-chatgpt-subscription` stays: "GPT-5.6 Luna remains available in Work and Codex." (release notes, December 23, 2026).
- Direct API routes of `gpt-5-6-sol` and `gpt-5-6-terra` stay: "This change doesn’t affect the OpenAI API."
- Exceptions not modeled: "Daybreak Blue users and workspaces keep their existing access to GPT-5.6 Sol and GPT-5.6 Terra. Workspaces with UAE inference residency keep GPT-5.6 Terra for now." Neither Daybreak Blue nor a UAE-residency workspace is a plan in `dataset/subscriptions/`, so no route is kept for them; both are recorded in the model notes.
- Codex replacements (GPT-5.6 Sol → GPT-6.2 Sol, GPT-5.6 Terra → GPT-6.1 Terra) are not written as `lifecycle.replacement`: that field is for a model's shutdown, and both models stay active on the API.
- `Docs/access-guides/openai.md` (`openai#chatgpt-subscription`) names no model, so it is unchanged.
- The model YAMLs of `gpt-5-6-sol` and `gpt-5-6-terra` do not mention ChatGPT, so they are unchanged.

## Owner decision needed
- Contradiction, re-read 2026-12-25 13:05 (UTC-3): the plan comparison table on https://chatgpt.com/pricing still lists GPT-5.6 Sol and GPT-5.6 Terra with a checkmark ("Yes") on Plus and "Unlimited*" on Pro, and "Flexible**" on Business and Enterprise. That table is the source the two routes were built on (consulted 2026-10-14). The release notes of 2026-12-23 say the retirement happened. This branch follows the release notes, as the owner asked; if the owner prefers the plan table, restore the two route files and the count of 130.

## Already on main / already reviewed
- None. `Docs/CATALOG_NEWS_LOG.md` has no row about the GPT-5.6 Sol/Terra retirement in ChatGPT.

## Tests
`381 passed, 6 warnings in 6.70s` (the 6 warnings are the usual upcoming-date warnings from `tests/test_catalog_dates.py`). Baseline on `main` e4d7885 before the change: `381 passed, 6 warnings`. Only the route count in `tests/test_access_loader.py` changed; no ranking, explainer or web test failed.

## Suggested wording (optional)
Changelog: "catalog(2026-12-25): remove the ChatGPT subscription routes of GPT-5.6 Sol and GPT-5.6 Terra, retired in ChatGPT Chat, Work and Codex on 2026-12-23; both models stay active on the API. The plan table on chatgpt.com/pricing still lists both on Plus and Pro (read 2026-12-25)."
Observation: a subscription route can end while the provider's plan table still lists the model; the release notes carried the retirement two days before the table changed.
