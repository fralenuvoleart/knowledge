---
id: "59fa824a-2982-48e8-bcf0-befc8f035aeb"
title: "kinsta-logs run 8 (11 Nov 2026) — report shipped, \"no fix date in the Sheet\" is a generator defect at perf_exec.py:655, 39 page 404s proposed as finding #29"
description: "State record for the 11 Nov 2026 kinsta-logs performance run on pbservices.ge: window and headline numbers, the two open actions the report asks for, the newly located What-changed defect (fix dates printed as missing because perf_exec.py reads a string nothing writes), and the page-404 signal proposed as Sheet finding #29."
status: "active"
created_at: "2026-11-11T23:07:12.383Z"
updated_at: "2026-11-11T23:07:12.383Z"
content_hash: "4f954343294cfba79a755ff9b7659e4a480e39365d9f66595ffe0696050b6b9a"
source_paths:
  []
session_ids:
  - "eb253dd9-86cb-4092-a7a2-3f867145bc91"
memory_body_ids:
  []
---

# kinsta-logs run 8 — pbservices.ge live, 11 Nov 2026

Continues the register series in `069fadab-b231-4086-827b-b89a8b05c5d9` (28-row register, 10 Nov) and
`0a6e5145-7e64-4d02-8c6e-a792563b5d58` / `aa469dca-ea57-48de-a683-f10f9a771205` (register rules, signal
semantics). This pass did not change the skill; it produced a report and located one defect.

Paths (outside the session workspace, so given absolutely):
`~/code/automations/.agents/skills/kinsta-logs/scripts/perf_exec.py`,
`~/Documents/Reports/pbservices.ge/kinsta-logs/history/findings.json`.

## Deliverable

- `~/Documents/Reports/pbservices.ge/kinsta-logs/MD/report_pbservices.ge_live_202611112253_performance.md`
- `~/Documents/Reports/pbservices.ge/kinsta-logs/PDF/report_pbservices.ge_live_202611112253_performance.pdf`
  (23 pages, typst). `VALIDATE: ALL PASSED`, 8 runs registered, last window
  **11 Nov 2026 06:57 → 22:52 UTC**, 8 000 log lines, 3 063 PHP requests, 1 212.4 PHP seconds.
- 20 live probes: every page/category URL 200; `/wp-login.php` 404; `/wp-json/wp/v2/users/me` 401;
  `/` and `/ru/` HIT with edge cache.

## Findings worth carrying forward

- **Fix-date reporting is broken in the generator, not in the Sheet.** The *What changed* table prints
  "no fix date in the Sheet" for #8 and #9 although the register holds `06 Nov` and `07 Nov`. Cause:
  `perf_exec.py` around lines 651–655 branches on `"after Fixed on"` in the evidence text, a string
  nothing writes. The owner has not authorised a skill edit, so the wrong line shipped in this PDF.
  Any future run will repeat it until the branch matches the field the register actually writes.
- **Page URLs answered by WordPress with a 404** is a recurring candidate (`page-404-via-php`): 39
  requests, 20.9 PHP seconds, 33 distinct URLs, seen in 6 of 8 runs. Not in the Sheet — needs either a
  new finding (#29 suggested) plus a `findings-map.json` entry, or a dismissal.
- **Done findings that reappear**: #8 301s answered by PHP (19), #9 missing static files (29, e.g.
  `/appsettings.json`, `/auth.json`), #24 WS Form config over REST (1). All three still want the fix
  confirmed on live, since the Sheet records only a fix date, not a re-measurement.
- **PHP time hot spots**: one home-page request spent 22.3 s inside PHP at 08:37:58 UTC, in a gap
  between WP-CLI commands of the 08:25–10:46 plugin batch, so it is not attributable to traffic. All 8
  PHP workers were busy 12.1 s total across 30 episodes; 17 concurrent at 19:50 from two Georgian
  addresses. `/.well-known/` probes (25) cost 14.1 PHP s and missing static files 24.1 PHP s.
- **Tavily regression**: the Kinsta KB lookup returned HTTP 432, so the KB checks fell back to the
  built-in `site:kinsta.com` search. Same failure as the 10 Nov run.

## The three actions the report asks for

1. Send Kinsta the 22.3 s timestamp and request the PHP trace.
2. Identify the 19:50 burst client and rate-limit or deny it in MyKinsta.
3. Answer missing config filenames and `/.well-known/` with an nginx 404 instead of PHP.
