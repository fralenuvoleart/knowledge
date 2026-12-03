---
id: "c9e16d07-d6c9-44ec-b3b6-27896e623f7b"
title: "kinsta-logs performance report — 21 Nov 2026 code-and-analysis review (relations gate, population mixing, monolith)"
description: "Third review of the kinsta-logs skill, against the 21 Nov 2026 pbservices.ge PDF: architecture assessment (perf_exec.py monolith, duplicated helpers, sys.path), verified analysis defects (17.6% vs 21.7% arithmetic, 153 \"page requests\" mixing scanners, bot-only capacity warning), and a three-step fix order led by a relation-checking gate."
status: "active"
created_at: "2026-11-21T10:38:33.249Z"
updated_at: "2026-11-21T10:38:33.249Z"
content_hash: "b0a20a833fd905913dfa0559962a7c208fefda8418d7f204a142c6f902421e32"
source_paths:
  - ".agents/skills/kinsta-logs/scripts/perf_exec.py"
  - ".agents/skills/kinsta-logs/scripts/perf_analyze.py"
  - ".agents/skills/kinsta-logs/scripts/log_store.py"
  - ".agents/skills/kinsta-logs/scripts/perf_metrics.py"
session_ids:
  - "cc7df8e2-9319-422e-8198-3a6c13d82719"
memory_body_ids:
  []
---

# kinsta-logs performance report — 21 Nov 2026 review

Status: **review only (21 Nov 2026); nothing implemented, no fix approved.** Sample: `~/Documents/Reports/pbservices.ge/kinsta-logs/PDF/report_pbservices.ge_live_20261121*_performance.pdf` — 20 pages, Typst 0.15.1, built 21 Nov 18:32. The skill's own suite was run green (812 assertions in 41 test files), so every defect below is a gap the tests do not cover.
Earlier passes on the same skill: 14 Nov `93c10d19-531f-4029-9f89-b3630fa1cd63`, 17 Nov audience review `75c81620-5098-456c-881a-25aa7858a6db`, beacon schema `0c610373-6850-42b8-a197-f3d43f2bccfc`.

Verdict given: engineering is sound, the analysis is not yet signable. The plumbing (one parse → every figure, config-driven signals, recorded input hashes + git commit, `rebuild.py` reproduction, honest "not verifiable" / "Not verified" sections, n on every RUM tile) is the part to preserve. The weak layer is where numbers are **combined** and where prose is **rendered**.

## Architecture assessment (the maintenance risk)
- `perf_exec.py` is 2,337 lines, 107 functions, touched by 31 commits; every new report section lands there. `rum.summarize()` alone is 443 lines. This is where maintenance will hurt first.
- Formatting helpers are copied rather than shared: `_num` in six modules (two with different defaults), `_ts` in four, `_cell` in three.
- Thirteen modules reach the shared engine via `sys.path.insert` arithmetic instead of an installed package — works, brittle.
- Extensibility is inverted: a new signal is a JSON edit (good), a new report section means editing the monolith (poor). The render layer is not small enough to stay honest.

## Analysis defects verified against the run data
1. **Card contradicts itself.** "98.2 s is 17.6% of the day's 453.2 PHP seconds" — 98.2 ÷ 453.2 = **21.7%**. The 17.6% is the share of the 79.9 s left after #25's 41 requests are set aside. Valid number, wrong numerator. The validator passed it because 17.6 appears somewhere in the cited object: **provenance is not arithmetic**.
2. **"153 page requests" is not 153 page requests.** Composition: 109 pages (47.1 PHP s) + 40 scanner probes (49.6 s) + 3 files + 1 REST call. The headline roughly doubles the real page cost; two of the three top actions are scanner traffic, and the third (#25, 18.3 s) is a subset of the same 153.
3. **Capacity warning is entirely bot traffic.** All 16 concurrent requests at peak (`2026-11-20 09:38:28Z`, limit 8) are scanner paths (`/netlify.toml`, `/terraform.tfstate`, `/terraform.tfstate.backup`, `/terraform.tfvars`, `/wp-config.php.old`), all classified "likely bot" — from a population the skill excludes from every performance figure.
4. **Page 2 contradicts itself in one tile.** "95% of pages within 1.1 s" with driver "The slowest 5% take 0.8 s–0.8 s": the driver prints min–max of per-page-type p95s when only one type qualifies.
5. **Beacon loss is flagged but never explained.** Header: "Visitor data 82% complete"; appendix: "49 of 2,486 missing (2.0%)." Both true, neither reconciles. Seven-day delivery is 82.3% because 3,690 of 20,846 posts failed — **3,485 were 404s on the old `wp-content/plugins/fralenuvole/core/debug/beacon-receiver.php` on 16–17 Nov** (16 Nov 709, 17 Nov 2,780), peak hours 17 Nov 08:00–12:00 UTC. The incident is absent from the findings register, and the anomaly table still says "very sure" for paid abandonment computed on the views that arrived, not the 18% that did not.
6. **Machine prose escapes the readability gate.** "62% from the most common browser. **a** likely bot on a datacenter network." The reviewer only sees the analyst's file, not the templates.
7. **One headline mixes two populations**: a 7-day browser figure and a 1-day server figure — labelled, but the reader has to parse it.

## Fix order proposed
1. **Check relations, not just numbers.** When prose says "X is N% of Y", compute N from X and Y, or force the `{ID}` placeholder. This is the only systemic cure for the 17.6 class of error.
2. **One population per word.** Split the 404 signal into visitor pages vs scanner probes, drop the combined 98.2 s from the summary, merge the two scanner actions.
3. **Decompose beacon delivery by day and receiver path**, name the 16–17 Nov loss, mark the affected RUM days; then "very sure" verdicts can be read for what they are.

Secondary (architecture): split `perf_exec.py`, share the formatting helpers, install the engine instead of `sys.path.insert`.

## Why this matters beyond one report
A CFO finds "0.8 s–0.8 s" or "17.6% of 453.2" in two minutes and discounts the rest of the document. The improvement that buys the most trust is not more metrics but a validator that checks the arithmetic of a sentence, not merely the existence of its operands.
