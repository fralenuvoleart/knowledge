---
id: "aedbdced-5096-4273-99db-d77b45d7a8f5"
title: "Findings register column contract — Finding/Description/Evidence/Impact roles, header-name lookup, Owner as a human-owned column (Nov 2026)"
description: "Defines the column contract now applied to the owner's Findings sheet and the kinsta-logs spec: the role of each column (Finding vs Description vs Evidence vs Impact), the Description-is-optional rule, no numbers in Description/Impact, machine vs human-owned columns incl. the new Owner column, header-name (not position) column resolution and its one failure mode, and the proposed but unapproved rename of \"Issue identified\" to \"Finding\"."
status: "active"
created_at: "2026-11-08T01:31:29.546Z"
updated_at: "2026-11-08T01:31:29.546Z"
content_hash: "745e486c130a3647d7942de81a9b441cc74e2e8fffe564775fe6687d15771643"
source_paths:
  - "specs/kinsta-performance-merge.md"
session_ids:
  - "a8c3ce35-e18e-4f80-a74c-1a2182cb40d6"
memory_body_ids:
  []
---

# Findings register — the column contract

Applies to the owner's `Findings` sheet (18 rows, IDs 1–18) and to
`specs/kinsta-performance-merge.md`. Builds on `eb5bd424-b713-49f9-8d25-19078e2ea885`
(one owner per field; JSON owns machine columns, the Sheet owns human decisions) and
`de296628-165e-437c-b98a-3fe5ac724a63` (Evidence column filled from the 7 Nov 2026 logs).
**Status: the three-role split is applied to the sheet and recorded in the spec. The rename in
"Open question" below is proposed only and still needs the owner's word.**

## What each column answers

| Column | Question | Notes |
|---|---|---|
| `ID` | which row is this | machine-owned, 1–18 |
| `Issue identified` | which thing is this | the register's lookup key; rename proposed below |
| `Description` | what is happening, and why | the only place a mechanism/causal chain is stated |
| `Evidence` | how do I know | measurement + source + window; never a judgement |
| `Impact` | what does it cost | consequence only; basis for Priority |
| `Priority`, `Proposed solution`, `Benefit` | plan | Proposed solution also holds owner ticket text |
| `Status`, `Owner`, owner notes | human-owned | a run never writes these |

Evidence and Impact must not merge: one is a measurement, the other a judgement, and a row that mixes
them cannot be re-checked when the numbers move. Description and Impact *can* merge (that was the
original single "Description" cell) but then a cause and a consequence share a cell, which is exactly
how measurements ended up buried in both.

## Rules that make four text columns worth having

- **`Description` is optional per row.** If it would only restate the title, leave it blank. Blank is
  honest; filler is noise. Most of the rewrites done in this round existed to undo pure-measurement
  Descriptions (rows 6 and 16 say nothing the title does not).
- **No numbers in `Description` or in `Impact`.** Numbers live in `Evidence`. Where moving a number out
  of Impact would leave the consequence blank, a consequence line is written deliberately (e.g. row 5
  "visitors queue instead of being served", row 9 "each 404 holds a PHP thread a visitor could have
  used") — and such inferred lines are flagged to the owner for correction, not presented as measured.
- **Evidence names its own provenance.** Either the measuring window ("07 Nov 17:08–23:50 UTC, 2,999
  requests"), or `Owner's record` for figures the owner supplied that were never independently measured
  (40–180 s stall range, 28 thread-limit events, 0.3–1.7 s per junk request, 44 Polylang requests,
  9.65 s EWWW run, 3–12 s update times, 0.8–4.2 s Freesoul requests), or an explicit "not measured",
  with the reason (row 1: a header check from the workstation returns 403 Kinsta bot challenge).

## Machine vs human columns

Human-owned, never written by a run: `Status`, `Owner`, owner notes, and the ticket text inside
`Proposed solution`. `Owner` was added by the owner after the register was built; because the engine
resolves columns by header name, it needed no code change — one line in the spec plus adding `Owner` to
the human-owned list. Its practical value is grouping next actions by who has to move (Kinsta, developer,
owner) instead of a flat list.

## Header-name lookup, and its one failure mode

Columns are found by header name, not by position, and unrecognised columns are left untouched. So the
owner can add, reorder, or append columns freely. The failure mode: **renaming an existing header**
("Status" → "State") makes the run treat it as a brand-new unknown column and stop writing it.
Treat header names as stable; a rename is a spec change.

Cosmetic follow-on: the title row is merged across `A1:J1`, so a column inserted mid-table leaves the
title short by one until it is re-merged.

## Open question — rename `Issue identified` to `Finding`

Recommended, not applied: (1) not every row is a problem — row 15 is normal behaviour, row 18 is "not
performance", and calling those an "issue" states a verdict the evidence does not support; (2) the
system already uses the word (`findings.json`, `analyst_findings.json`, the evidence gate, the register
itself), and two names drift. If accepted, the plan is one cell plus one spec line, with `Issue
identified` registered as an accepted alias so nothing breaks either way.

## Status vocabulary, still un-normalised

`A2` records the allowed values: `Open / With Kinsta / Monitor / Done / No action / Dismissed`.
Five rows still sit outside it and were deliberately left untouched for the owner to rule on: rows 1
and 2 `Kinsta Ticket`, row 3 `Partly done`, row 5 `Investigation`, row 7 `Done (staging), deploy to
live`. Proposed normalisation: `With Kinsta`, `Open`, `Open — done on staging, awaiting deploy`, with
the detail kept inside the cell. Rows 8 and 11 are marked `Done` but the 7 Nov logs contradict that
(PHP-answered 301s; `[acpt-files]` fallback still firing) — also the owner's call.
