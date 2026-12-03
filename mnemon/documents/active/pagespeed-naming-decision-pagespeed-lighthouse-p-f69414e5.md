---
id: "f69414e5-c7ea-4c5f-a6c3-6ab57b35da49"
title: "PageSpeed naming decision — \"PageSpeed Lighthouse\" + \"PageSpeed CrUX\" are the kinsta-logs house terms (owner, 2026-11-11)"
description: "Owner's permanent naming for the two halves of PageSpeed Insights in the kinsta-logs performance report: PageSpeed Lighthouse (lab) and PageSpeed CrUX (real-user), everywhere including tables and cards, deliberately replacing Google's own \"Lighthouse\"/\"Chrome UX Report\" and never to be \"corrected\" back. Records the rejected drafts, where the strings live, the guarding test, and that it removes CrUX from the D20 blacklist."
status: "active"
created_at: "2026-11-11T01:31:12.400Z"
updated_at: "2026-11-11T01:31:12.400Z"
content_hash: "d6dfce1d24948053d926222d56918db676995f5ab58f57b1891d8b2bfca1a987"
source_paths:
  - ".agents/skills/kinsta-logs/SKILL.md"
  - ".agents/skills/kinsta-logs/references/performance-analyst.md"
  - ".agents/skills/kinsta-logs/references/conciseness-directives.md"
  - ".agents/skills/kinsta-logs/references/analyst-rules.md"
  - ".agents/skills/kinsta-logs/scripts/perf_exec.py"
  - ".agents/skills/kinsta-logs/scripts/perf_analyze.py"
  - ".agents/skills/kinsta-logs/scripts/tests/test_actionable.py"
session_ids:
  - "624156ff-cf9e-4f9d-88ca-f6fb499fc610"
memory_body_ids:
  []
---

# PageSpeed naming (owner, 2026-11-11) — the report's two data names

Repo `~/code/automations`, skill `.agents/skills/kinsta-logs/`. Report under revision:
`~/Documents/Reports/pbservices.ge/kinsta-logs/MD/report_pbservices.ge_live_202611102317_performance.md`
(PDF alongside). Builds on the D20 prose rule, which this decision **partly supersedes** on one point — see
"Relation to D20" below.

**Status: decided by the owner, applied everywhere, report rebuilt, `VALIDATE: ALL PASSED`, PDF re-exported,
gate ALL GREEN.**

## The decision

The two halves of PageSpeed Insights get fixed names, used **everywhere in the report — prose, tiles,
coverage table, cards**:

| Half | What it is | House name |
|---|---|---|
| lab | one synthetic Lighthouse run | **PageSpeed Lighthouse** |
| field | real Chrome users, last 28 days | **PageSpeed CrUX** |

These are the owner's house terms. They are chosen over Google's own names on purpose and **must not be
"corrected" back** to "Lighthouse" / "Chrome UX Report" (or to "The Chrome UX Report"), even though those are
the accurate product names. The reason is reader consistency: one vocabulary across the whole report, and a
parent name that tells a non-engineer the number came from PageSpeed Insights.

## What is technically true (the basis, worth not re-litigating)

PageSpeed Insights is a wrapper, not a data source:

- **Lighthouse** — Google's own open-source audit engine, run once against a synthetic load; the PSI section
  is titled "Diagnose performance issues".
- **Chrome UX Report (CrUX)** — field data from real Chrome users over a 28-day window; this is what the
  "Real-user speed" tile's LCP/INP/CLS/TTFB values actually are.

So "PageSpeed data" (the original string) was wrong in a specific way: it blurred the lab score and the field
numbers that sit next to each other in the same tile. The report was also self-inconsistent — the
"Data in this report" table said `CrUX` while the tiles said "PageSpeed data (Chrome users, last 28 days)".

## How it got here (the corrections)

1. Owner asked whether "PageSpeed data" was right → no: the tool, not the source; use CrUX or "real-user data
   from Chrome".
