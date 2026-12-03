---
id: "0a6e5145-7e64-4d02-8c6e-a792563b5d58"
title: "kinsta-logs stage 3 register live — 18 findings adopted, Status «Closed» and Priority «Does not apply»"
description: "Stage 3 completion record: the 18-row Findings sheet adopted into the JSON register, multi-value Status precedence, the owner's vocabulary decision (Closed replaces Dismissed; Does not apply sorts last), Sheet dropdown limits, and the remaining spec open items."
status: "active"
created_at: "2026-11-08T02:27:58.348Z"
updated_at: "2026-11-08T02:27:58.348Z"
content_hash: "abccb370a192d96c84ca2f3487d9ec8ff29a60b4862f8e5a399d11ed1bbda293"
source_paths:
  - ".agents/skills/kinsta-logs/scripts/register.py"
  - ".agents/skills/kinsta-logs/scripts/tests/test_register.py"
  - ".agents/skills/kinsta-logs/scripts/perf_metrics.py"
  - ".agents/skills/kinsta-logs/config/defaults.json"
  - "specs/kinsta-performance-merge.md"
session_ids:
  - "73b6c491-6227-4d57-963e-e92dcc23df13"
memory_body_ids:
  []
---

# kinsta-logs stage 3 — register seeded from the live Sheet, vocabulary settled

Follows `aa469dca-ea57-48de-a683-f10f9a771205` (stage 2–3 code: signal semantics, seven perf/criteria
fixes, register design) — that design still stands. This pass records the live adoption and the owner
vocabulary decisions taken after it. Earlier evidence: `de296628-165e-437c-b98a-3fe5ac724a63`
(Evidence column), `6f73f641-560c-4753-a2d8-fdcb2a9ce8a5` (spec + stage 1).

**Status:** stage 3 complete. The 18 rows of the owner's Findings sheet are adopted into
`~/Documents/Reports/pbservices.ge/kinsta-logs/history/findings.json`; register and signal tests green.
Stage 4 (two report templates, performance first in each, plus validators) is next.

## Register rules proven this pass

- **JSON is authoritative; the Sheet is a human layer.** The register keeps machine-measured fields
  (Evidence, Impact); text typed into those columns is reported as a machine conflict and never
  overwrites the register. A Sheet cell is not evidence.
- **Rows are found by ID, never by position.** Reordering or sorting the Sheet is safe; renumbering IDs
  is not, and a run aborts on a stale Sheet rather than overwriting it.
- **Adoption is idempotent.** Owner-added rows are adopted; orphaned register rows are reported, not
  recreated; a closed finding is never reported as new.
- **Status precedence for multi-value cells.** The Sheet already held `Kinsta Ticket, Monitor` and
  `Partly done, Monitor`, so a run splits the cell: `Closed` anywhere hides the row everywhere,
  `Done`/`No action` anywhere makes it a summary line, anything else puts it in the table.
- Live run: 18 rows adopted, statuses `Done` ×9, `Kinsta Ticket, Monitor`, `Kinsta Ticket`,
  `Partly done, Monitor`, `Investigation`, `Monitor` ×2, `Open` ×2, `No action`. Report would show 8,
  summary line 10, hidden 0.

## Owner vocabulary (approved 2026-11-08)

- **Priority `Does not apply`** — a collaborator proposed a finding and the owner judged it not
  relevant to this site. It stays visible, sorts last after P3, and leaves the open counts. The owner
  rejected `Evaluate` (disliked the word) and `N/A` ("not clear"), so the label is spelled out.
- **Status `Closed` replaces `Dismissed`** — hides the row from every report, including recurrence.
  `Dismissed` read as slightly harsh in a Sheet others may see; `Closed` is neutral bookkeeping.
  `Dismissed` is still honoured as the earlier word so a stale cell cannot make a row reappear.
- Only the owner can add `Closed` and `Does not apply` to the Sheet dropdowns: column types cannot be
  edited through the API. Typing them works but Sheets flags the cell invalid until the options are
  added; the Sheet note (A2) documents the intended vocabulary.

## Verification

- `test_register.py`: 16 tests pass (adoption, three-way match, recurrence, orphans, stale write,
  unknown status, `Closed` hides, `Dismissed` still hides, `Does not apply` ranks last).
- Whole gate: ALL GREEN — six test files, 0 failed.

## Carried open items (spec, not defects)

- **5 — two parsers.** `perf_metrics` imports `parse_apache_ts` from `log_parse`, but reports total and
  PHP time separately while `log_classify.rt` is PHP time. Unifying them would change the numbers in the
  existing management report, so it was deferred.
- **6 — concurrency anchor.** The metric anchors on total request time and is documented as an upper
  bound; outside-PHP wait is treated as queueing before PHP. Equally arbitrary as PHP alone, so left
  documented rather than changed.

## Sources

- `.agents/skills/kinsta-logs/scripts/register.py`
- `.agents/skills/kinsta-logs/scripts/tests/test_register.py`
- `.agents/skills/kinsta-logs/scripts/perf_metrics.py`
- `specs/kinsta-performance-merge.md`
- `~/Documents/Reports/pbservices.ge/kinsta-logs/history/findings.json` (generated, outside the repo)
