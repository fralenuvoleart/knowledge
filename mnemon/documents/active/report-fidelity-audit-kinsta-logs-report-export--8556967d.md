---
id: "8556967d-e692-4023-b06b-f62afe2c1efc"
title: "Report fidelity audit — kinsta-logs + report-export inputs disagree (Nov 2026)"
description: "Independent verification of the two report-producing skills: six defects that change what the numbers say (mixed PHP/total timing, non-overlapping error window, UTC vs local filenames, dropped PDF title), one credential crash path, the 18-section skill-doc gap, and the cross-skill style/chart inconsistency with a fix order. Both skills work; their inputs do not agree."
status: "active"
created_at: "2026-11-09T04:59:35.323Z"
updated_at: "2026-11-09T04:59:35.323Z"
content_hash: "ca00208fa621a4b92f576bb0e3a2d31664c08eaeca964074b927ae8ff59fb05d"
source_paths:
  - ".agents/skills/kinsta-logs/scripts/log_classify.py"
  - ".agents/skills/kinsta-logs/scripts/perf_metrics.py"
  - ".agents/skills/kinsta-logs/scripts/build_report.py"
  - ".agents/skills/kinsta-logs/scripts/build_performance_report.py"
  - ".agents/skills/kinsta-logs/scripts/perf_analyze.py"
  - ".agents/skills/kinsta-logs/scripts/orchestrator.py"
  - ".agents/skills/kinsta-logs/scripts/sheets_client.py"
  - ".agents/skills/kinsta-logs/SKILL.md"
  - ".agents/skills/kinsta-logs/config/defaults.json"
  - ".agents/skills/report-export/scripts/md_to_typst.py"
  - ".agents/skills/report-export/SKILL.md"
  - "seo/report/build_report.py"
  - "seo/tests/test_skill_docs.py"
  - "seo/check.sh"
session_ids:
  - "f8220283-7201-44bf-b39f-1927c4504fb4"
memory_body_ids:
  []
---

# Report fidelity audit — kinsta-logs and report-export

Independent verification pass over the two report-producing skills against the real 9 Nov run
(`runs/live-2026-11-09_004548/`), the shipped reports, and direct script runs. Follows the
kinsta-logs implementation records `aa469dca-ea57-48de-a683-f10f9a771205` (stage 2–3),
`0a6e5145-7e64-4d02-8c6e-a792563b5d58` (stage 3 register) and
`345c656b-967c-4972-87f6-ce3e7b9647e9` (stage 2 signals + stage 1 review); those records cover the
metric/signal/register layers and stand unchanged. This pass is about what the *reports* claim.

