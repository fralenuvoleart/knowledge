---
id: "2ad6962c-6101-47a9-8319-4624f70bc27c"
title: "kinsta-logs performance report — the five Nov 2026 changes, implemented and proven"
description: "Implementation record of the five accepted changes to the kinsta-logs executive performance report (section rename, admin/front-end sides, bulk timeline rows, one correlation block per batch, plain prose), the git-source shape that broke bulk collapsing, the test rule it produced, and the one known template defect left open."
status: "active"
created_at: "2026-11-12T01:37:01.509Z"
updated_at: "2026-11-12T01:37:01.509Z"
content_hash: "3e62b79798e8dfb6091e8408a6d83dbc831408d4a418f341becd7f90830a368a"
source_paths:
  - ".agents/skills/kinsta-logs/scripts/perf_report.py"
  - ".agents/skills/kinsta-logs/scripts/perf_analyze.py"
  - ".agents/skills/kinsta-logs/scripts/perf_correlate.py"
  - ".agents/skills/kinsta-logs/scripts/perf_metrics.py"
  - ".agents/skills/kinsta-logs/scripts/perf_exec.py"
  - ".agents/skills/kinsta-logs/scripts/validate_performance.py"
  - ".agents/skills/kinsta-logs/scripts/tests/test_activity_views.py"
  - ".agents/skills/kinsta-logs/scripts/tests/test_actionable.py"
  - ".agents/skills/kinsta-logs/references/analyst-rules.md"
  - ".agents/skills/kinsta-logs/references/performance-analyst.md"
  - ".agents/skills/kinsta-logs/references/conciseness-directives.md"
  - ".agents/skills/report-export/references/components.md"
  - "specs/kinsta-performance-report-v2.md"
session_ids:
  - "5b5302a2-2b8b-4b72-b406-aa681d49f40b"
memory_body_ids:
  []
---

# kinsta-logs performance report — the five Nov 2026 changes, implemented and proven

Status: **implemented, all criteria green, 2026-11-12.** This records what now exists in the skill, the
rationale that is not obvious from the code, and the one defect deliberately left open.

Background and the decisions that led here: `64689e63-1e4a-4057-961f-5b1282b2fe6c` (no table may grow
with admin events), `f22f16ab-dae3-4dd2-9ef1-a7ac84ed0fb8` (the scope correction — grouping is admin-only;
written when nothing was implemented yet), `2e6e0f6f-284d-4e0a-a2dc-586b14c8842e` (builder map and
invariants). Read those first; this one only describes the delta.

## What changed

1. **"Open high-priority findings" → "Open high-priority tasks."** Coupled rename: builder
   (`perf_report.py`, `perf_exec.py`), the validator's `DASHBOARD_SECTIONS` (`validate_performance.py`),
   `report-export/references/components.md` and `specs/kinsta-performance-report-v2.md`. Change one, the
   validate gate fails.
2. **Admin vs front-end, rule D21** in `references/conciseness-directives.md`, wired into the analyst
   checklist (`analyst-rules.md`) and the analyst guide (`performance-analyst.md`): every claim about load,
   slowness or a burst names its side, and admin work is never an anomaly, a finding or an action. Backed by
   data, not prose — the Key-events peak table now lists the URLs and the addresses behind the peak, each
   row stamped `admin`/`front-end` (`perf_analyze.py` `analyse_depth`; `burst["urls"]`, `burst["ips"]`).
3. **Timeline collapses bulk work** (`perf_report.py`): `BULK_KINDS`, `_is_bulk`, `_bulk_label`, `_clock`,
   `_span`, `_id_span`, `events_table`. One row per kind with count, first–last span and failure count; every
   non-bulk event keeps its own row and timestamp.
4. **One correlation block per batch** (`perf_report.py` group loop + `perf_correlate.py`): the window is the
   60 minutes before the batch's **first** event against the 10 minutes after its **last**. Averaging
   overlapping per-event windows would mean nothing. Non-bulk kinds keep one block each.
5. **Plain and precise prose** (`performance-analyst.md`): two rules, no whitelist — never a verdict without
   a number, and `pXX`/`percentile` are blacklisted from prose (finder cards and tables keep exact terms).
   Owner's names are used in prose, tables and cards alike (e.g. PageSpeed Lighthouse).

Result on the 11 Nov live window: 23 pages → 16.

## Three details worth knowing before touching this again

- **`_id_span` prints `49 of E2–E53`, not `E2–E53`.** Non-bulk events can sit inside a bulk run (an editor
  changing a Kinsta setting mid-batch). A bare range would claim the batch owns those IDs, so the count is
  prefixed whenever the span is not fully contiguous.
- **Bulk side is decided per session, not per URL.** REST calls (`/wp-admin/admin-ajax.php`,
  `/wp-json/wp/v2/...`) are `admin` when they belong to an admin session; the earlier per-URL guess labelled
  the editor's own REST calls front-end while the same paragraph called it one admin session.
- **A batch crossing UTC midnight must be dated.** `_span` falls back to `first → last` with full timestamps
  (`11 Nov 23:50:00 → 12 Nov 00:20:00`); bare clock times read backwards.
- URL/IP tables under a peak are truncated to the busiest 5 (then 10 addresses), and the caption must say so —
  "the busiest 5 of the 12 URLs" — otherwise 5 rows next to "17 in flight" reads as a contradiction.

## The defect that mattered: invented event shapes

Bulk collapsing silently never fired for git commits. `perf_events.from_git` emits
`source: "git /home/francesco/code/pbservices/wp-content/mu-plugins"` — a path-suffixed source — while the
first implementation matched the bare string `git`. The unit test passed because the *test fixture* had
invented the bare-`git` shape: the test proved the matcher, not the pipeline.

The matcher is now `src == "git" or src.startswith("git ")`, and the display label prints "git", never the
local code-root path. **Reusable rule: a fixture for a pipeline boundary must be produced by the real
producer** (`from_git` on the actual repo), never hand-written to the shape the code happens to expect.

## How it is proven

- `grep -rn "Open high-priority findings" .agents/skills specs` → 0; rebuilt report prints
  `VALIDATE: ALL PASSED`.
- `.agents/skills/kinsta-logs/scripts/tests/test_activity_views.py` → all pass (14 tests), including one
  built from the 17 real peak rows; 200 identical WP-CLI events yield the same row count as 2.
- `from_git` on the mu-plugins repo: 5 commits → 1 timeline row.
- `bash seo/check.sh` → `ALL GREEN`.

Caveat on provenance: the independent re-review of these fixes never returned (the reviewer subagent failed
with no message). The fixes rest on the commands above, not on a second opinion.

## Still open

- The inherited template line "Did we have 404 bursts from a single client? **No.** 20 % …" pairs a "No"
  with a number that reads like a "Yes". Untouched by this work; needs a wording decision.
