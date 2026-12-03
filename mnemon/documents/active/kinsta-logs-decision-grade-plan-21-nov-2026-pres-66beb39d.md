---
id: "66beb39d-211c-457b-aff3-20ab8a15517d"
title: "kinsta-logs — decision-grade plan (21 Nov 2026): presentation layer, honesty gates, view-level joins"
description: "Fourth review of the kinsta-logs skill plus the user-requested five-phase plan to move the report from trustworthy operations report to decision-grade: one vertical-rhythm owner + geometry test, FDR on anomalies, feasibility gate, four view-level joins, consolidation. Status: proposed, four decisions awaiting owner approval."
status: "active"
created_at: "2026-11-21T13:52:29.252Z"
updated_at: "2026-11-21T13:52:29.252Z"
content_hash: "4ba14c75d1335cc9427da8e2ae7dc923feadd97169e66a2cde21d90ec254ad32"
source_paths:
  - ".agents/skills/kinsta-logs/SKILL.md"
  - ".agents/skills/kinsta-logs/scripts/perf_exec.py"
  - ".agents/skills/kinsta-logs/scripts/perf_common.py"
  - ".agents/skills/kinsta-logs/scripts/perf_rum_section.py"
  - ".agents/skills/kinsta-logs/scripts/perf_server_events.py"
  - ".agents/skills/kinsta-logs/scripts/perf_metrics.py"
  - ".agents/skills/kinsta-logs/scripts/perf_analyze.py"
  - ".agents/skills/report-export/scripts/md_to_typst.py"
  - ".agents/skills/kinsta-logs/scripts/tests/test_actionable.py"
session_ids:
  - "ea334797-2d1a-4098-b786-f0cf27346971"
memory_body_ids:
  []
---

# kinsta-logs — decision-grade plan (21 Nov 2026)

Status: **plan proposed, nothing approved; four decisions were put to the owner and are still open.** Sample: `/home/francesco/Documents/Reports/pbservices.ge/kinsta-logs/PDF/report_pbservices.ge_live_20261120_performance.pdf` (21 pages, build `2820ab76`). Skill suite green during the review (`check.sh` ALL GREEN, 44 test files / 839 assertions).
Earlier passes on the same skill: 14 Nov `93c10d19-531f-4029-9f89-b3630fa1cd63`; 17 Nov audience review `75c81620-5098-456c-881a-25aa7858a6db`; 21 Nov code-and-analysis review `c9e16d07-d6c9-44ec-b3b6-27896e623f7b`. This record covers what changed after that review and the new forward plan.

## Verdict in three lines
- **Engineering:** proud of the pipeline (perf_exec.py down to 1,478 lines, split into `perf_common` 443 / `perf_rum_section` 558 / `perf_server_events` 74; one parse feeds every figure; 839 assertions; input-hashed builds). Not proud of the **presentation layer**: two layers own vertical rhythm (Markdown→Typst converter and the Typst theme), and no test checks rendered geometry — unit tests assert strings like `#v(6pt)`, so a theme override can silently undo them.
- **Analysis:** more trustworthy than the 21 Nov sample — the 17.6 vs 21.7 share error, the merged "153 page 404s" and the beacon-delivery rates are gated or fixed. Still not signable as analytics: the share gate is narrow (adjacent numerator/denominator only), "very sure" ignores the ~17.7% missing beacon posts, and page 1 links an anomaly to a cause-titled finding without saying which.
- **Presentation:** page 1 is enterprise-ready; the appendix is for engineers. Layout is verified by eye, not by the gate.

## Presentation defects found and fixed in this round
- **Sort rule was violated.** "no referer" was appended after the sorted referer list, bypassing the sort; the note claimed every group was sorted by requests. Fixed: "no referer" joins the list before sorting (scanner table 67 no-referer / 1 magento; page table 56 / 9 / 2 / 2). Test added: `test_referer_rows_are_sorted_by_requests` in `.agents/skills/kinsta-logs/scripts/tests/test_actionable.py`.
- **Blank "… total" rows removed** (the "38 distinct URLs", "4 distinct clients" filler rows); those counts moved into the note: "68 requests across 38 URLs from 4 clients; the busiest URL had 2".
- Rebuild reproduced the same build ID after the fix (`hash_match True`), so the determinism claim holds across a presentation change.

