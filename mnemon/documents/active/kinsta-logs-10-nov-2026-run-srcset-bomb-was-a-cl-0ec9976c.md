---
id: "0ec9976c-d2a6-495b-a0a5-5c3c94bfc370"
title: "kinsta-logs 10 Nov 2026 run: srcset bomb was a client, p-labels made plain"
description: "pbservices.ge performance run for 08–10 Nov 2026: the 164-request srcset-as-URL burst was client-side, not page markup; p50/p95/p99 wording replaced in the printed report; cache HIT 73.2 %; four \"Fixed on\" cells hold time windows and stay unverified."
status: "active"
created_at: "2026-11-10T03:31:27.050Z"
updated_at: "2026-11-10T03:31:27.050Z"
content_hash: "a48d7d2a4c7daeeefb255faf64fa84cce85ea953304f6951840927ee24ad6029"
source_paths:
  - ".agents/skills/kinsta-logs/scripts/perf_report.py"
  - ".agents/skills/kinsta-logs/scripts/perf_analyze.py"
  - ".agents/skills/kinsta-logs/scripts/perf_exec.py"
session_ids:
  - "2029ce15-a3ee-47bb-8eb8-bf84e4d1f70c"
memory_body_ids:
  []
---

# kinsta-logs 10 Nov 2026 run — findings, and two fixes to the report itself

Follow-up to the merge work in `6f73f641-560c-4753-a2d8-fdcb2a9ce8a5` (stage 1 metric layer) and the
owner decisions in `82f1989d-fb9f-422a-8e17-de36df00df68`. This pass produced the
`report_pbservices.ge_live_202611100200` pair and corrected one diagnosis the previous pass had
guessed at.

Window: 08 Nov 2026 08:25 → 10 Nov 2026 02:00 UTC. Site: pbservices.ge.

## The malformed-URL burst: a client artefact, not a page bug

**Claim tested.** A log line requested a *whole srcset list* as one address, e.g.
`/wp-content/uploads/...-1024x512.jpg%201024w,%20https://pbservices.ge/...-420x210.jpg%20420w,…`
(`%20` = the spaces, `%20https` = the next candidate in the list).

**Evidence from the log.** 164 requests in ten seconds, all from one address `94.59.84.97`, Chrome UA,
08 Nov 10:13:44–10:13:54, during a single page load (four normal image fetches in the same second).
80 were `HEAD`, 84 `GET`. Of the malformed ones: 80 answered 301 (trailing-slash rule), 80 answered 404,
20 fell through to WordPress — and those 20 are where the 6.4 PHP-seconds went.

**Why it is not the page.** A browser splits `srcset` into candidates and fetches one; it never sends the
list, and it does not `HEAD` images during a page load. The live HTML was then checked directly: 12
attributes carry a full srcset and every one is a proper `srcset`, `data-srcset` or `imagesrcset` — none
is in `src`. So the page as served is fine.

**Reusable rule.** A URL that is a URL-encoded attribute value is client-side until the live HTML says
otherwise. Verify the rendered markup before naming a template as the cause — the earlier hypothesis
("something copies srcset into src") was a guess the HTML does not support and was retracted to the
owner. `HEAD` requests on image URLs in a page load are the tell that a tool, preloader or extension is
doing the parsing, not the browser.

The `image-list-url` hypothesis in the register was reworded to offer the third option ("the client is a
tool that parses srcset itself") in `confirm_with`; the report card for it now reads unknown-why for that
one client with "recheck the markup only if the burst returns" as the next step.

## Report wording: no p50 / p95 / p99 in the printed report

The owner said the percentile labels were not clear for a business report. Substitutions applied:

| Was | Now |
|---|---|
| `p50 s` / `p95 s` / `max s` (latency table) | `Half under (s)` / `95 % under (s)` / `Slowest (s)`, with a one-line gloss above the table |
| headline `p99 1.40 s` | `99 % of PHP requests under 1.40 s` |
| history columns `PHP p99 s`, `Max page s` | `99 % under (s)`, `Slowest page (s)` |

Touched: `perf_report.py` (latency table header + `RUN_FIELDS` labels), `perf_analyze.py` (headline and
key-figures rows), `perf_exec.py` (metric rows). Keep the internal metric keys (`php_p99_s`,
`max_total_s`) unchanged — only the labels were renamed, so the history comparison still lines up.

## Context numbers from this window

- **Nginx page-cache HIT rate 73.2 %** — 621 of 848 entries over 8 h 34 min, against a >50 % target.
  This is the page-cache subset only, not all requests.
- **1 853 PHP requests** (down from 2 640), 99 % under 1.40 s, slowest page 2.15 s, 0 stalls, 0 5xx,
  peak 8 in flight at PHP.
- Latency by page type (half under / 95 % under / slowest, seconds): other 1560 · 0.28 / 0.66 / 2.15;
  service 60 · 0.58 / 1.36 / 1.86; post 167 · 0.53 / 1.15 / 1.93; homepage 61 · 0.61 / 1.14 / 1.36.

## Open item for the next run

Four findings have a **"Fixed on" cell holding a time window** (`06 Nov 17:08–23:50 UTC`) instead of a
date. The report therefore lists them under "Not verified" and skips the before/after comparison for
them. Setting those cells to `2026-11-06` restores the comparison — no code change is needed.

## Outputs

- `~/Documents/Reports/pbservices.ge/kinsta-logs/MD/report_pbservices.ge_live_202611100200_performance.md`
- `~/Documents/Reports/pbservices.ge/kinsta-logs/PDF/report_pbservices.ge_live_202611100200_performance.pdf`
  (typst, VALIDATE: ALL PASSED)
