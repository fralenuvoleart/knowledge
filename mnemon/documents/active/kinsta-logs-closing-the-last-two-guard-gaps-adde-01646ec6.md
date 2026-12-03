---
id: "01646ec6-0df1-4a9d-86c1-45c869260271"
title: "kinsta-logs — closing the last two guard gaps (addendum to bc1d2e68)"
description: "Follow-up to bc1d2e68 after the owner committed and asked for everything resolved: the source-page lookup now honours the evidence filter, the index guard proves every signal behind a finding (not just single-source mappings), with the two failing-on-previous-commit tests, final commit state, and the one item still unproven."
status: "active"
created_at: "2026-11-13T01:13:36.405Z"
updated_at: "2026-11-13T01:13:36.405Z"
content_hash: "c64d6181018432f4eb6d9e007b6af429761f9155b8a3692b28181aa1f62c46df"
source_paths:
  - ".agents/skills/kinsta-logs/scripts/signals.py"
  - ".agents/skills/kinsta-logs/scripts/perf_analyze.py"
  - ".agents/skills/kinsta-logs/scripts/tests/test_row_index.py"
  - ".agents/skills/kinsta-logs/scripts/orchestrator.py"
session_ids:
  - "e1e56959-44d1-4b4e-95ec-ffe9c44b4728"
memory_body_ids:
  []
---

# kinsta-logs — the two remaining guard gaps, closed

Status: **closed and committed** (2026-11-13). Repo `~/code/automations`, skill
`.agents/skills/kinsta-logs/`. This is the closing addendum to
`bc1d2e68-7eeb-48af-8891-2981ff9a81e6` (the four fixes, written while the tree was deliberately
uncommitted); the defect analysis behind them is `fe6affe4-d78b-4483-86e0-555e9e981f8d`. Where that
record says "not committed — two latent gaps open", this one supersedes it: the owner committed
(`6c437e6 Refactor`) and asked for everything to be resolved, which is `dfd0cb3 kinsta-logs: prove
every signal behind a finding, keep test clicks out of source pages`.

## Gap 1 — a row the evidence filter drops could be named as the cause

`signals.py` `access_detail()` builds a card's "source pages" by scanning the full `rows` list for the
last page the same IP loaded with a 200 inside `SOURCE_WINDOW_S`. It scanned **unfiltered** rows, while
the finding's own hits come from the admin/evidence-filtered set. So an admin hit, or a `gclid=test`
click, could be reported as the page that emitted a request.

The function now takes `ignore_ips` and the single call site passes it:
`access_detail(rows, idx, ignore_ips=ignore_ips)`.

```
before: source_pages = [['/landing/', 1]]     ← a gclid=test click
after:  source_pages = []
```

Reusable rule: any "what caused this hit" lookup must be scoped by the same evidence filter as the hit
it explains, or it will launder filtered traffic back into the narrative.

## Gap 2 — the index guard skipped findings mapped to more than one source

`perf_analyze.analyse_depth` proves a signal's `row_idx` are positions in the list actually being
ranked, by recomputing the matched set over that list. It previously resolved a finding id to a signal
only when `mapping[fid]` had exactly one source, so a finding mapped to
`["signal:X", "metric:Y"]` (or to two signals) passed unchecked — exactly the shape of finding that
overlaps another in the PHP-time table.

The guard now walks every mapping entry, checks each `signal:` prefix (deduplicating with a `checked`
set), and skips only signals that are not `source == "access"`. Fired on a deliberately shifted list:

```
fired: [('null-path-404', [0]), ('page-404-via-php', [0])]
RESULT: SystemExit -> load_ranking: the rows signal null-path-404 reported are not positions in the list being ranked
```

Reusable rule: a proof is only as strong as the cases it skips — when a validator's scope is "exactly
one X", widen it to "each X" before calling the bug class closed.

## Evidence

`.agents/skills/kinsta-logs/scripts/tests/test_row_index.py` → 12 passed, 0 failed, including the two
new tests that fail on the previous commit (`2 failed` on `6c437e6`):

- `test_a_test_click_row_is_not_a_source_page`
- `test_the_guard_covers_a_finding_mapped_to_two_sources`

`bash seo/check.sh` → `ALL GREEN`. The pre-commit hook in that repo runs the same gate whenever
`seo/` or `.agents/skills/` changes, and it blocked the commit until green.

The perf context for the live run (`/tmp/kinsta-verify/ctx3.json`) was byte-identical before and after
both changes, so `report_pbservices.ge_live_202611130014_performance.md` / `.pdf` needed no rebuild.

Final tree: `dfd0cb3` on top of `6c437e6`, 0 changes.

## Still unproven

The whole chain is verified on this run and on fixtures, not on a second live window; a fresh
`kinsta-logs` run on another window is the honest end-to-end test. One command, whenever wanted:
`kinsta-logs --site pbservices.ge --env live` (`--dry-run` prints the resolved paths without running).
