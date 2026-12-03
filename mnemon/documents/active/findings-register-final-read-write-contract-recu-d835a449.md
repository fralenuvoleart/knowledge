---
id: "d835a449-02a9-4893-a1e2-05ac953b3a3b"
title: "Findings register — final read/write contract, recurrence vs Dismissed, and the approval gate (Nov 2026)"
description: "Owner-approved final contract for the Kinsta findings Sheet: the six columns a run reads, the five it writes (Proposed solution append-only), status semantics for Done/No action/Dismissed, the three matching guards, and the state of the spec — 19 criteria (A15–A19), still awaiting the word \"approved\" before stage 1."
status: "active"
created_at: "2026-11-08T01:53:17.235Z"
updated_at: "2026-11-08T01:53:17.235Z"
content_hash: "728fcd15f20cacfe5beb8726656dff67a80451a15859b1b6394bd60d96386d34"
source_paths:
  - "specs/kinsta-performance-merge.md"
session_ids:
  - "c3116709-ad77-4dbe-aeb3-5f0300d51e54"
memory_body_ids:
  []
---

# Findings register — read/write contract settled, Dismissed defined, spec awaiting approval

Successor to `eb5bd424-b713-49f9-8d25-19078e2ea885` (corrections, 16 criteria) and
`730a7380-6c6f-4262-a568-7a2b38a6e9fc` (header rename, IDs 1–18). Both stand; this pass settles the
read/write split the owner asked to have written down "so I don't have to remember it tomorrow", pins
recurrence semantics, and states the gate the build is stuck behind.
Source: `specs/kinsta-performance-merge.md` in `~/code/automations` (section 3).

**Status: spec at 19 acceptance criteria; owner has not yet said "approved"; no engine code changed.**

## The sheet contract — what is read, what is written

Rule that makes it safe, in the owner's words: **the run reads what he decides, writes what the logs
prove.** No number in either report comes from a cell — every figure (p99, stalls, 5xx, cache hit rate)
is computed from the logs. That is the invariant behind A17 and it stops the sheet becoming a source of
truth by accident.

Read (six things, all human judgement): **ID, Priority, Benefit, Status, Owner, and the ticket text
inside Proposed solution.**

Written (five): **Finding, Description, Evidence, Impact, Last checked.** These are regenerated from the
logs each run; reading them back would only let the sheet disagree with the evidence.

Never written once a row exists: **Priority, Benefit, Status, Owner**, plus any ticket text the owner has
typed into Proposed solution. New rows are the exception — a run creating one fills a starting ID, a
starting Priority from severity, and `Status = Open`; from then on those belong to the owner.

**Proposed solution has two owners** — the run writes the proposal, the owner writes the ticket reference
inside it (e.g. `#12345, opened 5 Nov`). Rule: append only to an empty cell, never replace content. Weaker
than the rest of the design, and stated as such; the fix would be a separate Ticket column, which the
owner has not wanted.

`Benefit` was briefly mis-classified by the assistant as not-read; corrected — it is **read, not
written**. It is the weakest column: never changes a decision, 6 of 18 rows are `Unknown`.

## Status semantics and recurrence (criteria A18, A19)

The owner asked how to keep unwanted old findings out of the report without deleting rows.

- **Dismissed** — absent from every report, permanently, even if the finding fires again. The owner's
  meaning is "I never want to see this again"; flipping the cell back reverses it.
- **Done / No action** — collapsed into one summary line ("12 findings closed or no action"); no
  individual rows. If the evidence fires again it returns as **`recurrence of #ID`** with Status left
  unchanged.
- **Any other status** — in the findings table, ordered Priority then ID.

Deleting a row is never the answer: the ID carries the finding's history, so a deleted row makes a
returning problem look new. Immediate bite: **#8** (34 PHP-answered 301s) and **#11** (`[acpt-files]`
still firing) are marked Done and still present in the logs — without the recurrence rule the next run
would either hide them or file them as new findings.

## Three things that break matching (not data)

Column lookup is by header name, so:

1. **Renaming a header** — `Status` → `State` silently stops Status being read; the field just goes blank.
2. **Clearing or duplicating an ID** — duplicate shares one history; empty orphans the row.
3. **Adding a second column with an existing header name** — the run refuses to guess.

Everything else is safe and never a conflict: editing any read column, editing any written column (the run
reports the difference and asks, it does not overwrite — A16), reordering rows, adding columns, adding
rows (a hand-added row with no ID is adopted with the next free ID — A15).

## Gate and build plan

The spec has never been approved, and the assistant refused to code past that gate. Planned build, each
stage ending green at `bash seo/check.sh`:

1. Metric layer — PHP vs total time, percentiles, stalls, concurrency, page types; pure functions tested
   against a hand-checked fixture.
2. Signal packs — config-driven evaluator, degrading gracefully when the mu-plugin is absent.
3. Register — JSON truth, import of the six human columns, recurrence, orphans.
4. Both report templates — performance section first, then the validators. Riskiest: `build_report.py` is
   1,033 lines with an existing test suite; the assistant committed to saying so rather than bending tests.

Constraint accepted in advance: the mu-plugin may be removed at any time, so no criterion may depend on
it — the performance report must stand on the access log alone.

New criteria this pass: A15 owner-added row adopted, A16 no-overwrite and stale-write abort, A17 no number
from a cell, A18 recurrence vs Dismissed, A19 status controls visibility — each naming the test that
proves it (`test_register.py::test_*`).
