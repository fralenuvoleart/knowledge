---
id: "bb1bb301-a982-471e-80b1-dee116a87ff9"
title: "kinsta-logs signals — evidence must be the failure the finding names, not any hit (Nov 2026)"
description: "Owner correction that a 200 config fetch cannot evidence a 401 finding, that a Done finding must not reappear in \"What changed\" without a real-traffic failure in the window, plus the implemented fix (status constraint in the signal, admin/test traffic excluded, source fix dates surfaced) and its validation results."
status: "active"
created_at: "2026-11-12T03:20:32.235Z"
updated_at: "2026-11-12T03:20:32.235Z"
content_hash: "f2372c1b110e51cc0dbff27366167870322d1b2d0e7f6da74bed748e5fc63ad6"
source_paths:
  - ".agents/skills/kinsta-logs/config/signals/base.json"
  - ".agents/skills/kinsta-logs/scripts/signals.py"
  - ".agents/skills/kinsta-logs/scripts/perf_exec.py"
  - ".agents/skills/kinsta-logs/scripts/tests/test_signals.py"
  - ".agents/skills/kinsta-logs/references/site-context.md"
session_ids:
  - "9f102ca9-9915-4fb7-bedf-006a1b2f0b0e"
memory_body_ids:
  []
---

# Signals must fire on the failure, not on any hit (Nov 2026)

## The owner's correction

The performance report listed finding #24 "WS Form config 401" under **What changed** with the
assessment *"Showed up again — no fix date in the Sheet; check the fix is still in place"*, and a
yellow (warn) badge. Two things were wrong, in the owner's words:

1. The event "did not occur" in the last runs — the only hits were his own test page loads.
2. Both hits were **200**s, not the 401 the finding is named after; a yellow assessment is a claim
   that there is an issue, and a 200 is the normal path.

> "If form last run the event did not occur, you don't have to report it again in 'What changed'."
> "But you are missing the most important criteria: both times it was a 200 — not the 401, while the
> assessment with yellow button suggests there is an issue."

Root cause was in the signal, not the wording: `form-rest-fallback` matched only the URI regex
(`^/wp-json/ws-form/v1/(config|form/\d+/full)`), so **one** request of any status re-entered the
window as a Done finding.

## What was implemented

- **Signal carries the failure.** `config/signals/base.json` (kinsta-logs skill) now matches
  `{"uri": "^/wp-json/ws-form/v1/(config|form/\\d+/full)", "status": "^[45]\\d\\d$"}`; title and
  hypothesis reworded to "Form config fetched over REST **and failed**". A successful 200 fetch is
  listed under `rules_out` as the normal path.
- **Admin and test traffic never counts as evidence.** `admin_ips` in the site profile
  (`references/site-context.md`, here `180.194.197.6`, `180.194.204.139`, `180.194.202.116`) and
  test-style query parameters (`claudetest…`) are filtered before signals count rows in
  `scripts/signals.py` / `perf_metrics.py`.
- **Assessment columns name the real fix date.** In `scripts/perf_exec.py` `what_changed`, closed
  findings read "after the fix date 06 Nov 17:08–23:50 UTC" (#8) and "07 Nov 2026 (nginx rule by
  Kinsta)" (#9) instead of the false "no fix date in the Sheet".

## Validation (the acceptance criteria that were used)

```
test 200 (the real hit)  -> count 0, statuses None
admin 401                -> count 0, statuses None
visitor 401              -> count 1, statuses {'401': 1}
visitor 200              -> count 0, statuses None
```

- `pytest` over `tests/test_signals.py`: 0 failed, including
  `test_c7_a_200_is_not_a_401_recurrence`, `test_c7_the_site_admin_and_a_test_click_are_not_evidence`,
  `test_c7_what_changed_names_the_fix_date`.
- `bash seo/check.sh` → `ALL GREEN`; rebuilt report `VALIDATE: ALL PASSED`, 16 pages.
- Rebuilt report: no WS Form row in "What changed"; appendix #24 reads "0 (quiet)".

## Knock-on effects worth knowing

- Excluding the owner's admin 404 legitimately moved the dead-page candidate from 39 requests /
  20.9 PHP seconds to **38 / 20.4**; every place quoting the number (summary sentence, candidate
  row, appendix) had to move together, and the validate gate rejects a number absent from its cited
  signal data ("INTERPRETATION FAIL: 20.9 is not in the data it cites").
- The shipped test fixture had a 200 config line that used to fire the signal; it now needs the
  401 line to prove firing (`test_access_signals_fire_on_the_fixture` expected count 2, now 1).
- This generalises: any signal whose finding name asserts a specific failure must constrain
  `status` (or the equivalent field), or a normal successful request will re-open a closed finding.

Related: `64689e63-1e4a-4057-961f-5b1282b2fe6c` (admin activity must not lengthen the report — same
"admin work is not evidence" principle applied to report size),
`ca2ebd84-7a00-4c3e-ab83-e02dcdccdc0f` (one performance report per run).
