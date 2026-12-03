---
id: "00b6f843-a90d-4b6e-b1fe-dfa138f40e18"
title: "kinsta-logs report prose rule — keep the numbers, drop the jargon labels, never a bare verdict (D20, Nov 2026)"
description: "Owner-defined, permanent rule for the prose of the kinsta-logs performance report: headline, summary points and action lines keep concrete measurements but carry no jargon labels (p99, PHP seconds, workers, TTFB, HIT, 404s) and no verdict without a number; finding cards and tables are exempt. Records the two failed attempts that shaped it, where the rule lives in the skill, and the D20 audit check."
status: "active"
created_at: "2026-11-11T00:45:56.255Z"
updated_at: "2026-11-11T00:45:56.255Z"
content_hash: "b657294df3a11c4fc4ffa1219fe784bb921c9cdc561d00fe685a546aa3b85a30"
source_paths:
  - ".agents/skills/kinsta-logs/SKILL.md"
  - ".agents/skills/kinsta-logs/references/performance-analyst.md"
  - ".agents/skills/kinsta-logs/references/conciseness-directives.md"
  - ".agents/skills/kinsta-logs/references/analyst-rules.md"
session_ids:
  - "972d2f4e-e3fa-4620-8a0d-ff6ae46d6ce3"
memory_body_ids:
  []
---

# kinsta-logs report prose rule (owner, 2026-11-11)

Repo `~/code/automations`, skill `.agents/skills/kinsta-logs/`. Report under revision:
`~/Documents/Reports/pbservices.ge/kinsta-logs/…/report_pbservices.ge_live_202611102317_performance.pdf`.
Builds on the one-report merge and the typography/table-labelling corrections
(`ca2ebd84-7a00-4c3e-ab83-e02dcdccdc0f`, `025170f3-d6bb-4b99-9f0c-18e48d14243e`,
`d9563418-e2c7-473d-89f6-9650a6b81636`), which define structure, headings and table semantics.

**Status: rule permanent and applied; report rebuilt and exported; gate ALL GREEN.**

## The rule

Scope is **the prose only** — the headline, the summary points, and the action titles and reasons. That is
the text a non-technical reader (business owner, site owner) follows start to finish. Two failures are
banned there:

1. **The jargon label** — `p99`/`p95`, "PHP seconds", "workers"/"threads", "PHP-FPM", `TTFB`/`CrUX`/`LCP`/
   `INP`/`CLS`, `HIT`/`MISS`/`BYPASS`/`EXPIRED`, "404s"/"4xx", "5xx".
2. **The bare verdict** — "the server stayed fast", "pages were healthy", "performance was good". A verdict
   with no measurement cannot be weighed.

What it asks for instead: keep the number, name it in plain words. "99 % of pages were built in 1.2 s";
"242.5 seconds of server work, about a quarter of the total"; "all 8 processing slots were busy"; "served
from cache"; "pages that no longer exist". A number keeps its plain unit even when the metric has a
technical name ("1.19 s before the server starts answering", not "TTFB 1.19 s").

**Finding cards and tables are exempt** and keep the exact terms and figures; the appendix is the
engineer's part. The rule stops where the sentences stop.

## Why it is shaped this way (the two corrections)

- First draft applied the plain-word rule to *everything*, including cards and tables. Owner: "I said only
  for prose! cards and tables are fine."
- Second draft then dropped the measurements themselves, opening with "The server stayed fast". Owner: "Not
  good, now you oversimplified… I need permanently a precise middleground. Good to use metrics, but not
  jargon specific terms like p99."

The middle ground is the rule as stated: **measurement yes, jargon label no, verdict-instead-of-number no.**

## Where it lives (one statement of the rule per artefact)

- `SKILL.md` — "Plain prose (permanent rule, owner 2026-11-11)".
- `references/performance-analyst.md` — "Plain words in the prose" with the substitution table
  (p99 → "99 of every 100 pages", PHP seconds → "seconds of server work", workers → "processing slots",
  HIT → "served from cache") and the card/table exemption.
- `references/conciseness-directives.md` — **D20**, plus the Directive Compliance Audit.
- `references/analyst-rules.md` — D20 in the pre-finalize checklist.

## The D20 audit check

Reads `$RUN_DIR/perf_interpretation.json` and scans **only** `headline`, `summary` and `actions`; cards
(and therefore tables) are not scanned, so a citation id such as `S:page-404-via-php` or the ordinary
English word "hit" does not trip it. Two regexes: an uppercase jargon set and a lower-case set
(`p99/p95`, `php seconds`, `php time`, `php-fpm`, `workers?`, `threads?`, `404s?`, `4xx`, `5xx`). Any hit
prints `FAIL:` with the offending sentence, otherwise `PASS`.

## Verification of the applied run

- Report prose rewritten to the rule: headline carries four measurements, no jargon, no verdict; the four
  summary points and three action lines follow the same shape.
- Cards restored to their technical wording ("404s through PHP", "PHP seconds", "Real-user TTFB").
- `bash seo/check.sh` → ALL GREEN; `VALIDATE: ALL PASSED`; PDF re-exported.

## Open, deliberately not done

Front-page terms that remain outside the prose — the open-findings table (Sheet finding names such as "PHP
threads limit reached") and key-number tile labels ("Workers Used · estimate") — are table/tile territory.
Changing them is a code change plus a Sheet rename, not a prose edit, and needs an explicit owner decision.
