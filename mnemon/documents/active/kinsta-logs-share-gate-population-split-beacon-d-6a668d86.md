---
id: "6a668d86-f034-45a6-8060-a37cd92078fb"
title: "kinsta-logs — share gate, population split, beacon delivery days, renderer split: implementation of the 21 Nov 2026 fix plan"
description: "What was actually built after the 21 Nov 2026 kinsta-logs review: computed-and-checked PHP shares, disjoint 404 populations, beacon delivery by day/path, template prose fixes, perf_exec split into perf_common/perf_rum_section/perf_server_events, and the report-export column_specs width fix. Final gate ALL GREEN, build ade92796."
status: "active"
created_at: "2026-11-21T12:05:13.990Z"
updated_at: "2026-11-21T12:05:13.990Z"
content_hash: "5a5ce88997c0f9438b981a1a7aee0b8c7c97c4599ad1d73bdb695f9c3f4f90ea"
source_paths:
  - ".agents/skills/kinsta-logs/scripts/perf_common.py"
  - ".agents/skills/kinsta-logs/scripts/perf_rum_section.py"
  - ".agents/skills/kinsta-logs/scripts/perf_server_events.py"
  - ".agents/skills/kinsta-logs/scripts/perf_exec.py"
  - ".agents/skills/kinsta-logs/scripts/signals.py"
  - ".agents/skills/kinsta-logs/scripts/build_checks.py"
  - ".agents/skills/kinsta-logs/scripts/tests/test_share_gate.py"
  - ".agents/skills/kinsta-logs/scripts/tests/test_populations.py"
  - ".agents/skills/kinsta-logs/scripts/tests/test_beacon_delivery_days.py"
  - ".agents/skills/kinsta-logs/scripts/tests/test_template_prose.py"
  - ".agents/skills/report-export/scripts/md_to_typst.py"
session_ids:
  - "7c912745-2489-40d4-b412-37f030c39c5e"
memory_body_ids:
  []
---

# kinsta-logs — the 21 Nov 2026 fix plan, implemented

Status: **implemented, gate ALL GREEN (2026-11-21), build `ade92796`, 21 pages.** Skill repo
`~/code/automations`, skill `.agents/skills/kinsta-logs/`.
Deliverables: `~/Documents/Reports/pbservices.ge/kinsta-logs/MD/report_pbservices.ge_live_20261120_performance.md`
and the matching PDF (1,133,068 bytes).

This closes the review in `c9e16d07-d6c9-44ec-b3b6-27896e623f7b` (which named the defects and a
three-step fix order of relations gate → population split → monolith split; at that time nothing was
implemented). Extends the earlier accuracy gates in `37a249e0-6522-4288-add7-38d6dd739aea` and the
layout conventions in `7eb3246b-2a06-4807-a432-dec1c5216936`.

## The headline number changed, by design

The old "153 page 404s / 98.2 s / 17.6%" no longer exists. It is replaced by three **disjoint**
populations, each its own action:

| Population | Count | PHP time | Share |
|---|---|---|---|
| page 404s | 109 | 47.1 s | 10.4% |
| scanner 404s | 68 | 90.0 s | — |
| `/null/` links (41 requests, 38 distinct URLs) | 41 | 18.3 s | — |

They previously overlapped: the 41 `/null/` requests were a subset of the 153, and two of three top
actions were scanner traffic presented as page cost.

## What now holds

1. **Shares are computed, then checked.** Signals carry `php_share` and `php_total_s`. A build check
   recomputes an adjacent "`X [unit], N% of Y [unit]`" pair and fails on mismatch. It deliberately
   skips a pair whose units disagree — a request count beside PHP seconds is not a share.
   **Known limit (in the docstring):** only an adjacent numerator/denominator pair on one line is
   judged; a share whose numerator sits elsewhere is left to the citation pool, not verified.
2. **One population per word.** `page-404-via-php` counts `page` rows only; the new
   `probe-404-via-php` counts scanner 404s. The overlap gate compares actual row sets — the old
   text-based exemption (matching a ranking mention) is gone, and a test that had hidden the lost
   finding link was fixed rather than kept.
3. **Beacon delivery by day and path.** 16 Nov lost 19.2%, 17 Nov lost 51.6%, and the retired
   receiver path lost 3,668 of 9,062 posts. The top Data line names the worst day; the anomaly table
   states that its rates rest on the posts that arrived.
4. **Template prose.** "A likely bot…" is a full sentence; the p95 tile no longer contradicts itself
   (`0.8 s–0.8 s` gone); page 1 names findings instead of `#19`; the header states both windows
   (20 Nov and 14–20 Nov).
5. **Renderer split.** `perf_exec.py` 2,337 → 1,433 lines, with `perf_common.py`,
   `perf_rum_section.py`, `perf_server_events.py` extracted, and one shared `_num`/`_ts` source
   (previously `_num` in six modules, two with different defaults). `perf_common.py` also carries
   `_SEVERITY`, so the duplicated `_SEVERITY` in `perf_exec.py` is now an import.
   Proof of a pure move: rebuild before/after with the footer stripped → empty diff.

## Extra fix outside the plan

A 6-column PDF table squeezed its "Count" header into the "So what" cell. `column_specs` in
`.agents/skills/report-export/scripts/md_to_typst.py` now gives short headers a fixed width (≥ 40 pt)
in five-plus-column tables, with a test. This is a report-export-wide behaviour, not kinsta-logs-only.

## Evidence bar used

- `test_share_gate.py` — 0 failed; the wrong share (17.6% over 98.2/453.2) is reported as 21.7%, and a
  count next to seconds yields no share.
- `test_populations.py` — 0 failed; `grep -c "153 page"` → 0, `grep -c "109 page"` → 5.
- `test_beacon_delivery_days.py` — 0 failed; 19.2% / 51.6% / 3,668 lost.
- `test_template_prose.py` — 0 failed; `0.8 s–0.8 s` → 0, page-1 `supports #` → 0.
- `validate_performance.py` → `VALIDATE: ALL PASSED`; `./check.sh` → ALL GREEN (including
  report-export and seo-post-optimize suites).

## Review trail worth keeping

Two independent reviewers ran on the patch. The code reviewer returned `should-fix` with two
blockers — the share gate's numerator and the overlap text exemption — plus one test that hid the
lost finding link; all three were fixed and the re-check returned `clean`. The readability reviewer
returned `clean` on its second pass. `build 2ea2aebd hash_match True` and later
`ade92796 … True` confirmed the PDF was rebuilt from the reviewed tree rather than an earlier build.

## Failure modes seen while doing this (useful when similar gates get added)

- The validator first rejected a correct sentence — `INTERPRETATION FAIL: action 3 why: the number 404
  is not in the data it cites (U:page-404-via-php)` — because the prose said "404" (the status code)
  where the cited object held only counts. Rewording the sentence fixed it; the gate was right to
  demand the cited object contain the number.
- Citation-ID allowlists (`valid_ids` / `valid_ids_v2` in the prose checker) enumerate every
  addressable object: events, correlation, clusters, slowest rows, burst `B1`, criteria, signals
  `S:`, findings `F`, plus v2's `AUD`/`CAP`/`COV`/`FIELD`/`RUM`/`FORM`, `A1…` anomaly rows and `LAY`.
  A new section type must be registered there or its citations are unverifiable.
- Row-index bookkeeping: `load_ranking(rows, finding_rows, order, check)` credits each row once, to
  the first finding in `order`, and `check(finding, indices)` raises when a credited index does not
  point at the request the finding's signal matched — a shifted index otherwise prints one number in
  the cards and another in the table.
