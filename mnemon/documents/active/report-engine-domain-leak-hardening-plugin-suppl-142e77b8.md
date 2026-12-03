---
id: "142e77b8-7270-47e4-86f7-e737f874d37d"
title: "report-engine domain-leak hardening — plugin-supplied validator parameters (Nov 2026)"
description: "Follow-up review pass that removed residual Kinsta concepts from report-engine: the generic validator's parameterization seam (bot_verdicts, visit_id, skip_keys, skip_phrases), domain-neutral naming, and the stale-reference fixes."
status: "active"
created_at: "2026-11-14T10:35:45.799Z"
updated_at: "2026-11-14T10:35:45.799Z"
content_hash: "fbc01c4125f5584d044122bab9810c4ba9b62b024f4d8de86e5030c4428af734"
source_paths:
  - ".agents/skills/report-engine/scripts/interpret.py"
  - ".agents/skills/report-engine/scripts/validate.py"
  - ".agents/skills/report-engine/scripts/register.py"
  - ".agents/skills/report-engine/tests/test_register.py"
  - ".agents/skills/kinsta-logs/scripts/perf_interpret.py"
  - ".agents/skills/kinsta-logs/scripts/validate_performance.py"
  - ".agents/skills/report-export/references/charts.md"
  - ".agents/skills/kinsta-logs/SKILL.md"
session_ids:
  - "1d3192e7-d99b-40e0-a643-a8cc740ce50c"
memory_body_ids:
  []
---

# report-engine domain-leak hardening — plugin-supplied validator parameters

Follow-up to `ac9206ae-7dc5-4e23-b2aa-040dd1aa062b` (the original engine/plugin split). That pass
moved `interpret.py` and `validate.py` into `report-engine` as "generic" modules; an independent
review then found they still hardcoded Kinsta concepts. This pass hardened the seam so the engine is
genuinely domain-neutral. Goal `goal-d8c2d85e-57db-4466-9519-40019e5269e7` marked complete.

**Status:** complete and verified (`bash check.sh` ALL GREEN, engine-purity grep clean, no stale refs,
report rebuild diff fully accounted for). Changes were left uncommitted.

## Residual leaks fixed by parameterization (not removal)

| Module | Leak | Fix |
|---|---|---|
| `report-engine/scripts/interpret.py` | Hardcoded bot verdict vocabulary (Keep/Monitor/Block/Throttle), "visitor must cite AUD" rule, `ua`/`user_agents_raw` skip keys, "PHP pages" strip, "mu-plugins" comment | `validate_v2` now accepts `bot_verdicts`, `visit_id`, `skip_keys`; Kinsta values live in the plugin adapter |
| `report-engine/scripts/validate.py` | Skipped the domain phrase "Owner's plan:" | Now a plugin-supplied `skip_phrases` parameter |
| `report-engine/scripts/register.py` | Domain word "signals" in a docstring and local var | Renamed to "measurements" |

The hard-won lesson: the generic/domain boundary is per-*behaviour*, not per-file. `interpret.py`
and `validate.py` were assumed clean because they were lifted whole; the review showed the correct
fix is to expose the domain-dependent pieces as parameters and keep the Kinsta vocabulary in the
plugin, never in the engine.

## Confirmed plugin-adapter pattern

- `kinsta-logs/scripts/perf_interpret.py` — thin adapter supplying `valid_ids`, `valid_ids_v2`,
  `facts_v2` and the Kinsta validator arguments, re-exporting the generic API so callers keep
  `import perf_interpret as pi`.
- `kinsta-logs/scripts/validate_performance.py` — thin shim over `validate.py` supplying section
  names, internal-name vocabulary, and the skip phrases.
- A future marketing/other report skill clones these two adapters and supplies its own vocabulary;
  it must not touch the engine.

## Stale references corrected

- `verify_urls.py` — nonexistent; reference removed.
- `build_report.py` — renamed to `build_performance_report.py`; references updated.
- `report-export/references/charts.md` — pointed at deleted chart functions
  (`build_charts`/`inject_charts`); corrected to the live working example.

## Test placement

`test_register.py` tests the engine, so it moved to `report-engine/tests/` and the gate glob now runs
it. Engine tests belong with the engine, not in the plugin.

## Verification result

- Gate: ALL GREEN (both skill suites).
- Engine purity grep (`kinsta|signals|perf_|php_|access_log`) over engine code: zero hits.
- Report rebuild diff: 15 lines, all accounted for — the intentional "Chrome UX Report" rename (4),
  the response-codes table (6), and geo-IP cells (5, which vary by cache as documented). No
  refactor-induced change.