**Verdict:** both skills run and neither crashes on real input; `bash seo/check.sh` → **ALL GREEN**
(40 test files, 0 failures, both skills' suites included). Typst export of the real report produced a
561 KB PDF with no warning. But six defects change what the reports say, and the delivery layer is
well built while the input it receives is inconsistent. Nothing was changed in this pass.

## Defects that change the numbers

| # | Defect | Severity | Evidence |
|---|---|---|---|
| 1 | "Response time" mixes two measurements, then drops fast requests | high | `log_classify.py:177` scans the last three tokens for a number: that is the **PHP** time when present, the **total** time when the upstream field is `-`. `if rt > 0.001` (line 183) then discards every 1 ms request. Over the 9 Nov log: 2053 PHP requests (avg PHP 0.358 s) + 5947 non-PHP (avg total 0.001 s). Report prints avg **0.285 s**; true avg total over all 8000 requests is **0.093 s** |
| 2 | "Response Time" column of *Slowest individual requests* is PHP time, not response time | high | Report shows `/zh/wedding-georgia-zh` = **1.911 s**; raw line total **1.912**, php **1.911**. A request slow while waiting outside PHP would not appear at all — the exact confusion `perf_metrics.py:8` warns about |
| 3 | Error section covers a different day than the traffic; only a range table says so | high | Same report says "Last 24 hours · 20 error lines" while its Time Period table gives access **08 Nov 00:46 → 09 Nov 00:45** and error **07 Nov 01:34 → 07 Nov 22:49**: zero overlap, errors 26 h older than the claimed window |
| 4 | One run writes files under two clocks, 8 h apart | medium | Run dir and performance report use UTC (`orchestrator.py:167,284`); management report uses local (`build_report.py:443`). Real run: `live-2026-11-09_004548` → `..._202611090847.md` next to `..._202611090046_performance.md` |
| 5 | `metric:stalls` hits counted from `long_requests` | medium | `build_performance_report.py:54`, `perf_analyze.py:192`: long requests are a superset of stalls, so a stall finding's pre-fix hit count can over-count |
| 6 | PDF title loses site and environment | medium | `SKILL.md:181` passes `--title "Kinsta Log Report"` and `md_to_typst.py:412` drops the first H1, so `# Kinsta Health Report - pbservices.ge (live)` is deleted. Verified with `pdftotext`: the PDF starts at `Kinsta Log Report` |

## Robustness

- **Credential failure kills a run after the fetch.** `sheets_client.access_token`
  (`sheets_client.py:63`) raises `CalledProcessError` on a rotated/invalid key, not `SheetUnavailable`
  (reproduced with a fake key). The orchestrator only catches `SheetUnavailable`
  (`orchestrator.py:63`), so a stale credential aborts the whole run *after* the logs are downloaded —
  the case the docstring claims to survive.
- **`default_environment` in `config/defaults.json` is unreachable**: `orchestrator.py:229` tests
  `not args.env`, but `--env` defaults to `"live"`.
- **Blanket "pending" rewrite**: `build_report.py:434` rewrites *any* table cell containing "pending"
  to `✅ Keep`, not just bot-verdict cells.

Verified good: atomic writes, chart markers, `validate_report.sh`, `verify_urls.py`, and the dashboard
validator all pass on real output; a fresh dashboard build from the existing run validates clean.

## Skill-doc contract

`seo/tests/test_skill_docs.py` enforces an 18-section contract but globs `seo-*/SKILL.md` only, so
`kinsta-logs` and `report-export` are the only two skills exempt. `report-export` happens to miss zero
(it merges `## Scope & Audience`); `kinsta-logs/SKILL.md` misses **9 of 18** (`## Requires`,
`## Data Sources`, `## Workflow`, `## Determinism`, `## Output`, `## Fallbacks`, `## Related / Delegation`, …).
Instruction drift too: Step 2 says to open `context.json`, but `analyze_logs.py` writes
`{ts}_context.json` and the path lives under the `context_path` key in `.run_state.json` (confirmed in
the real run state).

## Consistency: report-export is right, its producers are not

Sound in the delivery half — one theme for all 14 skills, one converter, a documented chart contract
(`pie · pies · line · row`, semantic colours, log scale), dashboard blocks validated by
`report_blocks.py`, a WeasyPrint fallback that degrades charts to tables of the same numbers, tests.
The gap is upstream and unchecked:

- **Charts are used by 1 of 14 skills.** Only `kinsta-logs` emits ` ```chart ` blocks;
  `seo/report/build_report.py` emits tables and prose only (its README says so, `seo/README.md:231`).
- **The `## <emoji> Title` rule holds for 13 of 14 skills' output** but not the reports themselves: the
  SEO report has 12 sections and zero emoji; the management report has **3 H1s** and 7 of 12 H2s
  without emoji; the performance report is 6 of 6 with emoji. Same skill, same run, two styles.
- **The injected performance block is a bullet list**, not a table, and carries no units
  (`- **C1** … **PASS** (measured 1.944, target < 10)`) — against report-export's own readability rules.
- Nothing at the delivery layer enforces any of this: `md_to_typst` accepts whatever it gets, and the
  only style gates are per-skill (`audit.sh`, `validate_performance.py`), so consistency depends on each
  producer remembering.
- Not a code bug: the stale artifact `report_pbservices.ge_live_202611090046_performance.md` fails
  today's `validate_performance.py` ("missing sections: 📋 Summary, 💡 Insights") because it predates the
  section rename; a current build passes.

## Fix order

1. **Timing defects 1 and 2** — pick one field, name it in the header, drop the `> 0.001` filter or
   label the column "PHP time". This is the number a manager reads.
2. **Defect 3** — when the access and error windows do not overlap, say so in a sentence, not only in a
   two-row range table.
3. **Defect 6** — pass `--title "Kinsta — <site> (<env>)"` or keep the first H1. One line, visible in
   every PDF.
4. **Credential fallback** — wrap token acquisition in `SheetUnavailable`. One `try`.
5. **Decide on the style rule** — either raise the 13 DIY SEO producers to rules 1–3 (cheapest path:
   emit ` ```tiles ` and ` ```chart ` from numbers `build_report.py` already has) or relax the rule in
   `report-export/SKILL.md`. Today it is written for everyone and enforced for one.

## Caveats

No fresh live Kinsta fetch was run; every number comes from the existing 9 Nov run, the shipped reports,
and direct script invocation. Not verified: whether defects 1–2 reproduce on another site's log, and
whether the two-clock split (defect 4) affects any artifact other than the run directory name and the two
report filenames.
