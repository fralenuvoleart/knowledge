---
id: "64689e63-1e4a-4057-961f-5b1282b2fe6c"
title: "kinsta-logs performance report — admin activity must not lengthen the report (Nov 2026)"
description: "Owner requirement that no table or list in the performance report may grow with the number of admin events (one row per kind of action, capped), the page evidence that triggered it, the rejected \"group then hide non-moving\" option, and the concurrent renames and admin-vs-front-end rules."
status: "active"
created_at: "2026-11-12T00:11:38.496Z"
updated_at: "2026-11-12T00:11:38.496Z"
content_hash: "78871b84080b91a99972a9b974309d490db2e04cf6e4202bad3f1061bd834dc7"
source_paths:
  - ".agents/skills/kinsta-logs/scripts/perf_report.py"
  - ".agents/skills/kinsta-logs/scripts/perf_analyze.py"
  - ".agents/skills/kinsta-logs/scripts/perf_exec.py"
  - ".agents/skills/kinsta-logs/scripts/validate_performance.py"
  - ".agents/skills/kinsta-logs/scripts/tests/test_activity_views.py"
  - "specs/kinsta-performance-report-v2.md"
  - ".agents/skills/report-export/references/components.md"
  - ".agents/skills/kinsta-logs/references/performance-analyst.md"
  - "Documents/Reports/pbservices.ge/kinsta-logs/PDF/report_pbservices.ge_live_202611112253_performance.pdf"
session_ids:
  - "d9f536a8-3eb7-4b1d-a1a7-764bf8b58947"
memory_body_ids:
  []
---

# Admin activity must not lengthen the performance report (Nov 2026)

Status: owner requirement stated, design proposed, **awaiting approval — no code changed**. Builder map and
invariants for this report live in `2e6e0f6f-284d-4e0a-a2dc-586b14c8842e`; the single-report decision in
`ca2ebd84-7a00-4c3e-ab83-e02dcdccdc0f`; the v2 design in `specs/kinsta-performance-report-v2.md`.

## The requirement

After reading the 11 Nov live PDF (`report_pbservices.ge_live_202611112253_performance.pdf`, 23 pages, also
exported under `MD/`), the owner set a structural goal, twice, and rejected a softer version:

> the goal is to not flood the report with pages of admin activity

> No, the criteria must not be "Group, then hide what moved nothing". What I need as end goal, is to not
> generate long tables and lists of admin activity

## What the report actually spends

- The appendix runs from page 7 to page 23.
- "Events and what followed" alone spans pages 10–16 (seven pages): 49 of the 53 events are the same
  WP-CLI command (08:25–10:46), and each event gets its own before/after block.
- The Timeline adds roughly a page and a half for the same 49 rows.

So the length is driven by *event count*, not by anything the reader needs. Grouping identical events would
cut 8.5 pages to about 2.5, but that is a proportional fix that a noisier site outgrows again.

## The rule that was proposed

No table or list in the report may grow with the number of admin events — 53 actions or 500 produce the same
few rows:

- Timeline: one row per **kind of action** with count, first–last span and a one-line description, capped at
  8 rows. In this window: 3 kinds, 3 rows.
- "Events and what followed": one aggregate block per kind, same cap.
- Guarded by a fixture test (`scripts/tests/test_activity_views.py`): a fixture with 200 identical WP-CLI
  events must yield the same row count as one with 2.

Where the detail goes: per-event timestamps and correlation rows stay in the run folder and its JSON; the
report keeps aggregates only. Accepted cost: a reader can no longer point at 08:37 in the timeline (the
22.3 s card still carries its own timestamp).

Rejected alternatives: "group, then hide groups that moved nothing" (rejected by the owner — the bound must
be structural, not conditional on outcome); dropping both tables from the PDF entirely (leaves the owner
unable to check an event against the report without the run folder).

## Concurrent changes in the same scope

- Section renamed "Open high-priority findings" → "Open high-priority tasks", which is coupled: the builder
  string (`perf_report.py`, `perf_exec.py`), the validator's `DASHBOARD_SECTIONS`
  (`validate_performance.py`), `report-export/references/components.md` and the spec must change together or
  the validate gate fails.
- The peak/burst section shows its URLs and IPs, each row labelled **admin** or **front-end**
  (`perf_analyze.py` `analyse_depth`, `_attribute`; `perf_events.py` supplies the admin actions).
- New permanent writer rule in `references/performance-analyst.md` and `references/analyst-rules.md`: every
  load claim names admin activity or front-end requests, and admin work is never an anomaly, a finding or an
  action.

## How it gets proven

- `grep -rn "Open high-priority findings" .agents/skills specs | wc -l` → 0, and the rebuilt report prints
  `VALIDATE: ALL PASSED`.
- `pytest .agents/skills/kinsta-logs/scripts/tests/test_activity_views.py -q` for the row-count bound and the
  peak labels.
- `bash seo/check.sh` → `ALL GREEN`.
