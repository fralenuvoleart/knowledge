---
id: "6f73f641-560c-4753-a2d8-fdcb2a9ce8a5"
title: "kinsta-logs performance merge — spec approved, stage 1 metric layer implemented (Nov 2026)"
description: "Owner approved specs/kinsta-performance-merge.md; spec now at 19 criteria (A18 recurrence, A19 status-visibility control). Stage 1 metric layer landed: config-driven site profile, perf_metrics.py, page types, gate ALL GREEN; real-log findings and open questions recorded."
status: "active"
created_at: "2026-11-08T01:58:17.190Z"
updated_at: "2026-11-08T01:58:17.190Z"
content_hash: "0d239f57f56b7b6dce3c0fcfde06f92ff0696d8d56677e17b9fb42cf7f7483a2"
source_paths:
  - "specs/kinsta-performance-merge.md"
  - ".agents/skills/kinsta-logs/config/sites/pbservices.ge.json"
  - ".agents/skills/kinsta-logs/scripts/perf_metrics.py"
  - ".agents/skills/kinsta-logs/scripts/tests/test_perf_metrics.py"
  - ".agents/skills/kinsta-logs/scripts/tests/test_page_types.py"
  - ".agents/skills/kinsta-logs/scripts/tests/test_config.py"
session_ids:
  - "8c5f5ab7-586d-44b7-8bbe-cfc17ede7bb8"
memory_body_ids:
  []
---

# kinsta-logs performance merge — approved, stage 1 built

Successor to `eb5bd424-b713-49f9-8d25-19078e2ea885`, `2e1395c3-1796-4345-97d3-108144094cd8`,
`c1a31abb-6be1-4dc9-bdd2-a1c356dbef08` (those three said "no code changed; awaiting approval" — that is
now obsolete), and their predecessors `95e74940-5d43-4ee8-b91e-6b525d730071`, `82f1989d-fb9f-422a-8e17-de36df00df68`,
`baef813c-5d77-4242-8287-ad0d9fddc88e`.

**Status:** spec approved by the owner on 2026-11-08; stage 1 of 4 implemented and green; independent
review of stage 1 still running when the parent turn closed. Spec tier is authoritative:
`specs/kinsta-performance-merge.md`.

## Two rules pinned between "ready?" and "approved"

Both change the code, so they were surfaced for explicit approval before any implementation.

1. **Recurrence is not a new finding.** A row at `Done` or `No action` that fires again is reported as
   `recurrence of #ID` and its Status is left untouched. A `Dismissed` row is absent from both reports
   even when it fires again. This bites immediately: **#8** (34 PHP-answered 301s) and **#11**
   (`[acpt-files]` still firing) are both marked Done and are both still in the logs — without the rule
   the next run would either hide them or propose them as new.
2. **Every open finding is shown, plus a short closed list.** Table ordered by Priority then ID; then a
   summary line for closed rows, each with the evidence line that last checked it, so "still closed" is
   visible rather than assumed.

These became criteria **A18** (`test_register.py::test_recurrence_and_dismissed`) and **A19**
(`test_register.py::test_status_controls_visibility`); the spec now carries **19 acceptance criteria**,
each naming the command that proves it.

## The owner's deletion question — Status is the control, not deletion

The owner asked how to keep old/dismissed rows out of the report when he must not delete rows. Answer:

| Owner sets Status to | Effect in the next report |
|---|---|
| `Dismissed` | gone entirely, in every report, forever — not even a mention |
| `Done` / `No action` | one summary line only ("N findings closed or no action") |
| anything else | listed in the findings table, ordered by Priority then ID |

Rationale given and accepted: deleting a row destroys its ID, so a returning problem looks brand new —
the exact noise deletion was meant to remove, back the following month. Dismissed does the same job and
keeps the history; one cell reverses it. Trade-off stated explicitly: Done/No action resurface as a
recurrence with fresh evidence, Dismissed never resurfaces. The Sheet stays write-gated: only
`--update-sheet` plus the owner's approval in the moment (existing repo write-consent rule).

## Build order approved

Four stages, `bash seo/check.sh` green at the end of each:
1. metric layer (PHP vs total, percentiles, stalls, concurrency, page types) — pure functions on a log;
2. signal packs — config-driven evaluator, degrading when the mu-plugin is absent;
3. register — JSON truth, Sheet import of the six human columns, recurrence, orphans;
4. both report templates — performance first in each, then the validators. Flagged as the risky stage:
   `build_report.py` is ~1,033 lines with an existing test suite; prepending must not bend the tests.

Accepted in advance: **the mu-plugin may be removed at any time**, so no criterion may depend on it —
the performance report must stand on the access log alone; diagnostic markers only add depth.

## Stage 1 as implemented

Files (repo `~/code/automations`):
- `.agents/skills/kinsta-logs/config/sites/pbservices.ge.json` — site profile: owner page types, service
  prefixes, thread count, thresholds. Nothing site-specific may live in the analysis code.
- `.agents/skills/kinsta-logs/scripts/perf_metrics.py` — metric layer (PHP vs total separate fields,
  percentiles, stalls = requests waiting outside PHP, concurrency over overlapping PHP windows, page
  types, language split, criteria verdicts).
- `.agents/skills/kinsta-logs/scripts/tests/test_perf_metrics.py` — 9 tests on a hand-checkable fixture.
- `.agents/skills/kinsta-logs/scripts/tests/test_page_types.py` — 22 path cases from the owner table.
- `.agents/skills/kinsta-logs/scripts/tests/test_config.py` — guards: no site name, no owner path, no
  thread count or threshold hardcoded; profile holds exactly the owner's page types and prefixes.

Evidence in the parent turn: all three test files `0 failed`; `bash seo/check.sh` → **ALL GREEN**;
real log (3,000 lines, 07 Nov 17:08–23:50 UTC) → 3000 requests / 961 PHP, p50 0.397 p95 0.672 p99 1.036
max 1.416, concurrency 2 of 8, C1 PASS (1.415 < 10), C2 PASS (p99 1.036 < 2), C3 NOT VERIFIABLE
(thread-limit events only exist in MyKinsta), C4 PASS (0 high-value 5xx). Empty log, junk lines and a
`-` timing line all return NOT VERIFIABLE rather than crashing or passing.

## Findings and open owner decisions from the real log

- **838 content URLs land in `other`** under the owner's five page types: `/info/…`,
  `/resursy-po-gruzii/…`, `/real-estate-georgia/`, plus team pages the owner said are not About pages.
  Correct per the path table; measuring them would be a config line, not code.
- **`/ru` without the trailing slash** does not match the homepage path `/ru/` and falls into `other`.
  Those are 301s, so it is arguably right — flagged as the owner's decision, not assumed.

## Rules learned in flight (generalise beyond this project)

- Even a *negative* test may not reference owner-site paths the owner never provided (carried over from
  `2e1395c3` and respected in stage 1: the unlisted-path test is synthetic).
- A criterion that cannot be measured in-repo must print `NOT VERIFIABLE`, never `PASS`: A7 forbad a
  pass without a measurement, and C3 demonstrates it.

## Not verified

Anything in MyKinsta (thread-limit events, APM); stages 2–4 did not exist yet at the close of the turn.
