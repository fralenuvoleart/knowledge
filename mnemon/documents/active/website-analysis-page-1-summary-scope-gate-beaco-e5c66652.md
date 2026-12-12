---
id: "e5c66652-10cf-4287-9862-a55ca96d050d"
title: "website-analysis — page-1 summary scope gate: beacon problems need a cohort (A-row), server-log problems don't"
description: "Why the website-analysis report's page-1 summary refuses a problem point backed only by beacon aggregates (RUM/FORM/PAGE) unless it cites an anomaly row, why the rule was narrowed to exclude CAP/CL*/S:*/VISITOR_PAGES, and the two fixtures that encoded the old looseness."
status: "active"
created_at: "2026-12-04T04:36:54.209Z"
updated_at: "2026-12-04T04:36:54.209Z"
content_hash: "2fbb01f6248a5db43f87c1850f41f8ac8da10bb1a2f55e7e4a69bca15196be7f"
source_paths:
  - ".agents/skills/website-analysis/scripts/perf_cards.py"
  - ".agents/skills/website-analysis/scripts/tests/test_beh_findings_register.py"
  - ".agents/skills/website-analysis/scripts/rum_base.py"
  - ".agents/skills/website-analysis/scripts/perf_appendix.py"
  - ".agents/skills/website-analysis/SKILL.md"
session_ids:
  - "7ff80c65-29aa-45d4-b874-bc83c5688b84"
memory_body_ids:
  []
---

# Page-1 summary scope gate (website-analysis skill)

Status: **implemented, uncommitted** as of 2026-12-04. Build `45489ebd` of the
`pbservices.ge` report (`live-2026-12-04_034005`).

## What forced it

Page 1 of the 3 Dec report carried a point built from **one** `/ru/o-nas/` page view
("one Russian page view received HTML where a script belongs"). One failing view is an
anecdote, not a finding — it had reached the summary because the cited object (`RUM`) is a
broad aggregate with no cohort behind it.

Owner statement driving the change: *one failing view is an anecdote, not a finding.*

## The rule as shipped

`summary_scope_mismatches()` in `.agents/skills/website-analysis/scripts/perf_cards.py`:

> A problem point (status `critical`/`watch`/`bad`, or `changed`) whose citations are **all
> beacon aggregates** must cite an anomaly row (an `A*` row id) from
> `ctx["depth"]["anomaly_rows"]`. Otherwise it is refused with
> `"summary %d (%s): a problem point must cite an anomaly row (an A-row id)…"` and the point
> belongs in the appendix.

Beacon-only tokens that need a cohort: `RUM`, `FORM`, `PAGE`.
Whole-window server measures that pass untouched: `CAP` (PHP worker capacity), `CL*`,
`S:*` signals, `VISITOR_PAGES`. The existing `LEADS` / `rule_out_cites` exemptions still
short-circuit the check.

## Why it was narrowed (the reusable lesson)

The first version required an A-row for *any* problem point. `test_end_to_end_analyze_build_validate_and_strict_export`
then failed: a legitimate capacity point citing only `CAP` ("PHP work used N% of worker
capacity") was banned from page 1. Capacity is measured over the whole window, not
cohort-detected — the A-row requirement is meaningless there.

Generalised lesson: scope a grounding rule to the data **source** where the risk exists
(per-view rates/times in the beacon), not to the whole class of "problems". Server-log
aggregates are already whole-window and carry their own sample size.

Verified behaviour after the fix:

| Point | Verdict |
|---|---|
| single `/ru/o-nas/` view, cites `RUM` only | **refused** |
| US first byte, cites `A107931` + `RUM` | allowed |
| Capacity, cites `CAP` | allowed |
| Probe signal, cites `S:*` | allowed |

## Test left behind

`tests/test_beh_findings_register.py::test_a_single_page_view_cannot_reach_the_summary` —
asserts the RUM-only amber point is refused, the A-row point passes, and `CAP`/`S:` points
still pass, so the boundary cannot drift in either direction.

## Fixtures that had to change (both legitimately)

Two fixtures encoded the old looseness and were corrected rather than exempted:

1. The junk-URL dashboard fixture rested a summary point on a single `S:` signal; an anomaly
   row was stubbed into the context (`ctx.json`) so the point cites it — same class of error
   as the `/ru/o-nas/` point. Its headline was also re-pointed at that row, because the
   stubbed row drives the watch focus and the headline must cite one of it.
2. The end-to-end `Capacity` summary point (see above).

## Rebuild note

`build_performance_report.py` refuses to build when the context file was written by
different code than the current build ("Re-run the analysis (`rebuild.py --dir RUN_DIR`)
before building"). That evidence-hash guard is correct behaviour — after editing analysis
code, re-run the analysis from the source logs, don't reach for a flag.

Final verification: `validate_performance.py` ALL PASSED, PDF re-exported, `check.sh --changed`
ALL GREEN.

## Open owner decision (parked, not implemented)

The Paid cohort (9.3% unfinished, 1,439 views, ≈2 leads at risk, open 13 days, steady) now
sits in the anomalies table but not in the summary — correct under the existing rule (no
change), but it is the largest at-risk item on the page. Letting "old but still costly" earn
a point would be a **third rule**, not a tweak to this one.
