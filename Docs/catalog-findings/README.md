# catalog-findings — what the catalog bot found, one file per branch

The catalog bot (`Docs/CATALOG_BOT.md`) writes one file here per live
branch, named after the branch: `bot-catalog-YYYY-MM-DD.md`. It is the
whole hand-off to the person applying the branch, so it carries
everything a pull request description would, and it survives when no PR
is opened.

Why it exists: until 2026-12-09 every bot branch also edited
`Docs/CHANGELOG.md` and `Docs/IMPLEMENTATION_NOTES.md` with iteration
numbers that no longer matched `main`, so sibling branches always
conflicted in those two files. The bot now touches neither. The person
who applies a branch writes the changelog entry and the iteration, with
the right number, in the same commit that applies it.

These files are working papers. Once the branch is applied (or dropped),
the file may be deleted; the record that matters is the changelog, the
iteration, `Docs/models/{id}.md` and `Docs/CATALOG_NEWS_LOG.md`.

## Format

Keep these headings, in this order. A section with nothing in it says
"None."

```markdown
# Findings — bot/catalog-YYYY-MM-DD

Run: YYYY-MM-DD HH:MM (UTC-3) · base: `main` at <short sha>
Files in this branch: <one path per line>

## Objective changes
| Entry | Field | `main` → new | Source URL | Exact words on the page |
|---|---|---|---|---|

## Lifecycle and dated facts
Same table: status, release/shutdown date, replacement, promo end.

## Editorial (judgment, needs the owner's OK)
| Entry | Field | Proposed | Reasoning | Compared with its predecessor |
|---|---|---|---|---|

## Not included, and why
## Owner decision needed
## Already on main / already reviewed
(one line each, with the log row or the file that holds it)

## Tests
The `pytest` summary line, and each failing test with its assertion
message when the title says `[tests red]`.

## Suggested wording (optional)
A changelog line and, if something was learned, an observation for the
iterations log. The person applying the branch may reword or drop them.
```

Rules that follow from the contract: sources are the provider's own
pages only; a quoted sentence is copied, never paraphrased; nothing is
filled in with a guess.