2. Owner proposed "PageSpeed Lab Test / Chrome UX Report" → correct split, but "PageSpeed Lab Test" is vague;
   Google's name for the engine is Lighthouse.
3. Owner proposed "PageSpeed Lighthouse / Chrome UX Report" → flagged as an invented product name, since
   Lighthouse is its own tool; offered "PageSpeed Insights: Lighthouse lab test / Chrome UX Report field data".
4. Owner's decision (the final word): **"Use permanently in the report as PageSpeed terminology everywhere
   (including tables and cards), this, replace the more obscure terms: PageSpeed Insights — 1. PageSpeed
   Lighthouse 2. PageSpeed CrUX."** Deliberate house terminology, not a mistake to be fixed.

The lesson for future passes: when the owner names a term "permanent", stop optimizing for accuracy against
Google's docs and keep the vocabulary consistent; note the underlying truth once, in the appendix or the
skill's data-source table, and move on.

## Where it is implemented

- `scripts/perf_exec.py` — `tiles()` real-user tile: target `good ≤ 2.5 s · <rating> · PageSpeed CrUX`,
  driver `PageSpeed CrUX (real Chrome users, last 28 days): …`, lab suffix
  `PageSpeed Lighthouse lab score <n>/100 (<strategy>)`, quota message
  `PageSpeed CrUX not available: quota exhausted (set PAGESPEED_API_KEY on the search-console server)`,
  and the TTFB line `Real users' first byte: … s (PageSpeed CrUX)`.
- `scripts/perf_analyze.py` — coverage row detail `PageSpeed CrUX` when field data is available.
- `SKILL.md` — prose rule paragraph ("**PageSpeed Lighthouse** for the lab test and **PageSpeed CrUX** for the
  real-user data … house terms by owner decision"), the data-source table row
  ("PageSpeed Insights (PageSpeed Lighthouse + PageSpeed CrUX)"), the failure table row, and the line about
  real-user speed coming from PageSpeed CrUX.
- `references/performance-analyst.md` — same paragraph plus the substitution table entry
  ("PageSpeed CrUX: 1.19 s for real users" / "Chrome UX Report (the old name)").
- `references/conciseness-directives.md` — D20, and `references/analyst-rules.md` — the checklist line.
- `scripts/tests/test_actionable.py::test_pagespeed_names_on_the_tiles` asserts `PageSpeed data` is gone and
  the new strings are present on the real-user tile (target and driver) and on the 99th-percentile driver
  line, so a regression fails the gate (`bash seo/check.sh`) instead of shipping. It replaced the earlier
  `test_pagespeed_data_named_on_the_tiles`.
- Verification output on the rebuilt report: coverage table `PageSpeed CrUX`; tile target
  `good ≤ 2.5 s · fast · PageSpeed CrUX`; driver carrying `PageSpeed CrUX (real Chrome users, last 28 days)`
  and `PageSpeed Lighthouse lab score 88/100 (mobile)`; card next-step "Compare TTFB by page type in
  PageSpeed CrUX or a RUM tool"; perf context source row `PageSpeed CrUX`. Full test run: `0 failed` /
  ALL GREEN.

## Relation to D20

Document `03a35225-0ef6-4008-8e40-84e3b943a4ab` lists `CrUX` in the D20 blacklist. That is now stale:
`CrUX` is half of an approved name, so it was removed from the blacklist and may appear in prose inside
"PageSpeed CrUX". The blacklist is reducible to `pXX` (`p50`/`p95`/`p99`) and "percentile". Everything else in
that document — the scope (prose = headline, summary points, action titles/reasons), the cards-and-tables
exemption, the "never a verdict without a number" half, and the blacklist-not-whitelist logic — still stands.

## Remaining inconsistency (not yet fixed)

The coverage table's row label is still `Real-user speed` while its detail is now `PageSpeed CrUX`; the tile
label remains `Real-user speed (LCP)`. That is fine — the labels are the reader's words, the names are the
source's — but if the owner ever wants the label itself to carry the name, that is the place to change.
