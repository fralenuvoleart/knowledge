---
id: "cb71fe5e-22ae-4743-8fe6-5a61a1536bc2"
title: "kinsta-logs Real User Experience — Phase 1 shipped, decisions and remaining work (Nov 2026)"
description: "Implementation handoff for the kinsta-logs beacon RUM section: Phase 1 shipped (rum.py, config beacon path, \"Real User Experience\" section, \"Top actions\" rename), owner decisions (keep Chrome UX Report, sync gap, metric semantics), and the pending Phase 2 Web Vitals plan."
status: "active"
created_at: "2026-11-16T10:05:11.501Z"
updated_at: "2026-11-16T10:05:11.501Z"
content_hash: "86a6500af84295e537dc6cb39f346d10826e40a0b1fba8d9318298fa72ab1d00"
source_paths:
  - ".agents/skills/kinsta-logs/scripts/rum.py"
  - ".agents/skills/kinsta-logs/scripts/tests/test_rum.py"
  - ".agents/skills/kinsta-logs/config/sites/pbservices.ge.json"
  - ".agents/skills/kinsta-logs/scripts/perf_exec.py"
  - ".agents/skills/kinsta-logs/scripts/perf_analyze.py"
  - ".agents/skills/kinsta-logs/scripts/validate_performance.py"
  - "specs/kinsta-real-user-experience.md"
session_ids:
  - "e1c1e707-90b0-434d-8dc6-0d62f733199d"
memory_body_ids:
  []
---

# kinsta-logs Real User Experience — Phase 1 shipped (Nov 2026)

Status: **Phase 1 implemented and shipped 2026-11-16; `check.sh` ALL GREEN.** Phase 2 (Web Vitals in
the beacon plugin) planned but not started. This records the implementation and decisions on top of the
earlier beacon investigation/proposal `0c610373-6850-42b8-a197-f3d43f2bccfc` (schema, findings,
method) and the defect review `93c10d19-531f-4029-9f89-b3630fa1cd63` that prompted it.

## What shipped (Phase 1 — no plugin change)
- New `rum.py` reads the beacon `beacon-YYYY-MM-DD.tsv` files and summarizes: `views`, `finished`,
  `hidden`, `abandoned`, `finish_rate`, `abandon_rate`, `load_p50_s`, `load_p75_s`, `js_errors`,
  `js_top`, `mobile_share`, `first`, `last`. It filters by the report window and returns
  "not available — no beacon rows in this window" when files or in-window rows are missing (never crashes).
- New spec `specs/kinsta-real-user-experience.md`; new tests `.agents/skills/kinsta-logs/scripts/tests/test_rum.py`
  (`test_load_and_summarize`, `test_window_filter_and_missing_dir`).
- Site profile `.agents/skills/kinsta-logs/config/sites/pbservices.ge.json` now carries the beacon path
  as a config value (not hardcoded). Local synced copy lives at
  `/home/francesco/code/pbservices/wp-content/uploads/fralenuvole/logs/`; remote path is
  `/www/pbservicesge_706/wp-content/uploads/fralenuvole/logs/`.
- Report gains a `## 🧑‍💻 Real User Experience` section; `validate_performance.py` / `perf_exec.py`
  updated accordingly.
- Heading `## 🎯 Top 3 actions` renamed to `## 🎯 Top actions` (generic; a run may show fewer than 3).

## Owner decisions to preserve
1. **Keep Chrome UX Report.** The existing "Real-user speed" figure (CrUX: 28-day, Chrome-only,
   homepage-only) stays. The new beacon section is additive; the report must describe the difference
   between PageSpeed/CrUX and Real User Experience metrics rather than remove CrUX.
2. **Sync gap is open.** Beacon files were synced manually only once (15 Nov); there is no automatic
   sync, so the latest live-window run correctly reported "not available". Owner wants the files synced.
   Decision pending between: add a fetch step that pulls the files from the server before each run, or
   the owner re-syncs manually.

## Metric semantics (owner-confirmed definitions)
- "95% of page requests under …" = **PHP processing time only, front-end pages only**.
- "Slowest request" and "Requests over 3 s" = **total server time** (worker processing + queue wait +
  send), excluding own/admin traffic.
- Beacon load time = **browser** page-open → HTML-complete (not a server number); it complements CrUX,
  does not replace it.
- Open nit: the page tile uses PHP time while "Slowest request" uses total time; a one-line change to
  make the tile use total time was offered — not yet decided.

## Phase 2 (separate repo, not started)
Add LCP / CLS / INP to the beacon (sent once on page leave) in the separate `fralenuvole` plugin repo,
then show real Web Vitals per page, same window, all browsers in the RUM section. Requires a plugin
change; the `kinsta-logs` automation repo does not own plugin code.

## Phase 1 acceptance criteria (proven)
C1 beacon TSV read yields finish/load/JS-error counts; C2 "Real User Experience" section appears in the
built report; C3 beacon path is config with a "not available" fallback; C4 `bash check.sh` ALL GREEN.
