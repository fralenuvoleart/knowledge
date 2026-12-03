---
id: "bc1d2e68-7eeb-48af-8891-2981ff9a81e6"
title: "kinsta-logs — four correctness fixes for the 2026-11-13 performance report, implemented and proven"
description: "Implementation record of fixing the four defects diagnosed in fe6affe4: index-proof guard in the PHP-time ranker, metric wired into criteria rows, orchestrator raising SystemExit instead of a false success, pluralisation; test evidence, rebuilt report, the new `kinsta-logs` shortcut, and the deliberate no-commit state."
status: "active"
created_at: "2026-11-13T01:04:48.280Z"
updated_at: "2026-11-13T01:04:48.280Z"
content_hash: "22c8c35eb861571d7ba33df8d759b847ee17899666db05b781df97e41a30d9a8"
source_paths:
  - ".agents/skills/kinsta-logs/scripts/signals.py"
  - ".agents/skills/kinsta-logs/scripts/perf_analyze.py"
  - ".agents/skills/kinsta-logs/scripts/perf_metrics.py"
  - ".agents/skills/kinsta-logs/scripts/perf_report.py"
  - ".agents/skills/kinsta-logs/scripts/perf_correlate.py"
  - ".agents/skills/kinsta-logs/scripts/perf_exec.py"
  - ".agents/skills/kinsta-logs/scripts/orchestrator.py"
  - ".agents/skills/kinsta-logs/scripts/tests/test_row_index.py"
  - ".agents/skills/kinsta-logs/SKILL.md"
session_ids:
  - "cb78ead5-6c0c-4ff3-a708-84e2dee1b0c1"
memory_body_ids:
  []
---

# kinsta-logs — the four correctness fixes, implemented

Status: **implemented, gate green, report rebuilt, not committed** (2026-11-13).

This is the fix half of `fe6affe4-d78b-4483-86e0-555e9e981f8d` (which root-caused the defects
and changed nothing). The report-shape history it sits on is
`2ad6962c-6101-47a9-8319-4624f70bc27c`. Repo: `~/code/automations`, skill
`.agents/skills/kinsta-logs/`.

## What was wrong, and the shape of each fix

**1. The PHP-time attribution table disagreed with the finding cards by 13×.** Indices were written
against the admin-filtered list but applied to the full list. The fix is not "subtract 91": the
ranker now **proves its indices before crediting a row** — for each signal it recomputes the matched
set over the exact list it is ranking and stops the run if the two differ. A wrong index cannot pass
that check, which is why the guard survives future changes to the filter. Crediting stays
first-row-wins; when one finding's rows sit inside another's the split is reported, not refused.

Resulting table (985.1 PHP-seconds in the window):

| Kind of request | PHP-seconds | Requests | Share |
|---|---|---|---|
| #9 Missing static files | 69.5 | 58 | 7.1 % |
| Page URL answered by WordPress with 404 (3 requests, 1.5 PHP-s counted under #25 first) | 48.9 | 64 | 5.0 % |
| #25 Page URLs ending in /null | 1.5 | 3 | 0.1 % |

Two wording lessons are baked in: a row that another finding was credited for first says so in
arithmetic a reader can check ("3 requests, 1.5 PHP-s counted under #25 first"), not "48.9 of 50.3";
and the intro states that values round to 0.1 so parts may differ from the total by 0.1.

**2. A passing measurement was counted as a launched warning.** `focus._metric_seen` matches on
`criterion["metric"]`, which nothing wrote. Criteria rows now carry `metric`. Seen on this run:
**6, 9, 25**; finding 7 is correctly *not* seen, and the lead reads "1 of them showed in this
window" (was 2). The row renders `99 % under 1.5 s (target 2 s)` with a good dot.

**3. The entry point reported success when the performance pass failed.** `orchestrator.perf_pass`
warned and returned `None`, then the entry point printed `✅ Orchestration complete`. It now raises
`SystemExit`, and so does the no-access-log branch (previously a silent skip). The docstrings that
called the pass "best-effort on purpose" were corrected: the section comment now says it stops the
orchestration if it cannot rank its rows. The reusable rule — a pass that cannot prove its numbers
must fail loudly, because a report that quietly omits them reads as complete.

**4. Plural forms.** `1 address`, `1 distinct client IP` — fixed in both the card client line and the
peak-concurrency sentence.

## Evidence

- `perf_analyze.py` on the stored run → `VALIDATE: ALL PASSED`, ranking 69.5 / 48.9 / 1.5
  (was 5.1 / 9.3 / 0.6).
- `scripts/tests/test_row_index.py`: **10 passed, 0 failed**; the same file against the pre-fix tree:
  **8 failed** (all that existed then). `test_signals.py` all green.
- Report rebuilt end to end: `Documents/Reports/pbservices.ge/kinsta-logs/MD/report_pbservices.ge_live_202611130014_performance.md`
  and the matching PDF (15 pages, ~887 KB).
- Test-harness note: these tests are plain `python3` files, no pytest. The failure-is-loud test
  monkeypatches `orchestrator.subprocess.run` to raise `CalledProcessError` and requires `SystemExit`;
  the pre-existing runs directory is used when present, with a synthetic fallback when it is not.

## The shortcut

`kinsta-logs` is on PATH and works from any folder (`cd /tmp && kinsta-logs --dry-run` → exit 0,
prints repo, skill, site, env and the run directory it would create). Without `--dry-run` it runs
Step 1 only (fetch, probe, analyse) and prints the run folder plus the exact next command;
`--site` / `--env` select another target. Discovered by name this session because
`~/.dsh/skills/kinsta-logs` symlinks to `.agents/dsh-skills/kinsta-logs` — no restart needed — and
`~/.dsh/AGENTS.md` lists it in the tool map.

## Deliberately not done

**Not committed.** The touched files already carried ~425 lines of earlier uncommitted work and 27
entries are dirty in that repo, so a commit would ship work nobody asked to ship and would not stand
alone. Fix per file is on disk; offer stands to commit everything under `.agents/skills/kinsta-logs/`
as one change naming both parts.

**Two latent gaps left open, both inert on this run:** the source-page lookup inside a signal can
see rows the admin-IP filter drops (identical output on this data), and the index guard skips a
finding mapped to more than one source. Close them only if a run actually depends on either.
