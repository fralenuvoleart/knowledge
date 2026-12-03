---
id: "425655a9-2cf1-470f-b8fd-c45fc499db3d"
title: "kinsta-logs RUM — \"(no message)\" JS-error diagnosis and next-step plan (Nov 2026)"
description: "RUM refinement round 16 Nov 2026: why the beacon shows \"(no message)\" JS errors and the stack-trace fix, owner-confirmed JS-error colour thresholds, the three RUM cards, and the ranked next measurements (stack traces, LCP, CLS, INP)."
status: "active"
created_at: "2026-11-16T12:08:27.395Z"
updated_at: "2026-11-16T12:08:27.395Z"
content_hash: "5031ee47bb39934cfcf5c8fede327434207d553c0701bd6b3ba2423fb586315e"
source_paths:
  - ".agents/skills/kinsta-logs/scripts/perf_exec.py"
  - ".agents/skills/kinsta-logs/scripts/rum.py"
  - ".agents/skills/kinsta-logs/scripts/tests/test_rum.py"
  - ".agents/skills/kinsta-logs/scripts/tests/test_report_v2.py"
  - ".agents/skills/kinsta-logs/scripts/tests/test_signals.py"
  - ".agents/skills/kinsta-logs/SKILL.md"
session_ids:
  - "43e1f24d-502e-447c-b0f8-beb1f4f3305d"
memory_body_ids:
  []
---

# kinsta-logs RUM — "(no message)" diagnosis and next-step plan (Nov 2026)

Status: **refinement round shipped 2026-11-16; `check.sh` ALL GREEN; PDF regenerated.** This records
what the second RUM round added on top of Phase 1 (`cb71fe5e-22ae-4743-8fe6-5a61a1536bc2`) and the
earlier beacon schema/findings (`0c610373-6850-42b8-a197-f3d43f2bccfc`).

## Why "(no message)" appears and how to fix it
- The beacon's error handler **drops any error without a message** (`if(!e.message)return`).
- The 44 "(no message)" rows come from the **unhandled-promise-rejection** path: when a promise
  rejects with `null`/`undefined`, the beacon sends `String(reason)`, which is empty — so it records
  the error but has nothing to store.
- Fix (plugin `rum.php`): (1) stop skipping errors with no message; (2) for both `error` and
  `unhandledrejection`, send `error.stack` (or `reason.stack`) — the stack holds file + line even
  when the message is empty. Add one new `stack` column **at the end** of the beacon TSV so old
  readers keep working. This turns "44 × (no message)" into "44 × TypeError in file.js:123".

## Display changes shipped in this round
- **Three RUM cards** (like Key metrics) above the table: Finished loading, Abandoned before load,
  JavaScript errors. Load-time detail (half / 75%) stays in the small table below.
- **JS-error colour**: 0 → green, 1–99 → yellow, 100+ → red (owner asked: yellow below 100).
- **"Page views on phones"** now measures the share of *page views* from phones, not all events.
- **JS-error lines** show the full message + count; the filename is appended only when the beacon
  names an actual `.js` file (not a page URL).

## Plugin path correction (owner typo)
- The actual folder is **`core/debugger/rum/`**, not `code/debugger/rum/`. The skill's pointers were
  already correct.
- Receiver `rum-receiver.php` still writes `beacon-YYYY-MM-DD.tsv` on purpose; the old
  `core/debug/beacon-receiver.php` path is still matched so older log lines are not lost.

## Ranked next measurements (owner asked; pending decision)
1. **Stack traces for JS errors** — fixes "(no message)"; cheap; makes the 44 errors debuggable. First.
2. **LCP** (Largest Contentful Paint) — the real-user speed number that replaces "DOM finished".
3. **CLS** (Cumulative Layout Shift) — visual stability.
4. **INP** (Interaction to Next Paint) — responsiveness.

LCP/CLS/INP are the three Core Web Vitals; today the beacon only measures when the HTML finished.
Recommendation given to owner: do **stack traces + LCP first**, CLS and INP in the same plugin edit.
Awaiting the owner's choice between "stack traces + LCP" and "stack traces only".
