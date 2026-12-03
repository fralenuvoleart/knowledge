---
id: "069fadab-b231-4086-827b-b89a8b05c5d9"
title: "kinsta-logs — live findings register at 28 rows, pivot-legend skip fix, probe user-agent needs a Bot Protection exception (10 Nov 2026)"
description: "State record after the 10 Nov 2026 kinsta-logs pass on pbservices.ge: the owner's Findings sheet now holds 28 rows (8 × P0), the register's adopt() now skips the pivot count block below the table, the probe user-agent must be whitelisted in MyKinsta Bot Protection, and the skill defects still awaiting the owner's approval."
status: "active"
created_at: "2026-11-10T02:34:06.131Z"
updated_at: "2026-11-10T02:34:06.131Z"
content_hash: "ad2cbc6447f32c684bfd967b722a409c3f7fc8731716c294f0d27c885bb211fe"
source_paths:
  - ".agents/skills/kinsta-logs/scripts/register.py"
  - ".agents/skills/kinsta-logs/scripts/sheets_client.py"
  - ".agents/skills/kinsta-logs/scripts/orchestrator.py"
  - ".agents/skills/kinsta-logs/scripts/build_performance_report.py"
  - ".agents/skills/kinsta-logs/scripts/probe_urls.py"
session_ids:
  - "4171fabe-500d-4d5e-86a2-0d49b2dad7d7"
memory_body_ids:
  []
---

# kinsta-logs — register at 28 findings, legend rows skipped, probe UA whitelisted

Follows `0a6e5145-7e64-4d02-8c6e-a792563b5d58` (register live at 18 rows, Status/Priority
vocabulary), `c1a31abb-6be1-4dc9-bdd2-a1c356dbef08` (the spec and the JSON+Sheet split) and
`aa469dca-ea57-48de-a683-f10f9a771205` (signal semantics, register design). Those still stand; this
pass records a later live state and two concrete fixes.

**Status:** the owner's Sheet is the source of truth for the human columns and now holds **28
findings**. Register replay against it is a no-op. Remaining skill defects are listed but **not
implemented** — the owner has not yet chosen which to run.

## Live Sheet state (read this pass)

- Spreadsheet `19B-sLKNKNMFh9hwkPmZVPlRpq--0OdwamXE_QuvEtkE`, range `Findings!A1:K60`.
- 28 findings. Priority split: **P0 8, P1 6, P2 7, P3 3**; status split: Done 6, Open 7,
  Investigation 3, Monitor 6.
- New P0 items that did not exist in the 18-row state:
  - **#23 Warmer blocked by Bot protection** — since Bot protection went on (6 Nov) the scheduled
    warmer runs leave no result; last full run 6 Nov 06:02–06:28 UTC, 607/607 OK. Mitigation in the
    Sheet: whitelist user agent `SevallaCacheWarmer/1.0` (done 9 Nov), PR #17 live so
    `/warmer/status` records every run.
  - **#21 Cache bypasses** — 15–21 % of visits still skip the cache and cookies do not explain it;
    the cache watcher only refills after purges, so the next step is finding which requests are
    BYPASS (139 of 520 "other" requests in the 08–09 Nov cache log).
  - **#22 Full cache flushes** — sitewide purges still fire from unknown triggers despite them being
    disabled in the Kinsta MU plugin.
- #24 WS Form config 401 is P1/Monitor: the 401s came from admin pages, so no public-page form
  failure was proven; re-check after each plugin update.

## Register fix — the pivot legend block is not a finding

Root cause: the small count block below the findings table (header `Status | WordPress | Status |
Count`, then `Done | 6 | P0 | 8`, …) has no ID and no priority/status/owner/plan, so `adopt()` skipped
its rows but the earlier rule minted one as an owner-added finding.

Rule now in `register.py` (`adopt()`, around lines 120–133):

- a row with no ID and no Finding text is never a finding (blank/ghost row);
- a row with no ID and none of the human fields (priority, status, owner, plan) is a legend row and
  is skipped, even when it carries a numeric count;
- a row with only a title is still adopted (guarded by test).

Replay against the live Sheet: `adopted []`, `archived [1…28]` (the 24 previously orphaned IDs
reconciled), `findings 28`, nothing written back. Tests:
`test_a_legend_row_below_the_table_is_not_minted_as_a_finding` and
`test_a_row_with_only_a_title_is_still_adopted` both PASS, 0 failed.

## Bot Protection covers our own tools too

The performance probe sends a fixed user agent, `Kinsta-Log-Analyzer-Probe/1.0 (+internal
verification; not organic traffic)`, and Bot Protection answers it 403. The fix is on the Kinsta side
only: MyKinsta → site → Tools → Bot Protection → Exceptions, same control the owner used on 9 Nov for
the warmer (the activity log records *"Add a new User agent exception (SevallaCacheWarmer/1.0 …)"*).
Whether Kinsta matches the string exactly or as a prefix was not confirmed (the Exceptions section of
the Bot Protection doc was cut off), so paste the whole string.

## Defects found but not fixed (awaiting the owner's choice)

1. The performance draft never builds: the draft puts owner plan text into the actions block and
   plan prose like "verified for the paths above" trips the no-verdict-words check, so the run warns
   and continues with no draft.
2. Every rebuild stamps a new report filename (`build_performance_report.py`; no `--out`), so
   duplicates accumulate.
3. No KB fallback: Tavily returned HTTP 432 this run and the report carried that verbatim; a
   built-in search scoped to `kinsta.com` would have cited the Bot Protection doc.
4. The error table can render under a "this window" heading when the Kinsta error log ends before
   the window (7 Nov vs 08–09 Nov), because the builder does not suppress it.
5. Two different window lengths in one deliverable (management 24 h, performance up to 40 h under
   the 8 000-line cap) — documented, but a reader comparing them will trip.
6. Proposed nicety: the report should print the exact `findings-map.json` line to paste (e.g.
   `"29": ["signal:script-404-via-php"]`) instead of "map it or dismiss it".
