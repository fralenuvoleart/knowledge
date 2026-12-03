---
id: "e3925a5e-ea2a-4c34-bb3b-d3269a77cc33"
title: "kinsta-logs comprehensive skill audit — hardcoded config values, three URL classifiers, dead code (Nov 2026)"
description: "Full architecture audit of the kinsta-logs skill after commit 8913898 (config-driven 30-min burst): 7 stale fallbacks, three overlapping URL classifiers, hardcoded user-decided numbers, dead fields, stale docs, terminology splits, and the P0–P3 fix plan."
status: "active"
created_at: "2026-11-13T04:27:09.671Z"
updated_at: "2026-11-13T04:27:09.671Z"
content_hash: "e1612c57ad996347ba723d15210ccce7fb1684128ca4d4ee8f9a7cbc37c61cc9"
source_paths:
  - ".agents/skills/kinsta-logs/scripts/build_performance_report.py"
  - ".agents/skills/kinsta-logs/scripts/perf_analyze.py"
  - ".agents/skills/kinsta-logs/scripts/perf_exec.py"
  - ".agents/skills/kinsta-logs/scripts/signals.py"
  - ".agents/skills/kinsta-logs/scripts/perf_metrics.py"
  - ".agents/skills/kinsta-logs/scripts/access_appendix.py"
  - ".agents/skills/kinsta-logs/scripts/log_classify.py"
  - ".agents/skills/kinsta-logs/SKILL.md"
  - ".agents/skills/kinsta-logs/references/kinsta-api.md"
session_ids:
  - "76688f4d-76df-416c-95e9-724d4410a4ef"
memory_body_ids:
  []
---

# kinsta-logs comprehensive skill audit

Verdict from the audit the owner requested after commit `8913898` (30-minute burst window, peak merged
into Spikes & Bursts): the skill is functionally sound — run, report and gate all pass — but it carries
dead code from the retired health report, three overlapping URL classifiers, hardcoded numbers that belong
in config, and stale docs. Nothing breaks today's report; everything below is where it will break or already
reads inconsistently. Builds on `d9563418-e2c7-473d-89f6-9650a6b81636` (post-merge cleanup audit),
`8556967d-e692-4023-b06b-f62afe2c1efc` (report fidelity audit) and `069fadab-b231-4086-827b-b89a8b05c5d9`
(live register state); those stand unchanged. Nothing in this audit has been implemented yet — the owner
was asked to choose which of P0–P3 to run.

## 1. Errors and regressions

- **Stale `or 10` fallbacks (7 places).** `build_performance_report.py:260`, `perf_analyze.py:209`,
  `perf_exec.py:90/182/324/441/585`. If a profile ever lacks thresholds the code falls back to 10 s while
  config now says 3 s — and the burst line falls back to 10 minutes while config says 30. A missing config
  silently reverts to the old, wrong numbers.
- **Orphaned signal burst.** `signals.py:261` still computes a per-signal 10-minute burst nothing reads
  since its one consumer in `perf_analyze.py` was removed. Dead data with a hardcoded window.

## 2. Architectural flaws

- **Three classifiers for "what kind of URL is this?":** `signals._ASSET` (`signals.py:166`),
  `perf_metrics._ADMIN_URI` + `request_side` (`perf_metrics.py:133,137`), and
  `access_appendix._ADMIN_OR_ASSET` + `_is_page_burst` (`access_appendix.py:22,28`). They disagree:
  `request_side` treats a public REST read as front-end; `_is_page_burst` excludes all REST. One source
  of truth is missing.
- **Two slow-detection systems.** `log_classify.py:209,213` flags `rt > 2.0` / `> 5.0` hardcoded;
  `perf_metrics` uses the config thresholds. The first is dead except `slowest_pages`, read by
  `probe_targeted.py:60`.

## 3. Config-driven consistency (user-decided numbers)

Hardcoded where config is the stated rule:

| Value | Where | Should be |
|---|---|---|
| slow 2.0 s / severe 5.0 s | `log_classify.py:209,213` | config (or delete — see §4) |
| concentration min 10 requests, 40 % share | `access_appendix.py:267` | config |
| burst "yes" at 5 %, "single client" at 50 % | `perf_exec.py:581,588,599` | config |
| signal concentration window 10 min | `signals._busiest_window` | config or documented as separate |

`burst_minutes` and the three stall thresholds are already config-driven, but they live in two different
shapes (`thresholds` vs top-level), so there is no single settings schema.

## 4. Redundancy and duplicate work

- **Dead fields computed every run:** `status_ips`, `query_params`, `avg_rt`, `min_rt`, `max_rt`, `slow`,
  `severely_slow`, `high_value_slow`, `top_wasted_urls` in `analyze_access_log` have no reader outside
  `log_classify.py` (grep-verified). Retired health-report machinery still running — duplicate work and
  the source of the stale 2.0/5.0 numbers.
- **Burst computed twice:** `key_bursts` (site-wide, now 30 min) and the orphaned signal burst.
- **Asset regex duplicated:** `signals._ASSET` vs `access_appendix._ADMIN_OR_ASSET`.

## 5. Stale references

- **Skill description** (`SKILL.md:3`) still says "severity-ranked operational health report" — retired;
  this is a performance report.
- **`references/kinsta-api.md:19-20`** still says access is fetched at 3000 lines for ~12–15 h;
  `fetch_logs.sh:42` fetches 8000.
- The `or 10` fallbacks in code (§1).
- "Part 1/Part 2" and "At a Glance" framing survives in `conciseness-directives.md` and
  `analyst-rules.md` (the latter marks it history, the former does not).

## 6. Coherence and congruency of numbers

- The attribution table now reconciles with the cards (the `claimed_*` fix holds).
- **Two time windows with no on-page distinction:** Key events says "607 requests in 30 minutes"; a
  finding card can still say "93.1 % arrived in the ten busiest minutes". Both true, but a reader sees two
  "burst windows" with no explanation.

## 7. Terminology

- **"request" vs "server request":** summary says "no server request took longer than 3 s", tiles say
  "requests over 3 s", "slowest request".
- **"status codes" vs "response status":** header "Status codes and errors" vs charts "Response status".
- **"home browser / crawler / AI assistant"** (Who column) vs **"visitor / bot / assistant"** (audience
  split). Two vocabularies for one split.

## 8. Fix plan (prioritized, not yet approved)

**P0 — correctness and de-duplication**
1. One URL classifier used by `signals`, `perf_metrics`, `access_appendix` (delete `_ASSET` and
   `_ADMIN_OR_ASSET`; keep one function returning a single label).
2. Delete the dead `access_data` fields and the hardcoded 2.0/5.0 slow detection, keeping only
   `slowest_pages` + `status_urls` for the probe.
3. Replace every `or 10` fallback with the config value from one place.

**P1 — make user-decided numbers config**
4. Move concentration thresholds (10 req / 40 %), burst thresholds (5 % / 50 %), and the signal
   concentration window into `defaults.json` + site override, read once.
5. One settings schema (a single `metrics` object) so "what the owner decides" is one list.

**P2 — docs and terms**
6. Fix the SKILL description, `kinsta-api.md` line counts, and the `or 10` mentions.
7. Pick one term for each pair in §7 and enforce in the validator.
8. Document the two windows (site burst 30 min vs per-signal concentration 10 min) in one line under the
   tables.

**P3 — tests that pin it**
9. A test asserting the classifiers agree; a test failing if a dead field is read; a test failing if a
   share is hardcoded outside config.
