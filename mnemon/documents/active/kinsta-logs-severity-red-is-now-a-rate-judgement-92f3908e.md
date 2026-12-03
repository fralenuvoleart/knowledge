---
id: "92f3908e-5b8f-4114-afbe-e49f301ff4ab"
title: "kinsta-logs severity: red is now a rate judgement — lead gate retired (21 Nov 2026)"
description: ""
status: "active"
created_at: "2026-11-21T04:42:47.952Z"
updated_at: "2026-11-21T04:42:47.952Z"
content_hash: "208f7a7a731082bfa88d61567e3a22a410ddf45eedd652e0f79d10a28fb5d47e"
source_paths:
  - ".agents/skills/report-engine/scripts/anomalies.py"
  - ".agents/skills/kinsta-logs/config/defaults.json"
  - ".agents/skills/kinsta-logs/scripts/perf_exec.py"
  - ".agents/skills/kinsta-logs/scripts/tests/test_p2_actions.py"
session_ids:
  - "733c70ba-14b2-41ff-90a4-f4c858d1e939"
memory_body_ids:
  []
---

# kinsta-logs severity: red is a rate judgement — lead gate retired

Implements the design proposed in `5f6197c0-af86-49af-b3b9-8505e2f84286`; supersedes the severity section of `cabf07f2-a0a8-42d7-b719-5623eb06397c`, which still describes the retired lead gate.

## Severity change

`anomalies.severity` no longer lead-gates red. `critical_impact` / `critical_excess` are retired and removed from the config ("the old lead gate, dropped 21 Nov"). Red is now a pure rate judgement: a flagged row is red when it is surely at least 3× the rest of the site (for rates, the bottom of the 95% range); amber otherwise; grey on a small sample.

The "Weekly Leads at risk" column remains, but as an honest cost display rather than a severity/promotion gate — a steep rate on a small segment stays visible even when its lead count is under 1.

Confirmed on the 20 Nov live run: Visitors from RU (15.4% abandon vs 2.0% rest, <1 lead/week) now renders red on page 1, which the old lead gate would have held back to amber/appendix.

## Connection-note evidence gate

`perf_exec._connection_note` previously inferred "loads normally" from the absence of an LCP flag. That also covered "too few LCP samples to know", so a high-abandonment group could be narrated as "page fine" with no evidence. Fixed: the note now fires only when the group also has `lcp_n ≥ 50` (enough LCP samples to actually know), and only for groups visible on page 1.

## Source files

- `.agents/skills/report-engine/scripts/anomalies.py`
- `.agents/skills/kinsta-logs/config/defaults.json`
- `.agents/skills/kinsta-logs/scripts/perf_exec.py`
- `.agents/skills/kinsta-logs/scripts/tests/test_p2_actions.py`
