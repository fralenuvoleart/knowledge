---
id: "eb5bd424-b713-49f9-8d25-19078e2ea885"
title: "kinsta-logs merge — owner corrections, sheet updated, spec at 16 criteria (Nov 2026)"
description: "Corrects two points of c1a31abb (blog index is /zh/boke/, the lika-jaiani URL was never the owner's), records the 40–180 s stall figure, the staging no-edge-cache rule, the findings-register sheet ownership/adoption/orphan rules, and the sheet as actually updated (ID 1–18, Evidence, Last checked) — spec still awaiting owner approval."
status: "active"
created_at: "2026-11-08T01:06:18.920Z"
updated_at: "2026-11-08T01:06:18.920Z"
content_hash: "8655beda4b6fb9e720da0b129a371527668384aebf32485bbb041e84c492bb1b"
source_paths:
  - "specs/kinsta-performance-merge.md"
  - "specs/_template.md"
session_ids:
  - "cb71c5ec-fac2-4d1e-b52a-4278ce9d41e0"
memory_body_ids:
  []
---

# kinsta-logs merge — corrections applied, sheet updated

Successor to `c1a31abb-6be1-4dc9-bdd2-a1c356dbef08` (spec written, awaiting approval).
Everything else there stands; two of its points are corrected below.
**Status: `specs/kinsta-performance-merge.md` now carries 16 acceptance criteria and is still waiting for
owner approval. No engine code changed yet. The owner's Google Sheet has been updated (columns inserted,
his 18 rows untouched).**

## Corrections to c1a31abb

1. **Blog paths.** `/zh/blog/*` — single posts; the ZH blog index is **`/zh/boke/`**. It is not a typo
   and nothing needs "reading as a glob". The path table is owner-provided and is the only authority.
2. **`/ar/about/lika-jaiani-ar/` was never the owner's URL.** The owner's words: "I never said this is a
   relevant page". The regression test A4 no longer asserts anything about that path; it now uses a
   synthetic unlisted path, which proves the "never infer a page type from a path segment" rule without
   claiming a fact about the site. The underlying failure is still recorded in
   `baef813c-5d77-4242-8287-ad0d9fddc88e`: `/ar/about/`, `/ru/about/`, `/zh/about/` are team-member
   profile pages and classify as `other`.

## Owner decisions in this round

- **Stall duration: 40–180 s** is the figure of record (the uploaded skill said 40–65 s). It is not
  independently measured: a fresh pull reaches roughly 2 days at 450 lines/hour and the 3–5 Nov events
  are already out of reach. A run that catches one records the measured duration beside it.
- **Staging has no Kinsta edge cache** (`id_edge_cache: null`, API 2026-11-08). Staging reports state
  that the cache criteria were **not tested** — never that they failed.
- Pages under `/ar/about/`, `/ru/about/`, `/zh/about/` other than the About page return 200 and fall
  outside the owner's table, so they classify as `other`; adding them later is a config change.

## Findings register — Sheet rules (tests A15, A16)

- **One owner per field.** JSON (`<site>/kinsta-logs/history/findings.json`) owns the machine columns
  (ID, description, evidence, impact, priority, benefit, last checked, measuring run). The Sheet owns
  what a person decides: Status, the ticket text inside Proposed solution, owner notes.
- A hand-added row **without an ID is adopted**; the next run assigns the next ID and reports which.
  An ID typed by the owner is kept.
- If the owner edits a machine column, it is **not overwritten**: the run reports the difference and asks
  which side is right.
- A deleted row does **not** delete the finding — it returns as an **orphan**. To retire something,
  `Status: Dismissed`, which suppresses it everywhere (the rule the SEO skills already use).
- One real conflict, guarded: the run reads at the start and writes at the end; if the Sheet changed
  in between it **aborts the write and reports** rather than trampling the edit.
- Degradation: if the Sheet is read-only, `--update-sheet` refuses with the reason and the JSON register
  still works.

## Sheet state after the update

Access first failed: the service account `pbs-service-account@pb-services-1729760938249.iam.gserviceaccount.com`
could read but not write (403 on every write and on column insert). The owner shared it as Editor; writes
then succeeded.

Written to sheet `Findings`: **ID** in column A (`1`–`18`), **Evidence** inserted after Description,
**Last checked** after Status, the allowed status vocabulary in the A2 note line
(`Open / With Kinsta / Monitor / Done / No action / Dismissed`), the title re-merged across A1:J1, and
formatting copied from the neighbouring columns. Columns were inserted around the existing rows, never
retyped, so no owner text was rewritten. Evidence and Last checked start empty — no honest evidence
exists until the first run.

## Open items

1. Five rows still carry a status outside that vocabulary and the owner has not decided:
   options were `With Kinsta` (IDs 1–2 "Kinsta Ticket"), `Open` (3 "Partly done", 5 "Investigation"),
   `Open — done on staging, awaiting deploy` (7). Detail stays inside the cell either way.
2. Stall duration remains unmeasured (see above).
3. The spec needs the owner's approval before implementation starts (metric layer and its tests first).
