---
id: "95e74940-5d43-4ee8-b91e-6b525d730071"
title: "kinsta-logs performance merge — revised design after owner corrections (Nov 2026)"
description: "Revised architecture for merging the uploaded performance analyser into kinsta-logs: owner's three corrections, per-site profile, signal packs vs plugin checks, graceful-degradation matrix, and where run history must live."
status: "active"
created_at: "2026-11-08T00:03:09.013Z"
updated_at: "2026-11-08T00:03:09.013Z"
content_hash: "7a0189ebe69c3b097c454fbbbfaf26fe5af624f9747da15d9dc1eb5ac1b6549a"
source_paths:
  - ".agents/skills/kinsta-logs/scripts/analyze_logs.py"
  - ".agents/skills/kinsta-logs/scripts/log_classify.py"
  - ".agents/skills/kinsta-logs/scripts/orchestrator.py"
  - ".agents/skills/kinsta-logs/config/defaults.json"
  - "seo/runs.py"
session_ids:
  - "bbf7ccd6-8071-4666-8b82-df65f47d8f7f"
memory_body_ids:
  []
---

# kinsta-logs performance merge — revised design (Nov 2026)

Follow-up to `9cfa290b-4918-4399-8553-fc702f3b460f` (evaluation and merge decision). That document
settled *whether* to merge. This one records the owner's corrections and the resulting architecture.
**Status: proposal only — no repo change made; two owner decisions still open.** The spec file
`specs/kinsta-performance-merge.md` was offered but not written.

## Owner corrections that changed the design

1. **Generalise, do not pin to one site.** The skill should work for pbservices.ge *and* other sites
   when tools are available, degrading gracefully when not.
2. **Temporary instrumentation must degrade.** `zz-cache-flush-logger.php` is a temporary mu-plugin;
   its output must not be required for the skill to run.
3. **Hypothesis-agnostic, not plugin-focused.** WS Form is today's leading hypothesis, not the skill's
   subject. Tomorrow's cause may be another plugin, an outgoing HTTP call, a cron, or a cache drop —
   the skill must be able to test a *different* hypothesis without code changes.

## What a run saves today vs. what the merge adds

Runs already persist everything under `<reports_root>/<site>/kinsta-logs/runs/<env>-<timestamp>/`
(raw logs, probe files, `context.json`, findings) with published copies in `MD/` and `PDF/`.
The gap is **history, not data** — nothing compares one run to the next, and "baseline" in
`orchestrator.py` means the fixed probe-URL list, not stored numbers.

The merge adds four saved artefacts: PHP p50/p95/p99 with the count of requests actually using PHP;
peak concurrency with the requests that filled it; stall events with exact UTC time, URL, total vs
PHP time; and every fired signal with counts, timestamps and pass/fail against the site's criteria.
Plus one append-only per-site/per-env history file so consecutive runs are comparable.

## Where history must live (verified quirk)

`seo/runs.py prune` deletes any `<site>/<skill>/runs/*` folder containing `.run_state.json`, and
kinsta-logs runs carry one — so a history file inside `runs/` would be wiped by a command owned by a
different skill. It belongs in `<site>/kinsta-logs/history/`, beside `MD/` and `PDF/`, which prune
never touches. Note this is pre-existing: prune already deletes old kinsta-logs run folders today.

## Three layers (the core of the revision)

- **Metric layer** — fixed and generic: volume, status codes, PHP percentiles, total-vs-PHP split,
  concurrency, errors, bots, cache, geography.
- **Signal layer** — configuration, not code. Each signal object states what to match, which
  hypothesis it supports, what confirms it, what rules it out, and what evidence it needs. A fired
  signal yields an evidence row, never a conclusion. Adding tomorrow's cause is a config entry.
- **Query layer** — one filter command over the same logs (URI, status, IP, user-agent, referer, time
  window). Without it the skill is a fixed detector set that can only test hypotheses someone already
  wrote down.

mu-plugin markers (`[slow-req]`, `[cache-flush]`, `[acpt-files]`) become one signal pack labelled
temporary instrumentation; remove the plugin and that pack reports "not run" while everything else
continues from the access log.

## Judgement currently hardcoded, to be externalised

- `HIGH_VALUE_PATHS = /checkout|/cart|/my-account|/pricing|/signup` (`log_classify.py:202`) — none of
  these exist on pbservices.ge, so the business-impact rule has never fired there.
- 2 s / 5 s slow and severely-slow thresholds.
- Bot verdicts and cache/5xx/business-impact rules written as Python strings inside
  `analyze_logs.py` (the "DYNAMIC CONTEXT INJECTION" block that builds `llm_instructions`).

Target: one profile per site, `config/sites/<site>.json` over defaults in `config/defaults.json` —
thread limit, thresholds, criteria, this business's high-value paths (service pages, contact, form
pages), which signal packs apply, and what is optional.

## Degradation rule

**Absent is never "clean"; it is "not checked."**

| Missing | Report behaviour |
|---|---|
| Diagnostic mu-plugin | "not instrumented — these checks were not run"; access-log findings stand |
| Thread limit unknown | report raw peak, no "x of N" verdict |
| No site profile | built-in defaults, criteria marked generic |
| Cache-perf log absent | cache section falls back to the header probes |
| Live page unreachable (bot challenge) | probes marked unavailable, log findings stand |
| Not Kinsta | refuse and say why |

## Scope and next steps

Not a copy-in: roughly four scripts, two config files and tests. Recommended merge target stays
`kinsta-logs` (a separate skill would duplicate ~600 lines of fetch/retry/orchestrator/report
plumbing; routing logs through `seo/pipeline.py` would break the deliberate design since Kinsta is
not in `capabilities.json` and kinsta-logs imports nothing from `seo/`).

Open decisions before writing the spec: (1) technical performance view as a second report type under
kinsta-logs or a section inside the client-facing management report (recommendation: separate);
(2) whether criteria carry pass/fail verdicts or only the numbers.
