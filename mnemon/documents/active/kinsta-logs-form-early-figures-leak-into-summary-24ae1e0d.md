---
id: "24ae1e0d-ad09-4004-a715-3ad3d933919f"
title: "kinsta-logs — form \"early figures\" leak into summary/actions: root cause and proposed form.early gate"
description: "Root cause of the form-start mid-window tracking leak and the proposed 3-layer form.early fix (data signal, analyst rule, validator gate) with acceptance criteria. Proposal only, not yet implemented."
status: "active"
created_at: "2026-11-20T05:22:13.173Z"
updated_at: "2026-11-20T05:22:13.173Z"
content_hash: "f8ac51def52c96472cedcbdcecdb6e61a78a14da19399db72d3f2ca2af9ea4cd"
source_paths:
  - ".agents/skills/kinsta-logs/scripts/perf_exec.py"
  - ".agents/skills/kinsta-logs/scripts/perf_analyze.py"
  - ".agents/skills/kinsta-logs/references/performance-analyst.md"
session_ids:
  - "e9543640-ca93-4de3-82c4-183c7793615c"
memory_body_ids:
  []
---

# kinsta-logs — form "early figures" leak: root cause and proposed `form.early` gate

Status: **proposal only (20 Nov 2026); not yet approved or implemented.** Related: 14 Nov review `93c10d19-531f-4029-9f89-b3630fa1cd63`; beacon RUM schema `0c610373-6850-42b8-a197-f3d43f2bccfc`.

## Bug
A previous report framed form starts correctly: "form starts count from 19 Nov only, when the tracking was fixed (1 of 7 days); the form figures settle with the report for 26 Nov." A later report leaked the unsettled figures unqualified into:

- Summary — "22 of 38 form attempts submitted and 16 gave up … 42.1 %" (and the repeated "Form submissions" line).
- Top actions — "Find why 16 of 38 form attempts gave up".
- Insights — "Form gives up".

## Root cause
The "early figures" state is computed only inside the report renderer: `perf_exec._form_days()` (around lines 1060–1069) decides when the window is still partly pre-release, and `webform_section()` prints the "Early figures" note (lines ~1545–1549). The analyst step reads `perf_context.json` and sees the form numbers as ordinary citable data — with no signal that the tracking was fixed mid-window — so it elevates a provisional, half-counted rate into the headline, summary and actions.

## Proposed fix — three layers

1. **Data (single source of truth):** move `_form_days` out of the renderer; compute it in `perf_analyze.py` (which already has both `period` and `rum`) and store `depth.rum.form.early = {"have_days": 1, "of_days": 7, "settles": "2026-11-26"}` in `perf_context.json`. Absent once the 7-day window is fully post-release (26 Nov onward). Both the body note and the analyst then read the same fact.
2. **Analyst rule** (`references/performance-analyst.md`): while `depth.rum.form.early` is present, do **not** put form numbers in the headline, summary points, or a top action. The form is provisional; name its settle date if it is mentioned at all.
3. **Validator gate** (`perf_interpret.objects_v2`): while `depth.rum.form.early` is present, drop the `form` sub-tree from the `RUM` object. Any headline/summary/action/card that cites a form number then fails the existing "number not in cited data" check — the same gate that already catches invented figures.

## Acceptance criteria
- A run whose window spans the 19 Nov release has `form.early` set, with the settle date (26 Nov).
- A run from 26 Nov onward has no `form.early` (form settled, back to normal).
- While `form.early` is set, a headline/summary/action citing any form number fails validation.
- The report body's existing "Early figures" note still renders unchanged.

The 19 Nov report that leaked these numbers would fail the new gate, as intended — it should be regenerated with the form demoted.
