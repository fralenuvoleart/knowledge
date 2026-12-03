---
id: "aeae2a25-e8b4-4b2e-8124-5406474b1bc6"
title: "kinsta-logs performance report — plain page-1 finding labels and FDR-corrected confidence (Nov 2026)"
description: "Why page-1 anomaly labels are keyed by finding id instead of technical titles, how the PDF layout geometry test proves the margin it claims, the single house note style, and the Benjamini–Hochberg correction that replaced raw p-values in \"very sure\" — with the estimates label and the rules-contract wording that now govern the performance report."
status: "active"
created_at: "2026-11-21T14:30:39.749Z"
updated_at: "2026-11-21T14:30:39.749Z"
content_hash: "ebc37447fbb75a367eccf6b79a0821343dfdcd7be442562885ccb4d2690e922a"
source_paths:
  - ".agents/skills/kinsta-logs/scripts/md_to_typst.py"
  - ".agents/skills/kinsta-logs/scripts/tests/test_layout_geometry.py"
  - ".agents/skills/kinsta-logs/scripts/tests/test_md_to_typst.py"
  - ".agents/skills/kinsta-logs/scripts/tests/test_template_prose.py"
  - ".agents/skills/kinsta-logs/references/performance-rules.md"
  - ".agents/skills/kinsta-logs/references/theme-report.typ"
  - "report-engine/anomalies.py"
  - "report-engine/tests/test_anomalies.py"
session_ids:
  - "94dda823-36cf-44a1-84df-c1af47ab7e54"
memory_body_ids:
  []
---

# Plain page-1 labels and FDR-corrected confidence

Status: **implemented and shipped**, 2026-11-20/21. Builds `59bd1eee` (Phase 1) and `108a41bc` (Phase 2)
of the `pbservices.ge` performance report. Report shape and section inventory:
`ca2ebd84-7a00-4c3e-ab83-e02dcdccdc0f`. PDF theme fixes: `ba457a3a-64ba-42ef-8f31-5fe8a41d3681`.

## The finding that forced the change

Page 1 of the anomaly table named the anomaly with the internal finding title, so a reader met
`#19 PPC visits miss the edge cache` and `#29 Constant throttle and irregular shutdowns in Russia` in a
sentence about abandonment rates. The appendix may carry the technical title — it is a reference table —
but page 1 is prose and has to read as prose.

## Page-1 labels are keyed by finding id, not by title

`group_label()` now maps the finding id to a plain sentence in the *subject of the finding*, not the
measure being shown:

| id | page-1 label |
|---|---|
| `19` | paid visits are not served from the edge cache |
| `29` | the site is slowed in Russia |
| any other | linked finding |

Notes on the two entries: `19` reads *visits* because the finding is about visits not reaching the edge
cache, even though the row sits under "Abandon before load". `29` is a latency finding; its page-1 word
is "slowed", not "slow". The appendix keeps `#19 PPC visits miss the edge cache` unchanged — the split
between plain page 1 and technical appendix is deliberate, not an oversight.

A test (`test_every_anomaly_finding_has_a_page_one_label`) walks the `segment:` mapping and asserts every
mapped finding has a page-1 label, so a newly mapped finding cannot silently fall back to a raw title.
`test_page_one_finding_labels_are_plain_words` rejects digits, `#`, and capitalised acronyms in the label.

## A geometry test must measure the geometry it claims

The earlier layout check only asserted that a margin existed, so it would pass with the margin removed.
`test_layout_geometry.py` now renders the same fixture twice — once with the top margin deleted, once with
the bottom margin deleted — and measures the delta:

- body quote shift must be 4–8 pt against the margin-less render (6 pt in practice; removing the top
  margin gives 0, so the test fails if the style stops applying);
- table-title shift must be 4–8 pt for the same reason against the bottom margin;
- two notes must end up farther apart than a quote after a paragraph — this is what catches the line-break
  join that made consecutive notes read as one block;
- "Count" and "So what" must sit on the same header row and not overlap.

No silent skip: a missing `typst` or `pdftotext` fails the gate instead of skipping it. The lesson
generalises — a layout test that cannot fail when the style is deleted is not a test.

## One house note style

Notes are small grey text in both layouts; the bordered pull-quote is retired (`#ui-quote` in
`theme-report.typ`). The converter emits `#ui-quote` only for UI themes and `#quote` for every other theme,
so a non-UI report never references an unimported symbol. If another report needs the border back, it goes
into `ui-quote`, not into the converter.

## Confidence: Benjamini–Hochberg, not raw p

`anomalies.detect` tests every group × measure row, so the false-discovery rate had to be controlled across
the whole family before a row was called certain. The detector now applies Benjamini–Hochberg to the tested
rows and stores `q` beside `p`; `how_sure()` reads `q`:

- **very sure** — `q < 0.1 %` (was `p < 0.1 %`);
- **likely** — `q` under the configured threshold (`max_p`, 1 %);
- thin samples keep precedence over both ("few events" / "few samples").

A row with `p = 0.05 %` and `q = 0.4 %` must read "likely". The appendix lead sentence states the
correction: "under 1 % chance after correcting for the number of groups tested." The top rows of the current
report sit far below the corrected threshold, so no "very sure" verdict changed; the correction moves
marginal rows, and those were already "likely".

## Estimates are labeled as estimates

Page 1 and the appendix both carry: *"Leads at risk are an estimate: the views that left × the site's
conversion rate, not counted form submissions."* The column is a model output derived from GA4 views, not
a count of form submissions, and the report says so next to the number rather than in a footnote.

## Contract, not chat

`references/performance-rules.md` now states both rules — corrected confidence, and estimates named as
estimates — alongside the existing rules (every claim states source, window and UTC; a missing measurement
is NOT VERIFIABLE, never a pass; site facts live in `config/sites/<site>.json`). That file is the doc of
record for reporting rules; this document records the rationale and the proof behind them.

## Evidence

```
test_layout_geometry.py                 → 3/3 passed (margin-removal deltas 6 pt, 0 pt on removal)
test_md_to_typst.py                     → 23/23 passed
test_template_prose.py                  → 0 failed
report-engine/tests/test_anomalies.py   → 0 failed
  BH on p .001/.01/.04/.5 → q .004/.02/.053/.5
  q 0.004 with p 0.0005 → "likely", not "very sure"
check.sh                                → ALL GREEN
```

Build `108a41bc`, 22 pages, hash_match True on rebuild.
