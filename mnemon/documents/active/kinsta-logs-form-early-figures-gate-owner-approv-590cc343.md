---
id: "590cc343-e0c3-45da-9420-8469b484cb7b"
title: "kinsta-logs — form \"early figures\" gate: owner-approved tiered framing (refines 24ae1e0d)"
description: "Owner's approved refinement of the form.early proposal: three-tier rule (headlines rejected, dedicated section kept with Early figures note, Insights only-when-relevant with Monitor verdict) and the Insights relevance criterion. Refines layer 3 of 24ae1e0d."
status: "active"
created_at: "2026-11-20T05:36:50.630Z"
updated_at: "2026-11-20T05:36:50.630Z"
content_hash: "67f2aea6394d57c2561f6f0db20cbb917d7a9eb384cdd6ab36c11270a83873fc"
source_paths:
  - ".agents/skills/kinsta-logs/scripts/perf_exec.py"
  - ".agents/skills/kinsta-logs/scripts/perf_analyze.py"
  - ".agents/skills/kinsta-logs/references/performance-analyst.md"
session_ids:
  - "341e0805-3737-4715-91a3-c6db170c4faa"
memory_body_ids:
  []
---

# kinsta-logs — form "early figures" gate: owner-approved tiered framing

Status: **design approved by owner (20 Nov 2026); implementation not started in this checkpoint.** Refines the proposal in `24ae1e0d-ad09-4004-a715-3ad3d933919f` (root cause + original 3-layer plan). The relevance criterion below is an assistant proposal still awaiting final owner confirmation.

## What changes vs the original proposal

The original layer 3 said "while `form.early` is present, drop the `form` sub-tree from the `RUM` object." The owner clarified this must **not** drop the dedicated "Webform User Experience" section. The gate trims only the interpretation adapter; the report section reads `perf_context.json` directly and is untouched.

Two separate paths, no shared state:

- `perf_interpret.objects_v2` — validates/fills the analyst's own prose: headline, summary points, top actions, Insights cards.
- `webform_section()` in `perf_exec.py` — builds the dedicated section from `depth.rum.form` in the context (tiles + "Early figures" note).

## Owner's general rule (three tiers)

- **Priority headlines / summary / top actions**: form numbers **rejected**.
- **Dedicated "Webform User Experience" section**: keep — show the current numbers, frame with the existing "Early figures" note (with settle date).
- **Insights**: only when relevant — keep but frame as "Early figures" with verdict **Monitor**.

## Insights relevance criterion (proposed, unconfirmed)

While form tracking is early, an Insight card is warranted only for a concrete, actionable failure that holds regardless of how many days of "started" tracking exist:

- **Relevant → allow** (framed Early figures, verdict Monitor): `blocked_fields` (specific field + refusal count), `failed` + `failed_error_top` (named JS error), `server_only` / `no_result_sent` (reached server, no confirmation).
- **Not relevant → reject**: funnel-rate numbers — `started`, `clicked`, `gave_up`, `lost`, `lost_pct`, `really_typed`, `clicks_without_typing`. The denominator and loss rate are meaningless mid-window.

Encoding: headline/summary/actions reject **all** form numbers; Insights reject only the rate numbers and require the early framing + Monitor verdict for allowed concrete-failure numbers; the Webform section stays untouched with its "Early figures" note.

## Source files

- `.agents/skills/kinsta-logs/scripts/perf_exec.py` — `_form_days()` (~line 1060), `webform_section()` (~1482), `form_funnel_blocks()` (~1416); prints the "Early figures" note (~1545).
- `.agents/skills/kinsta-logs/scripts/perf_analyze.py` — proposed home of the `form.early` computation.
- `.agents/skills/kinsta-logs/references/performance-analyst.md` — analyst rule.
- `perf_interpret.objects_v2` — validator gate (interpretation adapter).
