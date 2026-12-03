---
id: "93c10d19-531f-4029-9f89-b3630fa1cd63"
title: "kinsta-logs performance report — review of 14 Nov 2026 sample, defects found and proposed order (not yet approved)"
description: "Review of the kinsta-logs skill against the pbservices.ge 14 Nov 2026 performance report (MD/PDF): 8 verified defects, the RUM/beacon gap, and the proposed fix order. Proposal only; nothing implemented."
status: "active"
created_at: "2026-11-16T08:23:26.903Z"
updated_at: "2026-11-16T08:23:26.903Z"
content_hash: "2aeffd668e759571007989929206150e3798e35807b619dcf0244523bb78e8b3"
source_paths:
  - ".agents/skills/kinsta-logs/SKILL.md"
  - ".agents/skills/kinsta-logs/scripts/fetch_logs.sh"
  - ".agents/skills/kinsta-logs/references/kinsta-api.md"
  - ".agents/skills/kinsta-logs/scripts/perf_exec.py"
  - ".agents/skills/kinsta-logs/scripts/perf_metrics.py"
  - ".agents/skills/kinsta-logs/scripts/perf_report.py"
  - ".agents/skills/kinsta-logs/scripts/access_appendix.py"
session_ids:
  - "47bf43e7-28c6-49ae-bafe-23926e3462e7"
memory_body_ids:
  []
---

# kinsta-logs performance report — review of the 14 Nov 2026 sample

Status: **review and proposal only (16 Nov 2026); nothing implemented, no plan approved yet.** The user asked for a review of the kinsta-logs skill and for RUM-analysis improvements. Sample reviewed: `~/Documents/Reports/pbservices.ge/kinsta-logs/MD/report_pbservices.ge_live_202611141107_performance.md` and its PDF (14 pages). `./check.sh` ended ALL GREEN, so the defects below are gaps the tests do not cover, not failing tests.
Related records: beacon RUM schema and findings `0c610373-6850-42b8-a197-f3d43f2bccfc`; peak-table/session rules `81010414-9d22-47a3-aa5c-947fbe6c2a62`; Key events placement `de581059-7f7f-480e-8749-59b0edece312`.

## Strengths worth preserving
- Every claim must cite a row ID from the run; the build refuses a claim without one.
- Numbers are checked against cited data; the findings register keeps history across runs ("closed findings that came back").
- The "Not verified" section is honest about what logs cannot show.

## Defects verified in the sample
1. **Headline speed metric mislabelled.** "99% of pages built in 1.2 s" is computed over all 2,889 PHP requests (404s, ajax, REST included). Real pages are only 374 (about 4, blog 10, home 65, post 209, service 86 — see "Latency by page type").
2. **Action 2 wrongly "new".** "Answer credential-file probes" is the same 27 requests as finding #9 "Missing static files" (Sheet status Done). The analyst file has `finding_id: null` and the build does not cross-check against the signal-to-finding map (the report itself lists #9 under "Closed findings that came back").
3. **Cache log covers ~2 h of 19 h.** `fetch_logs.sh` fetches access 8000 lines (18.8 h) but cache only 1000 lines (08:58–11:06). The API ceiling is 20,000 lines (`references/kinsta-api.md`). Five of 7 open P0/P1 rows say "not measured from logs" because `findings-map.json` has no cache metric, including "Cache Bypasses" although the cache log shows 67 BYPASS.
4. **Body is 6 pages**; SKILL.md promises ≤3. Insights cards take pages 4–6.
5. **"Open high-priority tasks" cells are cut mid-sentence** ("A 16…", "s…").
6. **"Analytics (Kinsta API)" appendix has no time window** (118,849 2xx next to an 8,000-request log) — breaks the rule that every figure carries its window.
7. **Noisy trend labels**: "▲ 0 s vs last run (worse)" on 1.244 vs 1.245 s; "(better)" on 1 vs 1 request; "Blog pages are slowest" on 10 requests; with 4/10 requests the "95% under" column equals the maximum. Needs minimum-sample and minimum-delta floors.
8. **Chart vs Key events disagree**: the bot line peaks at 515 requests/hour (vs ~50 normal) while Key events says "No traffic spike". The count matches SevallaCacheWarmer's 572 requests (own warmer), which also tops "Top visitor IPs" as if a visitor (the `::1` row is labelled "this server itself", the warmer's IP is not).

## Real-user speed gap
Only real-user source today is Chrome UX Report via `field_speed` (config: homepage only, mobile, 28 days, free PageSpeed quota ~100 queries/day often exhausted). The beacon logs (`beacon-YYYY-MM-DD.tsv`) cover the same window as the server logs: local pbservices files showed 94.7% of views finished, median 1.3 s, p75 2.7 s. Proposal: add the beacon as a real-user source — server time next to visitor time, split by country/mobile/browser, abandon rate, JS errors. Open decision (not yet checked): how the report fetches the beacon file from the live server (see doc 0c610373 for remote path and access method). The beacon also needs Core Web Vitals first; `ms_since_page_open` is not LCP/INP/CLS.

## Proposed order (awaiting user approval; user was asked whether to get a delivery plan with acceptance checks for items 1–3)
1. Headline metric over page requests only, plus a gate that blocks mislabelled metrics.
2. Build check that an action's `finding_id` matches the finding its evidence maps to.
3. Fetch more cache lines; map cache findings to real metrics.
4. Beacon as real-user source (after it gets Core Web Vitals).
5. Layout fixes: 3-page body, cut-off cells, Analytics window, trend-label floors, own-warmer exclusion from visitor tables and spike narrative.
