---
id: "6e0d44a5-425b-4393-9803-99f39300ffae"
title: "kinsta-logs prose readability gate — an independent reviewer runs before the build (owner, Nov 2026)"
description: "Owner rule and implementation: the kinsta-logs report prose is checked by a reader who did not write it (never the analyst, never a script), via prose_for_review.py + references/readability.md, and the report is not built until the reviewer answers clean. Records the rationale, the 25-of-27 rewrite pass on the 2026-11-10 report, and the renderer fixes made while gating."
status: "active"
created_at: "2026-11-11T03:19:35.998Z"
updated_at: "2026-11-11T03:19:35.998Z"
content_hash: "69f3bee5acc296b2ca8de5fc7aff47ae3f0fca49127de4971ed4331136998180"
source_paths:
  - ".agents/skills/kinsta-logs/SKILL.md"
  - ".agents/skills/kinsta-logs/references/readability.md"
  - ".agents/skills/kinsta-logs/scripts/prose_for_review.py"
  - ".agents/skills/kinsta-logs/scripts/tests/test_prose_review.py"
  - ".agents/skills/kinsta-logs/scripts/build_performance_report.py"
session_ids:
  - "d9840f0f-a61d-47cc-899b-05c5204c9c27"
memory_body_ids:
  []
---

# Prose readability gate for the kinsta-logs report (owner, 2026-11-11)

Repo `~/code/automations`, skill `.agents/skills/kinsta-logs/`. Report under revision:
`~/Documents/Reports/pbservices.ge/kinsta-logs/` (`live-2026-11-10_231707`, window 10 Nov 11:52 → 23:16 UTC).

**Status: permanent and applied.** The gate is part of `SKILL.md`; the report was rebuilt, `VALIDATE: ALL
PASSED`, PDF re-exported, `bash seo/check.sh` ALL GREEN.

Extends the prose rules already recorded: the D20 plain-prose rule
(`00b6f843-a90d-4b6e-b1fe-dfa138f40e18`), its blacklist form
(`03a35225-0ef6-4008-8e40-84e3b943a4ab`), and the burst/concentration signal work
(`5dce941c-cd0a-4eec-9a3d-54451a6fccc6`). Those say *what* the prose must contain; this record says
*who is allowed to approve it*.

## The rule

The English of the report is checked by a reader that did not write it. Not the analyst who wrote the
prose, not a script, not a list of banned words. The report is not built until that reviewer answers
`clean` — the same weight as an uncited claim, i.e. a build that skips it is invalid.

Owner's words that produced the rule: for an English reader "the logic, the flow and English expressions
doesn't make any sense", and the enforcement question was answered with "the readability check has to be a
reviewer".

## Why a reviewer and not a lint

The analyst re-reading its own sentences approves the same failure it just wrote; the earlier plain-word
passes show this — they fixed vocabulary while the sentences still did not follow one another. A linter
can catch a banned term or an unpaired bracket, not whether a paragraph reads as an argument. So the
mechanical checks stay (they are cheap regression guards) and readability is judged independently.

## Mechanism

1. `python3 .agents/skills/kinsta-logs/scripts/prose_for_review.py "$RUN_DIR/perf_interpretation.json"`
   prints **only the prose**, numbered — headline, summary points, action titles and reasons, card
   conclusions/observations/next steps. The 2026-11-10 report produced 27 numbered lines.
2. The reviewer receives that text plus `.agents/skills/kinsta-logs/references/readability.md` (the
   standard: plain words, one idea per sentence, explicit subject, no verdict without a number, logic that
   carries from line to line).
3. The reviewer answers either `clean` or a list keyed to the printed line numbers with rewrites. The
   rewrite must keep every figure, because the numbers are cross-checked against the cited signals.
4. `SKILL.md` Step 5 ("Readability review — mandatory, before the build") makes this a gate, not advice.

**Result on the first run: 25 of 27 lines rewritten.** Examples of what the reviewer rejected:

| Before | After |
|---|---|
| "10 minutes held half of them" | "The 404s came in bursts, 41 in the busiest minute" |
| "Two short spells filled all 8 PHP workers, spending 1.3 s" | "Twice, all 8 PHP workers were busy at the same time. That lasted 1.3 s in total." |
| "Queueing reached the 8-worker ceiling twice" | "Queued requests hit the 8-worker limit twice, briefly." |
| "C3 carries a number from MyKinsta" | "The capacity check carries a figure from MyKinsta." |

The extraction script keeps the reviewer's input honest: if the prose lives in JSON fields, the reviewer
must see the same strings the PDF will print, in the same order, so a line number is unambiguous.

## Renderer fixes made while gating

The gate surfaced defects in the build path, all fixed and covered:

- `cards()` / `_cites()` had been deleted in an earlier edit, leaving `NameError: name '_cites' is not
  defined` and blank cards; both restored in `build_performance_report.py`.
- `next_id` is now threaded into `what_changed()` and `patterns_table()`, so an unmapped signal shows the
  exact snippet to paste into `findings-map.json` instead of a bare "map it".
- The report gained its `## 📈 Timeline` section fed by `body_charts`.
- Card log tables must have exactly three column names (`["What", "Detail", "Requests"]`); a wrong head
  aborted the export with `items[0].logs[0].head must be 3 column names`.
- Evidence tables for a cost now open with the two owner questions — "N requests — a burst?" and "From a
  single client?" — then the ranked clients/URLs/referers; signals under 3 requests skip the questions.

Tests: `scripts/tests/test_prose_review.py` (reviewer input is prose only), plus
`test_actionable.py`, `test_report_v2.py`, `test_review2_fixes.py`, `test_signals.py`.

## Open

The burst threshold ("what counts as a burst") is still an unsettled rule; the table states the count and
the window and leaves the Yes/No to the owner. See `5dce941c-cd0a-4eec-9a3d-54451a6fccc6` for the signal
fields behind it.
