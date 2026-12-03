---
id: "aa469dca-ea57-48de-a683-f10f9a771205"
title: "kinsta-logs stages 2–3 implemented — signal semantics, perf/criteria defect fixes, findings register design"
description: "Implementation record for the kinsta-logs merge: signal packs now match full URIs and distinguish not-instrumented from quiet, seven review defects in perf_metrics/criteria were fixed (concurrency touching, C4 unverifiable, thresholds to profile, pattern scoring, stall split, comma timings, unknown operator), and register.py makes JSON authoritative with the Sheet as a human layer (multi-value status precedence, Dismissed, orphans). Includes the acpt-files-fallback open question and the spec open items."
status: "active"
created_at: "2026-11-08T02:22:18.640Z"
updated_at: "2026-11-08T02:22:18.640Z"
content_hash: "9e23f6f4e600cda3a59fbb62c69d5231561fda433bd7ce90b63d5b3e28c330b8"
source_paths:
  - ".agents/skills/kinsta-logs/scripts/register.py"
  - ".agents/skills/kinsta-logs/scripts/signals.py"
  - ".agents/skills/kinsta-logs/scripts/perf_metrics.py"
  - ".agents/skills/kinsta-logs/scripts/tests/test_register.py"
  - ".agents/skills/kinsta-logs/scripts/tests/test_signals.py"
  - ".agents/skills/kinsta-logs/scripts/tests/test_criteria.py"
  - ".agents/skills/kinsta-logs/scripts/tests/test_perf_metrics.py"
  - ".agents/skills/kinsta-logs/config/defaults.json"
  - "specs/kinsta-performance-merge.md"
session_ids:
  - "15e24442-4462-4593-bf2e-e0e05e1205f9"
memory_body_ids:
  []
---

# kinsta-logs stages 2–3 — code in, gate green

Follows `c1a31abb-6be1-4dc9-bdd2-a1c356dbef08` (the spec: 14 acceptance criteria, path table, two report
templates) and `de296628-165e-437c-b98a-3fe5ac724a63` (Evidence column populated, rows where the log
contradicts "Done"). The path rule and the ticket-inside-solution decision from `baef813c` still stand.

**Status:** stage 2 (signals + performance criteria) and stage 3 (findings register) implemented;
`seo/check.sh` ALL GREEN across six test files. Three owner decisions still open, listed at the end.

## Signals

- **Signals match the full URI, query string included.** Page-type classification still uses the path
  only. This was a real bug caught by a test: `?fdp_query_menu=true`, `?blackhole=` and `?s=` live in the
  query, so `fdp-loopback` printed `quiet` while the requests were in the log. Second time a test caught
  something that would have been reported as "quiet" — treat a `quiet` row as needing a check.
- **No diagnostic markers → `not instrumented`, never `quiet`.** An unknown source is an error, not a
  silent pass. A missing mu-plugin reports not-instrumented.
- Signal test names renamed to the names the spec uses; the shipped packs load.
- Real run (3,000 access lines + 5–7 Nov error log): `form-rest-fallback` 54, `legacy-service-301` 22
  (`/ru/service/…` still redirecting), `frl-option-not-registered` 14, `php-handled-404` 17,
  `cache-flush-full` 6, `slow-req-gap` 6 (11.67 s POST admin-ajax), `patchstack-update-call` 1
  (api.patchstack.com 4.88 s), `acpt-files-fallback` 260; `fdp-loopback`, `junk-data-urls`,
  `ewww-background` quiet.

### Open: `acpt-files-fallback` fires 260× on a healthy cache driver

Every firing entry also says `driver=redis, redis_test=OK now`. Two readings, owner's call:

1. The fallback really happened and was re-patched shortly after → signal correct, count is churn.
2. The marker fires on detection alone → noise; it should require `driver=files` to fire.

If (2), the fix is a required-substring field in the signal format and that row drops to quiet. If (1),
row 11 on the owner's sheet is still alive despite "Done".

## Perf metrics and criteria — seven defects fixed after review

The review returned blocker; all seven held up when verified, plus two nits that were pushed back on.

1. **Concurrency** counted touching requests as overlapping. A request that ends exactly when the next
   starts is not concurrent: the sort key is inverted so ends come first (peak 2 for two requests
   starting at the same instant). Touching fixture added.
2. **C4 printed PASS with no measurement** — no high-value request read as "zero 5xx". Now
   `high_value_requests` is counted and `high_value_5xx` is `None` when nothing was seen, so an empty log
   or a run without a profile yields NOT VERIFIABLE ("not measured in this run").
