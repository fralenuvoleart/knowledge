---
id: "9cfa290b-4918-4399-8553-fc702f3b460f"
title: "Kinsta performance-script evaluation and merge decision into kinsta-logs (Nov 2026)"
description: "Evaluation of an uploaded Kinsta access-log performance skill against the existing kinsta-logs skill: overlap map, three unique metrics worth merging, blockers, and the recommended merge path."
status: "active"
created_at: "2026-11-07T23:51:49.590Z"
updated_at: "2026-11-07T23:51:49.590Z"
content_hash: "1c24be61047b44d80582a5351662749ed365fb0e537e8b11af1e9a3238b46e73"
source_paths:
  - "AGENTS.md"
  - ".agents/skills/kinsta-logs/SKILL.md"
  - ".agents/skills/kinsta-logs/scripts/fetch_logs.sh"
  - ".agents/skills/kinsta-logs/scripts/kinsta_rpc.sh"
  - ".agents/skills/kinsta-logs/scripts/log_parse.py"
  - "seo/check.sh"
session_ids:
  - "7a307729-eb48-40e0-b198-c9fd735b0e97"
memory_body_ids:
  []
---

# Kinsta performance-script evaluation and merge decision

Assessment of an uploaded two-file skill (111-line `SKILL.md` checklist + 124-line access-log parser)
against the existing `kinsta-logs` skill in `~/code/automations`. Measured on the same real data, not
by reading alone. Nothing was changed in the repo as a result of this evaluation.

## Verdict

- **Incorporable, but not copy-in.** It needs re-cutting to the repo's conventions first.
- **Seamless integration has exactly one route:** fold the engine into `kinsta-logs`. A separate
  skill would duplicate ~600 lines of fetch/retry/orchestrator/report plumbing; routing logs through
  `seo/pipeline.py` would break the deliberate design (Kinsta is not in `capabilities.json`, and
  `kinsta-logs` imports nothing from `seo/` — logs are volatile tails bounded by a 20,000-line cap,
  not dated windows).
- **~2/3 overlap** with `kinsta-logs`; **zero overlap** with the 13 `seo-*` reports (they read
  GSC/GA4/Ads/DataForSEO; none read server logs).

## Evidence

Method: fetched 3,000 live access-log lines (07 Nov 2026, 17:08–23:50 UTC) from the pbservices.ge
Kinsta environment and ran both analysers on the identical file.

| | Uploaded skill | `kinsta-logs` today |
|---|---|---|
| Requests parsed | 2,999 | 3,000 |
| PHP requests | 961; p50 0.40s / p95 0.67s / p99 1.04s | average 0.37s, max 1.42s only |
| Total vs PHP time split | yes | no — one blended number |
| Peak PHP concurrency | 2 of 8 threads | not computed |
| WS Form fallback signal | 53 hits, 31 × `401` on `/wp-json/ws-form/v1/form/12/full/` | not computed |
| Cache, bots, geo, probes, PDF | no | yes, far richer |

The uploaded parser's field mapping is correct on the real format: last field = PHP time,
second-to-last = total time (confirmed from the token distribution across all 3,000 lines).

## Three genuinely new capabilities (the merge case)

1. **PHP time separated from total time**, with p50/p95/p99 — answers whether a slow page is PHP work
   or waiting outside PHP, which is exactly what a Kinsta support ticket needs.
2. **Peak concurrent PHP requests against the 8-thread limit** — a headroom fact no current report states.
3. **WS Form REST-fallback signal** — 53 hits, 31 of them `401` on the form config, referred from real
   service pages.

Everything else in its checklist is the existing skill, done less well.

## Blockers to a straight copy-in

- Hardcoded site/env IDs, server IP and mu-plugin path inside `SKILL.md`; the repo keeps these in
  `config/defaults.json` and `references/site-context.md`. As written it only works for one site.
- No `license`/`compatibility` frontmatter, no shared sections, no handoff to `report-export`; output is
  a chat table plus a hand-made Sheet.
- No tests — `seo/check.sh` only compiles/tests `kinsta-logs`, `report-export` and `seo/`.
- **Quiet false pass:** the script prints `No matching lines.` and **exits 0** when it parses nothing.
  In a pipeline that reads as "no regressions". Observed on a short sample before the full log run —
  precisely the failure mode the repo's evidence rules exist to prevent.

## Recommended merge path

Engine into `kinsta-logs` as a performance pass; site-specific baseline stays where that skill keeps it:

- script into `kinsta-logs/scripts/`, reusing `log_parse.py`;
- PHP/concurrency/stall metrics added to `log_classify.py`;
- success criteria and baseline text as `references/performance-baseline.md`;
- env IDs, server IP and ticket timestamps into existing `site-context.md` and `kinsta-history.md`.

Management-facing report unchanged; the technical performance view comes out of the same run. No
fourth skill. Next step, if approved, is a `specs/` document with acceptance criteria.

Caveat to state plainly: this is a single-site, server-specific tool. After the merge `kinsta-logs`
stops being purely generic — it gains pbservices.ge-specific thresholds. Judged a fair trade, but a real
change in that skill's character.

## Verified vs assumed

Verified: file contents; live log format and field mapping; both analysers on 3,000 real lines; the
diagnostic mu-plugin `wp-content/mu-plugins/zz-cache-flush-logger.php` (15.6 KB, 6 Nov) present on disk
in `~/code/pbservices`; `kinsta` present in `.mcp.json`; coverage of `seo/check.sh`.

Assumed, untested: that the WS Form `401`s mean visitor-facing form failures; that `[cache-flush]`
markers currently appear in the error log.
