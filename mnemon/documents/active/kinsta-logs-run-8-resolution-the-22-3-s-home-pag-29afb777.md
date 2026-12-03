---
id: "29afb777-72de-4565-8070-ef85eb773202"
title: "kinsta-logs run 8 resolution — the 22.3 s home-page request was a hosting-network address, not admin work; fix-date defect closed"
description: "Resolution record for the 11 Nov 2026 pbservices.ge kinsta-logs run: how the 22.3 s PHP request was attributed (AS9009 M247 address, not the admin WP-CLI batch), how the admin/test exclusion shifted the page-404 figure, and the state of the shipped report after the signal and fix-date fixes."
status: "active"
created_at: "2026-11-12T03:31:26.991Z"
updated_at: "2026-11-12T03:31:26.991Z"
content_hash: "ccb8492d44d8d7b3591d3d56e85a002dd2da6ef56e10d119e92471ecaee97921"
source_paths:
  - ".agents/skills/kinsta-logs/scripts/signals.py"
  - ".agents/skills/kinsta-logs/scripts/perf_exec.py"
  - ".agents/skills/kinsta-logs/scripts/tests/test_signals.py"
  - ".agents/skills/kinsta-logs/config/signals/base.json"
  - ".agents/skills/kinsta-logs/references/site-context.md"
session_ids:
  - "7db1c5d7-58e9-4b2f-9697-6fb464d5f83a"
memory_body_ids:
  []
---

# Run 8, closed: what the 22.3 s request actually was

Supersedes the open question left in `59fa824a-2982-48e8-bcf0-befc8f035aeb` (run 8 state record) and
depends on `bb1bb301-a982-471e-80b1-dee116a87ff9` (owner correction: a signal must fire on the failure it
names, never on a 200).

Site `pbservices.ge`, window **11 Nov 2026 06:57 → 22:52 UTC**. Skill:
`~/code/automations/.agents/skills/kinsta-logs/`. Report and PDF:
`~/Documents/Reports/pbservices.ge/kinsta-logs/MD|PDF/report_pbservices.ge_live_202611112253_performance.*`

## The card that confused the owner

The P0 card read *"We do not yet know whether the admin WP-CLI batch or the front-end home-page request
accounts for the 22.3 s"* — which invites the reader to suspect their own admin work. The owner pushed
back: he runs Automations with LLMs and WP-CLI, so a "it might be you" card is both alarming and useless
without evidence. The fix was to answer the narrower question the logs can settle instead of leaving an
open fork.

## Attribution, from the access log

| Fact | Evidence |
|---|---|
| `146.70.231.4`, one `GET /`, 200, 08:37:58 UTC | slowest-request row, ref `R1` |
| 22.311 s of the 22.312 s spent inside PHP | same row (`php` vs `total`) |
| AS9009 **M247 Europe SRL** — hosting/VPN provider | IP org lookup (`country/org/hostname` dict) |
| Not admin (`180.194.197.6`, `180.194.204.139`, `180.194.202.116`) and not the server (`92.5.53.199`, site profile `server_ips`) | address comparison |
| WP-CLI batch 08:25–10:46 is a separate actor with no command inside 08:30–08:40 | Kinsta activity log entries |

Conclusion now printed first on the card: **one address on a hosting network fetched the home page once,
waited 22.3 s, and left.** The batch did not make the request. The only honestly unresolved part is
whether the batch slowed the server while that request ran — kept as the last line, not as the headline.

## Knock-on from excluding admin traffic

Admin IPs live in the site profile (`admin_ips`) and `claudetest`-style query parameters are stripped.
That removed a 404 that had come from the owner's own admin session, so the page-404 line moved from
**39 requests / 20.9 PHP s → 38 / 20.4**, and the summary text, the new-finding candidate row and the
appendix were updated together. Any future number in that family must come from the same post-exclusion
pass; quoting the pre-exclusion figure alongside it is what made the earlier interpretation check fail
("the number 20.9 is not in the data it cites").

## Fix-date defect: closed

`59fa824a` recorded that *What changed* printed "no fix date in the Sheet" because `perf_exec.py` branched
on the literal string `"after Fixed on"`, which nothing writes. The branch now keys off the register's real
fix-date field, so the table prints *"reappeared after the fix date 06 Nov 17:08–23:50 UTC"* (#8, legacy
301s) and *"07 Nov 2026 (nginx rule by Kinsta)"* (#9, missing static files). The WS Form row (#24) no
longer appears in *What changed* at all: the signal now requires a 4xx/5xx, so a 200 config fetch —
the normal path — is quiet.

## Verification used

`scripts/tests/test_signals.py` covers the four cases directly (real 200 → 0, admin 401 → 0, visitor 401 →
1, visitor 200 → 0) plus `test_c7_a_200_is_not_a_401_recurrence`; `bash seo/check.sh` → ALL GREEN;
report rebuild → `VALIDATE: ALL PASSED`; PDF exported (16 pages at last build, typst). When a fixture and
a live pack disagree, check the fixture rows first — the failing
`test_access_signals_fire_on_the_fixture` was a stale fixture, not a broken signal.
