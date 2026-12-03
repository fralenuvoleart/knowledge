---
id: "87dd9625-7ca6-4479-9b83-1ffda6059ea6"
title: "kinsta-logs performance report — Phase 3 view-level correlations: form starts by load time, abandonment by site script error (Nov 2026)"
description: "First Phase 3 slice of the kinsta-logs performance report: two page-view-level correlation joins (form starts by load time, leaving before load by site script error), the trusted-sets rule that replaced raw form_start, the enough/collecting/not-instrumented sample-state protocol, and the small-sample labelling rule. Includes the numbers that proved the join and the files/tests shipped."
status: "active"
created_at: "2026-11-21T14:45:17.088Z"
updated_at: "2026-11-21T14:45:17.088Z"
content_hash: "1896819fc6fec6d4c9bd5537df7e0958a4818ee026591dc10ddc9cbdb4efc764"
source_paths:
  - ".agents/skills/kinsta-logs/scripts/perf_report.py"
  - ".agents/skills/kinsta-logs/scripts/perf_correlate.py"
  - ".agents/skills/kinsta-logs/scripts/perf_analyze.py"
  - ".agents/skills/kinsta-logs/scripts/tests/test_correlations.py"
  - ".agents/skills/kinsta-logs/scripts/tests/test_template_prose.py"
session_ids:
  - "9cb60ea9-8980-46f8-85ef-fa57bc5eaf79"
memory_body_ids:
  []
---

# kinsta-logs performance report — Phase 3 correlations, first slice (view-level joins)

Status: **implemented and live in the report, 2026-11-20, build `866bf406`, 22 pages, PDF re-exported.**
Owner asked for Phase 3 in slices and approved "the two view-level joins first". This record covers only
that slice; the rest of Phase 3 (paid → origin cache → speed → abandonment, bot cost, page list) and all of
Phase 4 (drawing the chart where the sample allows) were still open at the end of the turn.

Related records: the section order and body shape `ca2ebd84-7a00-4c3e-ab83-e02dcdccdc0f`; the Nov 2026
five changes and the "one correlation block per batch" rule `2ad6962c-6101-47a9-8319-4624f70bc27c`;
pies/Timeline chart layout `c6c9551c-2bdf-4f2c-addd-5ea581b840a2`.

## What the report now says

New **Correlations** block, introduced with:

> Observed together, not causal. Every count is page views; the range is the 95% uncertainty of the rate.

**Form starts by load time** — 5,014 page views that finished loading, 19 form starts, 13 forms sent
(form data covers 2 of the 7 days):

| Load time | Page views | Form starts | Forms sent | Start rate (95% range) |
|---|---|---|---|---|
| under 1 s | 1,766 | 9 | 7 | 0.5% (0.3–1.0%) |
| 1–2.5 s | 1,714 | 9 | 6 | 0.5% (0.3–1.0%) |
| 2.5–4 s | 625 | 0 | 0 | 0.0% (0.0–0.6%) |
| over 4 s | 909 | 1 | 0 | 0.1% (0.0–0.6%) |

**Leaving before load, by site script error:**

| Group | Page views | Left before load | Rate (95% range) |
|---|---|---|---|
| With a site script error | 58 | 0 | 0.0% (0.0–6.2%) |
| Without | 5,413 | 138 | 2.5% (2.2–3.0%) |

Both are labelled **small sample** ("read the direction, not a precise rate"), with the window in a
footnote. The honest reading of the second: no evidence in this window that the site script error drives
abandonment.

## The data-quality point that defines the join

Raw `form_start` events in the window were **1,138** — mostly autofill and old cached scripts. Feeding that
straight into a rate gives 22.7% form starts for "over 4 s" and a nonsensical picture. The join therefore
reuses the **trusted sets the report already computes** instead of recounting events:

- started views (trusted: real build or after the fix's release time, never autofill),
- submitted views (the form's own confirmation),
- and the funnel's `form_outcomes` sets (`success`, `form_check`, `after_sending`, `no_result`).

Result: **19 started views, 13 success confirmations, 0.5%** — one definition, one source. Any future
correlation must join on those sets, never on raw event counts.

## Protocol put in place

- Per-join **sample state**: `enough` / `collecting` / `not instrumented`, computed from the join itself
  (not hard-coded). "Not instrumented" is a claim, never a zero — the same principle as the form funnel's
  "Started typing: not counted yet".
- **Small sample is a label, not a hidden chart** — the numbers and their wide ranges stay visible.
- Window and the "observed together, not causal" line sit on the section, not per row.
- **A chart is drawn only when the state and the interval allow it** — deliberately deferred to Phase 4, so
  no chart ships on this pass.

## Evidence and checks

- `tests/test_correlations.py` → **0 failed** (5 tests: buckets, floor, trusted sets, error views, not
  instrumented); `test_template_prose`, `test_report_v2`, `test_p3_layout` → 0 failed.
- `seo/check.sh` → **ALL GREEN**; `validate_performance` → **VALIDATE: ALL PASSED** after each build;
  final build `866bf406` with `hash_match True`.
- PDF: `~/Documents/Reports/pbservices.ge/kinsta-logs/PDF/report_pbservices.ge_live_20261120_performance.pdf`
  · Markdown beside it under `MD/`.

## Where the code lives

- `perf_report.py` — `correlations_section(ctx)` called from the report builder, inserted after
  **Webform User Experience** and before **Real User Experience**? No: after `webform_md` and before
  `rum_md` is where `corr_md` is concatenated — the emitted `## Correlations` block lands in the
  `## 📈 Requests & cache` region of the body (line ~445 of the rendered Markdown).
- `perf_correlate.py` — the two joins (`speed_to_form`, `error_to_abandon` keys), bucket edges and the
  enough/collecting/not-instrumented decision.
- The trusted form sets come from the existing funnel code (`form_outcomes`, `started_views`,
  `submitted_views`), which is why the prose test and the funnel tests both had to stay green.