## Where the report stops short of "top-notch" (analysis, not arithmetic)
One source at a time is described well; two sources are never joined. The beacon already has `view_id`, load time, form events and JS errors — the joins are possible with no new data source.
1. **Speed → conversion, observed.** "Leads at risk" is currently modelled (abandoned views × site conversion rate). Bucket views by load time and count actual form starts/submits; replace the only modelled business number on page 1 with a measured one and show where the cliff is.
2. **JS error → abandonment.** Error rate (1.1% of views) and abandonment (2.7%) are computed on the same `view_id` but never compared; the difference between views with and without an own-code error is the cost of the WordPress interactivity error.
3. **Paid → cache → speed → abandonment.** Paid views abandon 5.1% vs 1.2% and load 2.9 s vs 2.0 s; finding #19 says every `gclid` creates a new edge cache key. A top-paid-landing-page table with origin cache status, LCP, abandonment and form starts would be the most valuable page — but the edge half is invisible from Kinsta and must be labelled as such.
4. **Bot cost, not bot count.** Bots are 46.5% of requests ranked by requests; scanner 404s are known to cost 90 PHP seconds. Rank bot categories by PHP seconds and cache misses instead.
5. **One page-health list for content owners.** Views, abandonment, LCP, JS errors, 404s and form starts are split across sections and page types; a ranked worst-pages list with one example URL each is what a content owner can act on.

## The plan (five phases, each shipping independently, each proved by a command)
**Phase 1 — presentation foundation (first).** Converter stops emitting `#v(...)` and emits a semantic `#ui-quote(lead:)`; the theme owns all margins; stacked `>` notes become paragraphs of one quote. Visual geometry test renders a fixture (paragraph, quote, two stacked notes, heading lead, quote + table title, 6-column table with short "Count" header) to PDF and asserts box gaps and no overlap. Page 1 finding label becomes "Paid visitors · open finding". Criteria: geometry test `0 failed` and fails on the old fixture; `grep -c '#v(' md_to_typst.py` = 0; `check.sh` ALL GREEN.
**Phase 2 — honesty gates.** Benjamini–Hochberg across anomaly rows, store `q`, "very sure" = `q < 0.01` (some rows will legitimately drop to "likely"); every "leads at risk"/"expected benefit" states measured vs modelled.
**Phase 3 — feasibility before features.** A script reads the 30-day store and prints cells, counts and confidence intervals for each proposed join; a join is built only if each cell has ≥ 200 views and ≥ 10 conversions (thresholds to confirm). A failed join ships as "not measured, because n = …", never as a chart.
**Phase 4 — the joins that pass.** Speed→conversion (28 days, Wilson intervals), JS error→abandonment, paid→origin cache→speed→abandonment by landing page, bot cost by PHP seconds, page-health list with raw columns and no invented composite score. Each join computed once in `rum.py`/`perf_metrics.py`, stored in the context, never recomputed by the template.
**Phase 5 — consolidation.** A short "Connections" section stating one chain per finding with its numbers; page-1 actions re-ranked by observed loss; the 7-day visitor window and the 28-day join window labelled side by side, never mixed.

## Honest limits stated with the plan
- The view-level joins may fail on sample size (5,504 views but only 13 form successes in 7 days); the curve may be noise, in which case the model stays and is labelled.
- Edge cache is invisible from Kinsta: the paid chain can only prove the origin half.
- FDR will demote rows the owner has been reading as "very sure" — that is the point.
- 28-day join figures must never be compared with one-day server figures.
- Correlation is not cause: a join table says "observed together" unless a log line links the two.

## Open decisions (awaiting the owner)
1. Presentation first, before any new section. 2. A labelled 28-day window for the joins instead of 7. 3. Page 1 uses "open finding", numbers stay in the appendix. 4. A join that fails the sample test ships as "not measured", not as a chart.