3. **Thresholds were hardcoded** (`STALL_MIN_S`, `SLOW_PHP_S`, `> 10`). Moved to
   `config/defaults.json` (`stall_s`, `slow_php_s`, `page_over_s`) merged with the site profile, with a
   `generic` flag for sites that have no profile. A test proves changing one changes the verdict.
4. **Exact-before-wildcard depended on JSON key order.** Patterns are now scored globally
   (`("*", -len, pattern)`); a shuffle test proves `/blog/` stays the index and `/ru/novosti/` stays the
   blog list while `/ru/blog/` is a post.
5. **Stalls included requests that never used PHP.** Split into `stalls` (PHP-relative) and
   `slow_without_php`; `max_total_s` counts page requests only and `max_total_any_s` was added.
6. **Comma-separated upstream times lost the total** (`0.400, 1.100`); parser and fixture fixed.
7. **Unknown operator crashed**; now NOT VERIFIABLE with the reason.

The C4 fixture is a captured live line with spaces in the user agent, n=20 so p95 ≠ p99.

### Access-log field semantics (verified, not assumed)

The Kinsta line tail is `… referer ua ip "/index.php" <gzip ratio> <total> <php>`. The 4th-from-last
field is numeric for css/js/svg/html (24, 93, 14) and `-` for every jpg/png/webp/woff2 (200 samples), so
it is a compression ratio and the last two fields are total and PHP time. A review claim that 6.59 was a
ratio was checked against the data before accepting; the parser as written was right.

## Findings register (stage 3)

`scripts/register.py` — JSON is authoritative, the Sheet is the human layer.

- Live state: `~/Documents/Reports/pbservices.ge/kinsta-logs/history/findings.json`.
- **Rows are found by ID, never by position**, so the owner can sort or reorder the sheet freely. Two
  rules: never renumber IDs, and a run that finds the sheet changed under it aborts as stale instead of
  overwriting.
- **Idempotent adoption**: the 18 existing rows were adopted once, typed IDs kept, no duplicates.
- **Machine fields vs human fields**: text typed into a machine field (Evidence) is reported as a
  `machine_conflict` alongside the measured value, never silently overwritten. Unknown columns are
  ignored and partial sheets preserved.
- **Status controls visibility.** `Dismissed` is silent even when the finding fires; a closed finding is
  never reported as new; an unrecognised status shows the finding rather than hiding it; an orphaned
  sheet row is reported, not recreated.
- **Multi-value status is supported with a precedence order**, because the sheet already held
  `Kinsta Ticket, Monitor` and `Partly done, Monitor`. Status and Owner are single-select dropdowns that
  are *not* strict, so combined values are accepted but flagged invalid by Sheets — precedence has to be
  explicit or the verdict is arbitrary.
- Reporting hides Dismissed and ranks by priority; an extra priority value sorts last.
- First real run: 18 rows read and adopted; statuses Done 9, Monitor 2, Open 2, Investigation 1,
  Kinsta Ticket 1, "Kinsta Ticket, Monitor" 1, "Partly done, Monitor" 1, No action 1. Report would show
  rows [1, 2, 3, 6, 7, 12, 13, 14]; summary line only [4, 5, 8, 9, 10, 11, 15, 16, 17, 18].

## Pushed back, recorded as spec open items

- **Two parsers (item 5).** Adopted half: `perf_metrics` imports `parse_apache_ts` from `log_parse`, and
  documents that `log_classify.rt` is PHP time while perf reports quote total and PHP separately. Full
  unification was refused because it would change the numbers in the existing management report.
- **Concurrency anchor (item 6).** Documented rather than changed: anchoring on `total` instead of `php`
  is equally arbitrary, so the function states plainly that its figure is an upper bound and treats
  outside-PHP wait as queueing before PHP.

## Awaiting owner

1. `acpt-files-fallback` — churn indicator or noise needing `driver=files` (above).
2. **Priority label for "raised, not applicable"** — the owner rejected `Evaluate`. Offered `N/A`
   (softest, says the thing does not apply rather than judging the colleague), `Declined`, `Rejected`.
   Distinction to keep: **Priority = N/A keeps the row visible in the report** as raised-and-answered;
   **Status = Dismissed hides it everywhere, permanently.** Both can be true at once.
3. **Owner column** — two rows hold `Francesco, Kinsta` in a single-select dropdown; either add a
   combined option or pick one, because a run cannot decide which of two people owns an action.
