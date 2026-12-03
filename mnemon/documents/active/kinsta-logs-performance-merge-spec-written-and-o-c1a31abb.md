---
id: "c1a31abb-6be1-4dc9-bdd2-a1c356dbef08"
title: "kinsta-logs performance merge — spec written and owner's final answers (Nov 2026)"
description: "Third phase of the kinsta-logs performance merge: specs/kinsta-performance-merge.md now exists (14 acceptance criteria, path table, signal packs, both report templates); owner confirmed merge, the full bilingual path table, a JSON+Sheet split of the findings register, and the no-5xx criterion. Supersedes the \"spec not yet written\" status of 82f1989d/baef813c."
status: "active"
created_at: "2026-11-08T00:47:49.601Z"
updated_at: "2026-11-08T00:47:49.601Z"
content_hash: "e3a330f8cc8545421322c89b90b18f4516fe7f263ad5b795a8778da0b8e022ae"
source_paths:
  - "specs/kinsta-performance-merge.md"
  - ".agents/skills/kinsta-logs/references/site-context.md"
  - ".agents/skills/kinsta-logs/references/kinsta-history.md"
session_ids:
  - "8c78fe26-ab31-4790-9b0f-eb41baffad83"
memory_body_ids:
  []
---

# kinsta-logs performance merge — spec written, owner's final answers

Third phase. Follows `95e74940-5d43-4ee8-b91e-6b525d730071` (revised design),
`82f1989d-fb9f-422a-8e17-de36df00df68` (owner decisions) and
`baef813c-5d77-4242-8287-ad0d9fddc88e` (path rule, ticket placement). Those three still stand except
where noted below.
**Status: `specs/kinsta-performance-merge.md` written and presented; awaiting owner approval. No code
changed yet.** The "spec had not been written yet" status in the three predecessors is now obsolete.

## Owner's four final answers (they close the open questions)

1. **Merge** — confirmed. One engine inside `kinsta-logs`, two report types, performance section first
   in both.
2. **The full path table, owner-provided** (this is the only authority; nothing may be inferred from a
   path segment — see `baef813c`):
   - Services: `/services/`, `/ru/uslugi/`, `/ar/offers/`, `/zh/fuwu/`
   - About: `/about/`, `/ru/o-nas/`, `/ar/about-ar/`, `/zh/guanyu/`
   - Blog index: `/blog/`, `/ru/novosti/`, `/ar/news/`, `/zh/boke/`
   - Single post: `/blog/*`, `/ru/blog/*`, `/ar/blog/*`, `/zh/blog/*` (owner wrote `/zh/blog/,` — read
     as a glob, flagged for confirmation)
   - Homepage: `/`, `/ru/`, `/ar/`, `/zh/`
   `/about/`, `/ru/about/`, `/ar/about/`, `/zh/about/` are team-member profile pages, not about pages.
3. **Findings register — both stores, one owner per field.** JSON
   (`<site>/kinsta-logs/history/findings.json`) owns what a machine produces: ID, description, evidence,
   impact, priority, benefit, last checked, run that measured it. The owner's Google Sheet owns what a
   person decides: Status, ticket text inside Proposed solution, owner notes. A run reads both, matches
   by ID, writes JSON freely, and touches the Sheet only with `--update-sheet` plus in-the-moment
   approval (same consent gate as the SEO pipeline). A row present in one store and not the other is
   reported as an orphan, never silently recreated. Rationale: two copies drift; two stores owning
   different columns cannot.
4. **Fourth criterion accepted** — "no 5xx on a high-value path", alongside no page over 10 s,
   PHP p99 under 2 s, and no visitor-caused thread-limit event. All pass/fail with the number beside
   the verdict; "not verifiable — needs Kinsta APM" is the third state.

## What the spec contains

- 14 acceptance criteria, each naming the command that proves it. **A4** tests
  `/ar/about/lika-jaiani-ar/` and requires classification as `other` — a regression test for the exact
  path-inference mistake in `baef813c`. **A12** greps one distinctive string per historical item from
  the uploaded analyser skill, so nothing can be dropped silently in the merge.
- The owner path table as its own section and sole authority.
- Signal-pack format, graceful-degradation matrix, both report templates (performance report: every
  metric and full evidence; management report: 3–5 headline numbers plus any red finding), config shape,
  and a 6-row table mapping every section of the uploaded skill to where it lands.
- No new Ticket column: ticketed rows read "With Kinsta ticket #12345, opened 5 Nov: …" inside
  Proposed solution. Sheet gains three columns only: Evidence, ID, Last checked.

## Newly recorded environment facts

- **Staging has no Kinsta edge cache** — `id_edge_cache: null` and `cdn_cache_id: null` from the
  environments API (pbservices.ge staging env is non-premium, PHP 8.5, WordPress 7.1.4). Cache criteria
  cannot be tested there; staging reports should say so rather than call it a defect.
- **Log volume ceiling** — 3,000 access-log lines covered 6.7 h (07 Nov 17:08–23:50 UTC, ~450 lines/h).
  The Kinsta logs API caps a pull at 20,000 lines, so roughly two days at that rate. Stalls on 3 and
  5 Nov are already out of reach of a fresh pull; the only way to revisit them is evidence saved by a
  past run — the second argument for the register.

## Open items carried into the spec

- **Stall duration is unverified and contradictory**: 40–65 s in the uploaded skill, 40–180 s in the
  owner's Sheet. A fresh log cannot settle it; the spec marks both unverified until a run catches one
  (or Kinsta supplies recorded durations).
- Two confirmation requests to the owner: the `/zh/blog/*` glob reading, and whether staging's missing
  edge cache should be stated as a fact in reports (proposed: yes, stated, not treated as a defect).
- Implementation starts with the metric layer and its tests, after spec approval.

Work stays gated on repo rules: `bash seo/check.sh` must print ALL GREEN; all 31 parsing tests in
`.agents/skills/kinsta-logs/scripts/tests/test_parsing.py` were green at the time of this pass.
