---
id: "3ba0e311-b1ec-40a0-9fb4-c952bcb4405a"
title: "kinsta-logs performance report — 21 Nov 2026 seven-question review: plugin boundary, remaining joins, auditability"
description: "Owner's seven-question assessment of the kinsta-logs performance report at build 79fa698f: architecture verdict (contract/runner/register split good, domain layer still a monolith), the runner→export boundary leak, four correlation joins still missing, and why the template is auditable but not autonomous."
status: "active"
created_at: "2026-11-22T11:45:04.886Z"
updated_at: "2026-11-22T11:45:04.886Z"
content_hash: "771fd4a4c2c560139c4407016973afc95b9f362463a6ee887bb23c16b0ae20a2"
source_paths:
  - ".agents/skills/kinsta-logs/scripts/perf_exec.py"
  - ".agents/skills/kinsta-logs/scripts/perf_analyze.py"
  - ".agents/skills/kinsta-logs/scripts/rum.py"
  - ".agents/skills/kinsta-logs/scripts/runner.py"
  - ".agents/skills/kinsta-logs/scripts/tests/test_plugin_contract.py"
  - ".agents/skills/kinsta-logs/scripts/tests/test_template_prose.py"
session_ids:
  - "0b34a648-75d5-4ec6-8c04-3ff268233fe8"
memory_body_ids:
  []
---

# kinsta-logs performance report — 21 Nov 2026 seven-question review

Status: **review only; nothing implemented in this pass.** Sample: the pbservices.ge live run of
2026-11-21 10:24, rebuilt and validated at build `79fa698f`
(`~/Documents/Reports/pbservices.ge/kinsta-logs/MD/report_pbservices.ge_live_20261120_performance.md`).
Evidence: `check.sh` ALL GREEN, `test_plugin_contract.py` 0 failed, `test_changeset.py` 12/12,
`test_wp_remote.py` 7/7, `validate_performance.py` ALL PASSED, `history/findings.json` register intact.

Related records: architecture and analysis defects of the same report `c9e16d07-d6c9-44ec-b3b6-27896e623f7b`;
the view-level correlation joins `87dd9625-7ca6-4479-9b83-1ffda6059ea6`; audience review
`75c81620-5098-456c-881a-25aa7858a6db`.

## 1. Architecture — engine boundary good, domain layer not yet maintainable
The contract / runner / register / checks split is the right design: the fake plugin builds a PDF
without importing any kinsta code, and the blocking FDR defect is fixed (every tested row now reaches
Benjamini–Hochberg before the cut; a test proves a row with q 0.012 is removed).
The weakness moved down a layer: the domain code is ~12.5k lines, with `perf_exec.py` 1,631,
`rum.py` 1,314, `perf_analyze.py` 945. The plugin is an **adapter around a monolith**, not a
decomposition of it.

## 2. Skill separation — one-way stack, not three independent libraries
Kinsta imports engine and export; engine and export import no kinsta code. Engine owns register,
schema, citations, anomalies, build record and runner; export owns blocks, layout, theme, PDF and email.
The remaining leak: `runner.py` imports export's `dashboard_check` for layout, so engine depends on
export.

## 3. Plug-and-wire — proven at the contract level, not zero effort
`ReportPlugin` + `runner` + `test_plugin_contract.py` show a second skill can build and export without
touching kinsta. A new skill must still supply `validate`, `objects`, `render`, sections, KPIs and its
own checks, and Kinsta's build calls the stages manually because register and appendix sit between
them. The first real second skill is the true test of the boundary.

## 4. Honest interpretation — numbers yes, prose conditional
Joins carry `enough / collecting / not instrumented`, small-sample labels and "observed together, not
causal". What is not defensible blind is the analyst layer: summary, actions and cards are still
written by hand in `perf_interpretation.json`; the validators stop uncited numbers, not a wrong
judgement. The prose review is what makes the report signable.

## 5. Enterprise audience — page 1 only
Summary, top actions, cards and appendix are present and the windows and estimates are labelled, but
20+ pages of PHP / cache / RUM detail is too much for a mixed room without a one-page executive brief
and a separated technical appendix. Present page 1 and the three actions; do not hand over the whole
PDF cold.

## 6. Missing correlations — four worth adding, one to leave alone
- Landing-page LCP → form-start rate with a range (the paid page table has LCP and page-level form
  counts but no rate).
- Submit latency → success / failure / duplicate (`submit_note` exists; the join to outcomes does not).
- JS error → form outcome (only error → abandonment exists today).
- Cache served/missed → form conversion (only LCP and leaving are joined).
- The capacity join saying "not enough busy minutes" (1 busy minute vs 443 quiet, 30 of each needed) is
  correct behaviour, not a gap. The edge cache stays not measurable — do not invent it.

## 7. "The last metre" — auditable, not autonomous
The template combines numbers, labels collecting states and can say "not enough busy minutes" or "the
busiest page started no form", so honesty is enforced by code. The insight still comes from the analyst
file, so the template does not yet speak on its own.

## Order if this becomes work
1. Split `perf_exec.py` / `rum.py` at their real seams, and drop the `runner.py` → export import.
2. Add the four joins above behind the existing enough / collecting / not instrumented protocol, one
   block per batch.
3. A one-page executive brief generated from the same context, not written by hand.
