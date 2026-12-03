---
id: "2e6e0f6f-284d-4e0a-a2dc-586b14c8842e"
title: "kinsta-logs performance report — builder map and invariants (Nov 2026)"
description: "Which kinsta-logs script builds and validates the executive performance report, how each section is produced, and the rules a change must not break: one source per number, run evidence over register/Sheet, plain-language legends, section-name coupling between builder and validator."
status: "active"
created_at: "2026-11-12T00:06:02.044Z"
updated_at: "2026-11-12T00:06:02.044Z"
content_hash: "ce5ae66448514687ee20a763fc4cde04f5942590f0f43868099c5f9befc9d2a8"
source_paths:
  - "specs/kinsta-performance-report-v2.md"
  - ".agents/skills/kinsta-logs/scripts/build_performance_report.py"
  - ".agents/skills/kinsta-logs/scripts/perf_exec.py"
  - ".agents/skills/kinsta-logs/scripts/perf_analyze.py"
  - ".agents/skills/kinsta-logs/scripts/perf_events.py"
  - ".agents/skills/kinsta-logs/scripts/perf_report.py"
  - ".agents/skills/kinsta-logs/scripts/validate_performance.py"
  - ".agents/skills/kinsta-logs/scripts/access_appendix.py"
session_ids:
  - "08832fa7-5fb1-4aaf-aeef-2aa5d36ed661"
memory_body_ids:
  []
---

# kinsta-logs performance report — builder map and invariants

Status: the v2 design spec (`specs/kinsta-performance-report-v2.md`) was approved by the owner on
2026-11-08 and implemented. Full design — principles, parts A/B/C, the eight pre-report fixes — lives in
that spec and is not restated here. This record keeps the builder map and the invariants a change has to
keep intact. Related records: `c1a31abb-6be1-4dc9-bdd2-a1c356dbef08` (merge spec, path table, two
templates), `0a6e5145-7e64-4d02-8c6e-a792563b5d58` (findings register live).

Exported artifact of the 11 Nov live window (23 pages), outside the repo on purpose:
`~/Documents/Reports/pbservices.ge/kinsta-logs/PDF/report_pbservices.ge_live_202611112253_performance.pdf`
and the same name under `MD/`.

## Where a report comes from

| Script | Role |
|---|---|
| `scripts/build_performance_report.py` | Assembles the Markdown from `perf_context.json` plus the findings register; writes atomically through `kio.write_text_atomic`. Column set is fixed: id, finding, description, evidence, impact, priority, proposed_solution, benefit, status, owner, last_checked. |
| `scripts/perf_exec.py` | CLI entry: measurement → signals → depth analysis (`--no-geoip`, `--run-evidence`, `--geo-cache`, `--update-sheet`). |
| `scripts/perf_analyze.py` | `analyse_depth()`: events, correlation, clusters, time series, cache ratio, load ranking, burst attribution. `_attribute()` groups peak/cluster IPs by ASN/org and country from cached ipinfo.io; when geo is off it returns "not resolved" and adds a coverage note rather than silently dropping the section. |
| `scripts/perf_events.py` | Ordered event timeline (cache flushes, admin plugin/theme actions, ACPT re-patch results, PHP fatals, Kinsta activity log, git commit times as *commit* time). Events get IDs E1… so the report and the analyst cite the same object. |
| `scripts/perf_report.py` | Rendering: latency percentiles, events table, correlation blocks (before → after per event kind), burst/peak section (size vs threads, top URLs, ASN + country, user agents), cache section (HIT/MISS/BYPASS/EXPIRED), unmapped-signal candidates. |
| `scripts/validate_performance.py` | The gate. `DASHBOARD_SECTIONS` must match the headings the builder actually emits. |
| `scripts/access_appendix.py` | Appendix-side rendering. |

## Invariants

1. **One source per number.** Each finding row's Evidence and Impact come from that run's measurements
   (`--run-evidence`, keyed by finding ID). The register's own record is the fallback; the Sheet is never
   consulted for a number. `config/findings-map.json` maps signals to finding IDs — a fired signal with
   no mapping appears as a candidate ("add a finding and map it, or decide it is noise"), never as a
   finding.
2. **Section names are a contract.** The validator checks the literal strings, so renaming a section
   (e.g. "Open high-priority findings" → "Open high-priority tasks") has to change `perf_exec.py`,
   `validate_performance.py`, the export components doc and the spec in the same edit; otherwise the
   build fails at validation.
3. **Human-facing body.** No internal IDs, signal names or raw log lines in the body; body ≤ 3 pages,
   detail in the appendix; every table carries a one-line legend that explains its jargon in plain words
   (percentiles, cache states) so a business reader needs no glossary.
4. **Peak and timeline name the work.** A load claim must say whether it is admin activity (WP-CLI,
   cache flushes, plugin updates) or front-end requests; admin work is housekeeping, not an anomaly, a
   finding or an action — so repeated admin events collapse into one row carrying ×N plus their span
   rather than 40+ identical rows.
5. **Correlation is a lead, not proof.** The before/after block states that a change after an event is a
   lead; no causal wording.
6. **Coverage is visible.** Sources that are absent, capped or uninstrumented are reported with the
   reason (geo-IP off, activity-log fetch failure, line cap), never rendered as a zero.
