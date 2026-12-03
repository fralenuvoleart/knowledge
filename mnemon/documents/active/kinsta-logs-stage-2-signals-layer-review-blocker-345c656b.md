---
id: "345c656b-967c-4972-87f6-ce3e7b9647e9"
title: "kinsta-logs — stage 2 signals layer, review blocker fixed, gate green (Nov 2026)"
description: "Stage 2 of the kinsta-logs performance merge: config-driven signal packs with fired/quiet/not-instrumented states, a blocker-level independent review of stage 1 and its seven fixes (concurrency ties, C4 unmeasured PASS, hardcoded thresholds, pattern ordering, stall split, comma times, unknown operator), the query-string matcher bug, and the access-log field layout confirmed from a real log."
status: "active"
created_at: "2026-11-08T02:13:11.444Z"
updated_at: "2026-11-08T02:13:11.444Z"
content_hash: "0dd42e392495e9caf354b6b59d40359b9e69d9b71029db79e72c126dbc894aca"
source_paths:
  - ".agents/skills/kinsta-logs/scripts/signals.py"
  - ".agents/skills/kinsta-logs/scripts/perf_metrics.py"
  - ".agents/skills/kinsta-logs/scripts/criteria.py"
  - ".agents/skills/kinsta-logs/config/signals/base.json"
  - ".agents/skills/kinsta-logs/config/signals/diagnostics.json"
  - ".agents/skills/kinsta-logs/config/defaults.json"
  - ".agents/skills/kinsta-logs/scripts/tests/test_signals.py"
  - ".agents/skills/kinsta-logs/scripts/tests/test_criteria.py"
  - "specs/kinsta-performance-merge.md"
session_ids:
  - "76ec9c73-401a-4b90-a3ed-b0aabfdc30d1"
memory_body_ids:
  []
---

# kinsta-logs — stage 2 signals built, stage 1 review blocker cleared

Successor to `6f73f641-560c-4753-a2d8-fdcb2a9ce8a5` (spec approved, stage 1 metric layer green, review
still running). That document's "review still running" line is now obsolete; everything else in it
stands, and the register/Status rules it records are unaffected.

**Status (2026-11-08):** spec approval stands. Stage 1 (metric layer) and stage 2 (signals layer)
implemented; `bash seo/check.sh` **ALL GREEN** across six test files. An independent review of stage 1
returned **blocker**; all seven substantive findings are fixed and tested. Stage 3 (findings register)
not started. Spec tier remains authoritative: `specs/kinsta-performance-merge.md`.

## Signal layer (stage 2)

Two config packs ship: `config/signals/base.json` and `config/signals/diagnostics.json`;
`scripts/signals.py` evaluates them. Eleven signals on the real log.

A row has **three** states, and the third is what stops silence from being read as health:

| State | Meaning |
|---|---|
| `fired` | matcher hit, count + first evidence lines |
| `quiet` | marker present in the log, matcher did not hit |
| `not instrumented` | the line that would carry the marker never appears — the signal cannot be judged |

`not instrumented` requires the diagnostic markers from the mu-plugin; a missing marker means
"we cannot see this", never "nothing happened". Adding a signal needs config only, no code (A2 proven
by a test with a temp pack); an unknown source is an error, not a silent pass (A3).

### The matcher bug the tests caught

Signals were matching the URI **without** the query string. `?fdp_query_menu=true`, `?blackhole=`,
`?s=` all live in the query, so `fdp-loopback` reported `quiet` while the requests were in the log.
Fixed: **signals match the full URI; page-type classification still uses the path only** (correct for
it, since a query string does not change a page's type — covered by its own test).

Second time a test caught a defect that would have been reported as "quiet". Treat any `quiet` row as
unproven until the matcher is checked against the raw log.

## Review findings, all fixed

| Finding | Fix |
|---|---|
| Concurrency counted touching requests as overlapping (A ends as B starts → peak 2) | sort ends before starts; touching fixture added |
| **C4 printed PASS with no measurement** — no high-value request read as "zero 5xx" | `high_value_requests` counted; `high_value_5xx` is `None` when nothing was seen; empty log / no profile → NOT VERIFIABLE with a reason |
| Thresholds hardcoded (`STALL_MIN_S`, `SLOW_PHP_S`, literal `> 10`) | moved to `config/defaults.json` + site profile; test proves changing one changes the verdict |
| Exact-before-wildcard depended on JSON key order | patterns scored globally (`("*", -len, pattern)`); shuffle test keeps `/blog/` as the index |
| Stalls included requests that never used PHP | split into `stalls` (PHP-relative) and `slow_without_php`; `max_total_s` counts page requests only, `max_total_any_s` added |
| Comma-separated upstream times lost the total (`0.400, 1.100`) | parser handles the list; fixture added |
| Fixture was not a real access-log line | a captured live line is parsed, UA containing spaces, n=20 so p95 ≠ p99 |
| Unknown operator crashed the criteria run | returns NOT VERIFIABLE with the reason |

Also: `scripts/tests/test_criteria.py` now exists under the name the spec uses, and the signal tests
carry the spec's names. `load_profile` merges generic defaults and sets a `generic` flag for sites with
no profile.

Two review nits were **not** adopted and are recorded as spec open items: item 5 (two parsers —
`perf_metrics` imports `parse_apache_ts` but does not unify with `log_classify.rt`, because unifying
would change numbers in the existing management report) and item 6 (concurrency anchored on `total`,
documented as an upper bound rather than changed).

## Access-log field layout — confirmed, not assumed

Kinsta lines end with four trailing tokens. The **fourth from last is a gzip ratio**, not a time:
numeric for css/js/svg/html, `-` for every jpg/png/webp/woff2 in a 2,600-row sample. So the last two
fields are **total time, then PHP time**, and `log_classify.rt` (the PHP time) is a different field from
what the perf report quotes. A review claim that 6.59 was a ratio was verified against the real log
before being accepted — the parser was already right.

Real-log run (3,000 access lines, 5–7 Nov error log):

```
form-rest-fallback  54 fired   legacy-service-301  22 fired   frl-option-not-registered 14 fired
php-handled-404     17 fired   cache-flush-full     6 fired   slow-req-gap               6 fired
patchstack-update-call 1 fired acpt-files-fallback 260 fired
fdp-loopback / junk-data-urls / ewww-background: quiet
```

C1 PASS 1.415 s, C2 PASS 1.036 s (p99), C3 NOT VERIFIABLE (no thread count), C4 PASS (1,189 high-value
requests, 0 × 5xx); no profile → C4 NOT VERIFIABLE.

## Open question for the owner

`acpt-files-fallback` fires 260 times while every entry says `driver=redis, redis_test=OK now`. Two
readings, neither chosen: (1) the fallback happened and was re-patched — the count is churn, signal is
right; (2) the marker fires on detection even when healthy — then it needs a required-substring
(`driver=files`) and drops to quiet. Reading (2) would add a required-substring field to the signal
format.

## Next

Stage 3, the findings register: JSON authoritative, six human columns imported from the owner's Sheet,
recurrence, orphans, Dismissed — the rules already pinned in `6f73f641` and in the spec.
