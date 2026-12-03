---
id: "03a35225-0ef6-4008-8e40-84e3b943a4ab"
title: "kinsta-logs D20 prose rule — final blacklist form (owner, 2026-11-11)"
description: "Final, owner-approved form of the kinsta-logs plain-prose rule D20: a short blacklist (pXX, \"percentile\", CrUX) plus \"no verdict without a number\", instead of a whitelist of allowed terms; cards and tables exempt. Corrects the term policy recorded in 00b6f843."
status: "active"
created_at: "2026-11-11T01:01:40.615Z"
updated_at: "2026-11-11T01:01:40.615Z"
content_hash: "766488a2a79a7add2caef5913402608b9526fb124463b2951bbefea5312b716c"
source_paths:
  - ".agents/skills/kinsta-logs/SKILL.md"
  - ".agents/skills/kinsta-logs/references/performance-analyst.md"
  - ".agents/skills/kinsta-logs/references/conciseness-directives.md"
  - ".agents/skills/kinsta-logs/references/analyst-rules.md"
session_ids:
  - "ee0742e2-43d8-41a6-95ef-56de546c8907"
memory_body_ids:
  []
---

# kinsta-logs D20 — the prose rule is a blacklist, not a whitelist

Repo `~/code/automations`, skill `.agents/skills/kinsta-logs/`. This **corrects the term policy** in the
earlier rule document `00b6f843-a90d-4b6e-b1fe-dfa138f40e18`, which recorded a keep-list of four terms and
listed `TTFB`/`LCP`/`INP`/`CLS` and "PHP seconds" among the banned labels. That is no longer the rule; the
scope, the exemption and the anti-verdict half of `00b6f843` still stand.

**Status: owner-approved, applied in all four skill artefacts, gate ALL GREEN, report re-exported.**

## The rule as it now stands

Scope unchanged: **the prose** — headline, summary points, action titles and reasons — i.e. the text a
non-engineer follows top to bottom. **Finding cards and tables are exempt** and keep every exact term and
figure.

1. **Never a verdict without a number** — "the server stayed fast", "pages were healthy", "performance was
   good", "the cache did well". Say what was measured and how much: "the slowest page took 2.3 s",
   "242.5 PHP seconds, about a quarter of the total", "all 8 PHP workers were busy".
2. **Never a blacklisted term.** The blacklist is short and closed: `pXX` (`p50`/`p95`/`p99`),
   "percentile", `CrUX`. These mean nothing outside a performance tool.
3. **Everything else is allowed by default** — 404s, 5xx, HIT/MISS/BYPASS, "8 PHP workers", "PHP seconds",
   TTFB/LCP/INP/CLS all read fine. Only the owner adds a term to the blacklist, and only when a reader asks
   what it means.

Every summary point and the headline still carry at least one number.

## Why the shape changed

The first two drafts were whitelists: name the allowed terms, forbid the rest. That made the assistant the
authority on the list, and it grew wrong in both directions — first banning terms the owner wanted kept, then
being asked to add "TTFB/LCP/INP/CLS, PHP seconds" back. The owner's correction was structural:

> Instead of whitelisting, is it not easier to blacklist terms like pXX and CruX?

A blacklist is shorter, stops growing, and leaves the default in the owner's favour: a term is usable unless
it has actually been ruled out. The exact wording of the keep-list was never the point; the two real rules are
"a number, not a mood" and "no tool-only shorthand".

## Where it lives

- `SKILL.md` — "Plain but precise prose (permanent rule, owner 2026-11-11)"; blacklist stated inline.
- `references/performance-analyst.md` — "Plain and precise prose (owner, 2026-11-11)", with the
  write/drop substitution table (p99 → "99 % of pages were built in 1.2 s").
- `references/conciseness-directives.md` — **D20**, the checklist entry, plus the audit script.
- `references/analyst-rules.md` — the one-line D20 rule in the analyst checklist.

The D20 check reads `$RUN_DIR/perf_interpretation.json`, scans only `headline`, `summary` and `actions`, and
fails on exactly three things: a blacklisted term, a headline carrying a bare verdict, a summary point with no
number. It no longer polices any other vocabulary — that was the point of the change.

## Verification (this pass)

- The 2026-11-10 11:52 → 23:16 UTC performance report passes D20 unchanged; `bash seo/check.sh` → ALL GREEN;
  `test_signals.py` 0 failed; PDF re-exported at
  `~/Documents/Reports/pbservices.ge/kinsta-logs/PDF/report_pbservices.ge_live_202611102317_performance.pdf`.
- The register kept 7 runs: the same window was replaced, not appended.
- Passing headline, for reference: "99 % of pages were built in 1.2 s and the slowest took 2.3 s; 642 404s used
  242.5 PHP seconds, about a quarter of the total, and two short bursts filled all 8 PHP workers."
