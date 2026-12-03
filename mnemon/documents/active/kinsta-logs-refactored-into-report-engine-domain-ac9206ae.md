---
id: "ac9206ae-7dc5-4e23-b2aa-040dd1aa062b"
title: "kinsta-logs refactored into report-engine + domain plugin — extraction seam and rationale"
description: "Architecture handoff for the engine/plugin split: which modules moved to report-engine, which stayed domain-specific and why, the sys.path import seam, verification approach, and the deferred toy-plugin proof."
status: "active"
created_at: "2026-11-14T08:59:38.675Z"
updated_at: "2026-11-14T08:59:38.675Z"
content_hash: "9fb491d451274851f5394b4f9d871637181696f1f0a28e75d88289e470db0fff"
source_paths:
  - ".agents/skills/report-engine/SKILL.md"
  - ".agents/skills/report-engine/scripts/register.py"
  - ".agents/skills/report-engine/scripts/sheets_client.py"
  - ".agents/skills/report-engine/scripts/kio.py"
  - ".agents/skills/report-engine/scripts/interpret.py"
  - ".agents/skills/report-engine/scripts/validate.py"
  - ".agents/skills/kinsta-logs/scripts/perf_interpret.py"
  - ".agents/skills/kinsta-logs/scripts/focus.py"
  - ".agents/skills/kinsta-logs/scripts/validate_performance.py"
session_ids:
  - "5b24e9b7-6f4e-4cf2-bb05-ce90e058d475"
memory_body_ids:
  []
---

# kinsta-logs → report-engine + domain plugin (refactor complete, regression-free)

Refactor of the `kinsta-logs` skill into a shared `report-engine` skill plus a Kinsta domain plugin.
Follows the register design in `aa469dca-ea57-48de-a683-f10f9a771205`; the split moved that register
into the engine without changing its rules.

**Status:** complete. Goal `goal-94f6124e-588e-45f5-810b-df26b0418373` marked complete; `bash check.sh`
ALL GREEN after every phase.

## What moved to `report-engine/scripts/`

| Module | Responsibility |
|---|---|
| `register.py` | Findings lifecycle (Sheet import, adopt/archive, recurrence, candidates). Domain-neutral. |
| `sheets_client.py` | Google Sheets sync via the service account. |
| `kio.py` | Atomic writes (temp + fsync + replace). |
| `interpret.py` | Generic interpretation schema (headline/summary/actions/cards) + validator (word limits, verdict words, every claim cites a data ID, every number sits in the cited data). |
| `validate.py` | Generic report-contract validator (banned verdict words, URL-in-backticks, dashboard section order). |

## What stayed in the plugin, and why

- **`focus.py`** — hard-codes Kinsta metric names (`php_p99`, `stalls`, `concurrency`), so it is
  domain-specific. Initially assumed generic; the plan was corrected.
- **`perf_interpret.py`** — a thin Kinsta adapter supplying the citation vocabulary
  (`valid_ids`, `valid_ids_v2`) and the number pool (`facts_v2`), and re-exporting the generic API so
  callers keep `import perf_interpret as pi` unchanged.
- **`validate_performance.py`** — now a thin Kinsta shim over `validate.py`, supplying the section
  names and internal-name vocabulary (the ~85%-generic / thin-domain-layer split).
- **gather/analyze/sections** — inherently domain-specific.

## Key extraction decisions (the hard-won lessons)

- **Each module is a mix of generic and domain, so extraction is surgical surgery, not a clean file
  move.** `validate_performance.py` and `perf_interpret.py` split exactly at the generic/domain line,
  keeping the domain layer as an adapter.
- **The build skeleton was NOT extracted** — it already lives in `report-export` (`report_blocks.py`,
  the dashboard blocks); there was nothing generic left to lift.
- **The gather scaffolding was NOT extracted** — the six stages are a convention, not a generic code
  module; forcing them into a shared library would recreate the config-DSL trap.

## Import seam

A skill adds `report-engine/scripts` to `sys.path` and imports by name:

```python
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                 "..", "..", "report-engine", "scripts"))
import register, sheets_client
from kio import write_text_atomic
```

## Verification approach

- `bash check.sh` → **ALL GREEN** (test gate, run after each phase).
- Report rebuilt from the same run and diffed → byte-identical except the intentional
  "Chrome UX Report" rename and the response-codes table.

## Deferred / open

- **Toy second plugin** (plan Phase 6) to prove a fresh skill can reuse the engine was not built; the
  seam is already exercised because kinsta-logs now imports the engine, but a fresh plugin is the
  extra proof. Owner decides.
- **Changes uncommitted** — the repo had other pre-existing edits; nothing was committed.

`report-engine/SKILL.md` in the repo documents this architecture and includes a "How to build a new
report skill" template (copy the shape, import the engine, write gather/analyze/sections/config).
