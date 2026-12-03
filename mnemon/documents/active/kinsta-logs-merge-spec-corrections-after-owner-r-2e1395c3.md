---
id: "2e1395c3-1796-4345-97d3-108144094cd8"
title: "kinsta-logs merge — spec corrections after owner review (16 criteria, Sheet contract)"
description: "Final owner corrections to specs/kinsta-performance-merge.md: A4 test replaced with a synthetic path, /zh/blog/* vs /zh/boke/ settled, stall 40–180 s confirmed, staging cache \"not tested\", 16 criteria, and the five Sheet hand-editing rules."
status: "active"
created_at: "2026-11-08T00:53:47.231Z"
updated_at: "2026-11-08T00:53:47.231Z"
content_hash: "93b814234cdfaa717208e4c187098985fae12b5efba3ed3eeae4ca7c06f6be7e"
source_paths:
  - "specs/kinsta-performance-merge.md"
  - "specs/_template.md"
  - ".agents/skills/kinsta-logs/references/site-context.md"
  - ".agents/skills/kinsta-logs/references/kinsta-history.md"
session_ids:
  - "d74262eb-29e7-46b9-9f81-450ee1cdd447"
memory_body_ids:
  []
---

# kinsta-logs performance merge — spec corrections after owner review

Follow-up to `c1a31abb-6be1-4dc9-bdd2-a1c356dbef08` (spec written, owner's four answers) and
`baef813c-5d77-4242-8287-ad0d9fddc88e` (no-inferred-paths rule, ticket inside Proposed solution).
Everything not corrected below still stands.
**Status: `specs/kinsta-performance-merge.md` updated and awaiting owner approval. No code changed yet.**

## Corrections the owner made after reading the first spec

1. **The A4 regression test was removed.** It tested `/ar/about/lika-jaiani-ar/`, a URL the owner never
   provided: "I never said this is a relevant page." The negative test now uses a synthetic unlisted
   path, so the rule is proven without asserting anything about the owner's site.
   Generalisation worth keeping: even a *negative* test may not reference owner-site paths that the
   owner did not provide or approve — the same boundary as the no-inferred-paths rule.
2. **`/zh/blog/*` is single posts; the ZH blog index is `/zh/boke/`.** The owner's original
   `/zh/blog/,` was not a typo and there is nothing to guess. The previous document's "flag for
   confirmation" is resolved.
3. **Stall duration is 40–180 s**, owner-confirmed 2026-11-08 and now the figure of record. It is still
   not independently measured: at ~450 lines/hour a 3,000-line pull covers ~6.7 h, and the API caps a
   pull at 20,000 lines (~2 days), so events from 3–5 Nov are unreachable by a fresh pull. A run that
   catches a stall records the measured duration beside the figure.
4. **Staging cache criteria are "not tested", never "failed".** Kinsta API reports
   `id_edge_cache: null` for the staging environment, so there is no edge cache to test there.
5. **Criterion count is now 16** (was 14); A15 and A16 were added for the Sheet rules below.

## Findings register: two stores, one owner per field

- **JSON** (`<site>/kinsta-logs/history/findings.json`) owns machine-produced fields: ID, description,
  evidence, impact, priority, benefit, last checked, the run that measured it.
- **The owner's Google Sheet** owns human decisions: Status, ticket text inside Proposed solution,
  owner notes. The run writes the Sheet only with `--update-sheet` plus in-the-moment approval — the
  same consent gate the SEO pipeline already uses.
- Rows are matched by ID. A row in one store and not the other is reported as an **orphan**, never
  silently recreated. Rationale: two copies of the same data drift; two stores owning different fields
  cannot.

## The owner can edit the Sheet by hand — the contract

1. **Status, ticket text and owner notes belong to the owner.** The automation never writes them.
2. **A new row without an ID is adopted:** the next update assigns the next `P-xx` and reports which ID
   it assigned. An ID typed by the owner is kept.
3. **Edits to machine columns** (Description, Evidence, Impact, Priority, Benefit, Last checked) are not
   overwritten — the run reports the difference and asks which side is right.
4. **Deleting a row does not delete the finding.** It returns as an orphan. To suppress permanently the
   owner sets `Status: Dismissed`, the same rule the SEO skills use.
5. **Concurrent edits are guarded:** the run reads at the start and writes at the end; if the Sheet
   changed in between, the write aborts and is reported rather than trampling the edit.

## Sheet column shape (unchanged by this round)

Three additions only — **Evidence** (source, UTC window, numbers), **ID** (stable `P-01`), **Last
checked** (date + window). No Ticket column: the ticket lives inside Proposed solution, e.g. "With
Kinsta ticket #12345, opened 5 Nov: …". Status stays a closed list (Open, With Kinsta, Monitor, Done,
No action); Priority P0–P3.

## Still open / to verify

- Owner approval of the spec; implementation starts with the metric layer and its tests, and no code
  changes before approval.
- Stall duration has an owner-confirmed figure but no measurement; both facts must stay distinguishable
  in reports.

Source paths: `specs/kinsta-performance-merge.md`, `specs/_template.md`,
`.agents/skills/kinsta-logs/references/site-context.md`,
`.agents/skills/kinsta-logs/references/kinsta-history.md`.
