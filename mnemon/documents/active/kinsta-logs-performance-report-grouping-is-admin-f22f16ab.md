---
id: "f22f16ab-dae3-4dd2-9ef1-a7ac84ed0fb8"
title: "kinsta-logs performance report — grouping is admin-only (scope correction, Nov 2026)"
description: "Owner correction to the admin-activity length rule: only admin events may be collapsed; every non-admin event keeps its own timeline row and correlation block unchanged. Records the rejected repetition-based and hide-if-unchanged variants, the batch before/after rationale, and the pending-approval status."
status: "active"
created_at: "2026-11-12T00:22:06.417Z"
updated_at: "2026-11-12T00:22:06.417Z"
content_hash: "a5454874f95952f8b1b3c06583fb27d2ab43f75c27673e5666f376e736dec2bb"
source_paths:
  - ".agents/skills/kinsta-logs/scripts/perf_events.py"
  - ".agents/skills/kinsta-logs/scripts/perf_report.py"
  - ".agents/skills/kinsta-logs/scripts/perf_analyze.py"
  - ".agents/skills/kinsta-logs/scripts/tests/test_activity_views.py"
  - ".agents/skills/kinsta-logs/references/performance-analyst.md"
  - "specs/kinsta-performance-report-v2.md"
session_ids:
  - "e37fa9ed-22f7-4896-84b7-8bb2b54055de"
memory_body_ids:
  []
---

# kinsta-logs performance report — grouping is admin-only

Scope correction to `64689e63-1e4a-4057-961f-5b1282b2fe6c` (admin activity must not lengthen the
report) and its builder context `2e6e0f6f-284d-4e0a-a2dc-586b14c8842e`. That record states the length
rule but does not say *which* events the rule applies to; every earlier draft of it was read as
"collapse repetition", which the owner rejected. Status: **proposed 2026-11-12, awaiting the owner's
approval; nothing implemented.**

## The owner's constraint, stated three times

The goal is to stop the report from producing long tables and lists **of admin activity**. The evidence:
of 53 events in the 11 Nov window, 49 are one WP-CLI command (08:25–10:46), and each gets its own
before/after block in "Events and what followed" (about seven pages) plus ~1.5 pages of Timeline rows.

The owner's words: "I need to target admin activity only", "the criteria must not be 'group then hide
what moved nothing'", and "your proposal would group also non.admin activity". So the rule is about
*who caused the event*, not about how often it repeats.

## Rejected variants and why

- **Group identical events.** Keyed on repetition, so a repeated front-end event (probe, wp-cron, PHP
  fatal) would be collapsed too. Rejected: the owner's scope is admin only.
- **Group, then hide groups that moved nothing.** Rejected explicitly: the bound must be structural,
  not conditional on whether a group happened to change a metric.
- **Take both tables out of the PDF.** Rejected earlier: the owner could no longer check an event
  against the report without opening the run folder.
- **Average a group's before/after.** 49 commands with overlapping windows make an average that
  means nothing. The batch instead gets one block: the window before the first command against the
  10 minutes after the last one.

## The scoped proposal (pending approval)

- Admin events (WP-CLI, Kinsta activity log/settings, cache flush, admin action, git commit) collapse to
  one timeline row per **kind**, with count and first–last span, capped at 8 rows.
- In "Events and what followed", admin work produces no per-event blocks — only the batch block above.
- Every non-admin event renders exactly as today: one timeline row, one correlation block, its own
  timestamp; a fixture of 3 non-admin events must stay byte-identical to current rendering.
- Admin/front-end labelling comes from explicit sources (log path `/wp-admin`, `admin-ajax`, `wp-cron`,
  WP-CLI, Kinsta settings), never a judgement about a visitor; a line with no path stays "unclassified"
  and is never grouped.
- Same change set as `64689e63`: section rename "Open high-priority findings" → "Open high-priority
  tasks" (builder strings, validator `DASHBOARD_SECTIONS`, `report-export/references/components.md`,
  spec), peak table with URLs and IPs labelled admin/front-end, permanent admin-vs-front-end writer rule
  in `references/performance-analyst.md` and `references/analyst-rules.md`, new
  `scripts/tests/test_activity_views.py`.

## How it would be proven

- `grep -rn "Open high-priority findings" .agents/skills specs | wc -l` → 0; rebuilt report →
  `VALIDATE: ALL PASSED`.
- `pytest .agents/skills/kinsta-logs/scripts/tests/test_activity_views.py -q`: 200 admin events give the
  same admin row count as 2; 3 non-admin events give 3 timeline rows and 3 correlation blocks.
- `bash seo/check.sh` → `ALL GREEN`.

Open risk kept on the record: a PHP fatal is triggered by a visitor but can follow admin work; it stays
labelled front-end/default and the label is visible, so a reader can disagree with one word rather than
lose the event inside an aggregate.
