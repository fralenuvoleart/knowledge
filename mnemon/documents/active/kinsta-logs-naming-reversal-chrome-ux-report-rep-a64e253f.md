---
id: "a64e253f-1c1b-482b-94d3-3dd5e9fcd2f6"
title: "kinsta-logs naming reversal — \"Chrome UX Report\" replaces \"PageSpeed CrUX\", plus Tavily removal and F1–F11 fixes (2026-11-14)"
description: "Records the owner's reversal of the 2026-11-11 PageSpeed naming decision (supersedes f69414e5), the removal of Tavily from the kinsta-logs skill in favor of built-in web search, and the F1–F11 patch set; gate green, not committed."
status: "active"
created_at: "2026-11-14T04:10:04.234Z"
updated_at: "2026-11-14T04:10:04.234Z"
content_hash: "0f94913ac91163b6939df619a7cdb6dc1a9d17ba0b513911153ebb7a6daf2a5f"
source_paths:
  - ".agents/skills/kinsta-logs/SKILL.md"
  - ".agents/skills/kinsta-logs/references/performance-analyst.md"
  - ".agents/skills/kinsta-logs/references/conciseness-directives.md"
  - ".agents/skills/kinsta-logs/references/readability.md"
  - ".agents/skills/kinsta-logs/scripts/perf_exec.py"
  - ".agents/skills/kinsta-logs/scripts/perf_analyze.py"
  - ".agents/skills/kinsta-logs/scripts/perf_field.py"
  - ".agents/skills/kinsta-logs/scripts/orchestrator.py"
  - ".agents/skills/kinsta-logs/config/sites/pbservices.ge.json"
  - ".agents/skills/kinsta-logs/scripts/tests/fixtures/error.json_context.json"
session_ids:
  - "5f3d3456-990d-4ece-806f-4cceae4ddf11"
memory_body_ids:
  []
---

# kinsta-logs patches — naming reversal, Tavily removal, F1–F11 fixes

Repo `~/code/automations`, skill `.agents/skills/kinsta-logs/`. Status: **applied, `bash seo/check.sh` ALL GREEN, independently reviewed (one defect caught and fixed), not committed** (the repo had other pre-existing uncommitted edits; no commit made).

## 1. Naming reversal — supersedes f69414e5-c7ea-4c5f-a6c3-6ab57b35da49

The owner's live instruction reversed the 2026-11-11 decision recorded in
`f69414e5-c7ea-4c5f-a6c3-6ab57b35da49` ("PageSpeed Lighthouse" + "PageSpeed CrUX" as permanent house
terms, never "corrected" back to Google's names). The new convention:

| Half | House name |
|---|---|
| lab | PageSpeed Lighthouse |
| field / real-user | Chrome UX Report |

"Forbidden shorthand": **"Lighthouse" or "CrUX" alone** (SKILL.md blacklist mechanism — the owner adds a
term to the blacklist when it leaks). **"PageSpeed CrUX" is now "the old name"** (see
`performance-analyst.md:57`). Any future agent that reads `f69414e5…` must treat it as **superseded on
this point** — do NOT "correct" Chrome UX Report back to CrUX.

Strings live in: `SKILL.md`, `references/performance-analyst.md`, `references/conciseness-directives.md`,
`scripts/perf_exec.py`, `scripts/perf_analyze.py`, `scripts/perf_field.py`,
`scripts/tests/test_actionable.py`, and the site-config comment in `config/sites/pbservices.ge.json`.

The independent reviewer caught one bare "CrUX" left in `perf_field.py` (would leak into report text);
fixed, along with the matching docstrings. Final grep confirms "CrUX" remains only in the intended
forbidden-shorthand / "old name" labels.

## 2. Tavily removed from the skill

KB lookups now use the built-in web search `site:kinsta.com`; no fallback, no `kb_references`. The
`tavily` MCP server remains in `.mcp.json` because `AGENTS.md` lists Tavily as a general web-research
tool — left for the owner to decide whether to remove it there too.

One stale, harmless leftover remains: `scripts/tests/fixtures/error.json_context.json` embeds a retired
report skeleton with a "Kinsta KB References" section. No test reads it; left alone.

## 3. F1–F11 fixes applied

- Readability whitelist added to `readability.md`: Chrome UX Report, PHP seconds, PHP workers, Kinsta APM.
- Two analyst rules in `performance-analyst.md`: signal overlap is summed via `load_ranking` (not raw
  counts); a finding's subject is its `finding` field, not its `evidence`.
- D19 grep audit fixed to skip code blocks and markdown links; the validator is authoritative.
- Machine-columns documented in `SKILL.md`.
- Response-codes rendered as a table instead of a "·"-joined line.
- `report_path` written into `.run_state.json` on build.

F6 (a "Done" finding that fires again — "Closed findings that came back" table) and F10 (an unmapped
finding shows "not measured") were **already implemented** in the report code; no change was needed.

## Verification

`bash seo/check.sh` → ALL GREEN (all 22 kinsta-logs tests, plus seo and report-export suites). Final
grep: no `tavily`/`kb_reference`, and "CrUX" appears only in the intended "forbidden shorthand / old
name" labels.
