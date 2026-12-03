---
id: "9a94a729-43e8-43d4-ae56-7ee93d7dc4bb"
title: "kinsta-logs — form \"early figures\" gate: implemented and verified (implementation record)"
description: ""
status: "active"
created_at: "2026-11-20T05:57:55.862Z"
updated_at: "2026-11-20T05:57:55.862Z"
content_hash: "e1785325f64df639694181244510e97a930ad73365e23f9aa794a91784e04914"
source_paths:
  - ".agents/skills/kinsta-logs/scripts/perf_analyze.py"
  - ".agents/skills/kinsta-logs/scripts/perf_interpret.py"
  - ".agents/skills/kinsta-logs/scripts/perf_exec.py"
  - ".agents/skills/kinsta-logs/config/defaults.json"
  - ".agents/skills/kinsta-logs/references/performance-analyst.md"
session_ids:
  - "7dc797b0-b6e3-447f-9871-878a8d0c131c"
memory_body_ids:
  []
---

# kinsta-logs — form "early figures" gate: implementation record

Status: **implemented and verified, 20 Nov 2026; changes uncommitted.** Records the shipped implementation of the owner-approved design in `590cc343-e0c3-45da-9420-8469b484cb7b` (tiered framing) and the root-cause/proposal in `24ae1e0d-ad09-4004-a715-3ad3d933919f`.

## What was implemented

- `perf_analyze.py` — computes `depth.rum.form.early = {have_days, of_days, settles, min_events}` once and writes it to `perf_context.json`. Generic fact; today only `form` sets it.
- `perf_interpret.py` — the gate:
  - while `form.early` is set, the whole `form` sub-tree is removed from the `RUM` pool, so form numbers cannot be cited in headline/summary/actions;
  - a card-only `FORM` id exposes only concrete failures ≥ `min_events`;
  - `FORM` is rejected in headline/summary/actions.
- `perf_exec.py` — `_form_days()` reads `form.early` when present and falls back to the old on-the-fly computation for old run folders/tests (no regression).
- `config/defaults.json` — `form_early_min_events: 5`.
- `references/performance-analyst.md` — documents the three tiers and the `FORM` contract.

## Verification

- `check.sh` → ALL GREEN (no regressions across the test suites).
- The old interpretation fails the gate: its `42.1 %` leak is rejected.
- The corrected interpretation passes; the report rebuilt and the PDF exported.

## Result in the regenerated 19 Nov report (pbservices.ge)

- Headline / summary / actions: form figures are gone.
- Insights: a "Form: one field refuses" card (13 refusals on one field), framed "early … settle on 26 Nov", verdict Monitor.

## Known gap

The number-pool gate hard-blocks rates (`42.1 %`) and any `{RUM.form.*}` placeholder, but literal raw counts (`22`, `38`, `16`) are presence-checked loosely because those numbers also appear in other RUM fields. The analyst rule in `performance-analyst.md` is therefore the backstop for bare counts. A word-based check ("form"/"gave up"/"submitted") on the priority-prose fields would hard-block literal counts if wanted.

## Related documents

- Owner-approved tiered framing: `590cc343-e0c3-45da-9420-8469b484cb7b`
- Root cause + original proposal: `24ae1e0d-ad09-4004-a715-3ad3d933919f`
