---
id: "b3a43225-dd31-4f86-ae84-09c39ebae6e8"
title: "Fralenuvole 5.8.8 → 5.8.9 regression review — open findings (per-registration rewriter writes, dead flush action, gate blind spot) (Nov 2026)"
description: "Read-only regression review of the fralenuvole plugin net diff 196b86b (5.8.8) → 9759a13 (5.8.9): two should-fix findings with evidence (per-registration slug-hash writes on a partial registry; Flush Rewrite Rules action that never runs), two nits, the PHPStan ignore that hides return-type faults, gate exit codes, live-site caveats and coverage gaps."
status: "active"
created_at: "2026-11-10T07:35:33.929Z"
updated_at: "2026-11-10T07:35:33.929Z"
content_hash: "7f0a93603616c70a05551b797fd7ebfeac70c30fea49bf324e8ac87e14d15e44"
source_paths:
  - "core/rewriter/class-rewriter.php"
  - "core/rewriter/class-rewriter-path-utils.php"
  - "core/rewriter/features/class-cpt-base-removal-feature.php"
  - "core/rewriter/features/class-taxonomy-base-removal-feature.php"
  - "includes/plugin-lifecycle.php"
  - "core/cache/cache-cleanup.php"
  - "core/cache/class-cache-manager.php"
  - "includes/main/website.php"
  - ".dev/phpstan.neon"
  - "public/schema/definitions/CollectionPage.php"
  - "modules/call_to_actions/webhooks-call_to_actions.php"
  - "public/shortcodes.php"
session_ids:
  - "6eb62662-4c89-4877-b305-4d3ee88bccbf"
memory_body_ids:
  []
---

# Fralenuvole 5.8.8 → 5.8.9 — regression review, open findings

Follow-up to `8a691f07-7e6d-4f80-9649-8ede5f9f3711` (S1–S14 register from the large commit review),
`c12545eb-3f64-4a9a-ab07-67096a0bbff9` (base-removal fixes) and
`cf493f47-318c-4986-9d24-639ee04613ce` (nonce/flush-listener round). Paths are relative to the
fralenuvole plugin root (`~/code/pbservices/wp-content/plugins/fralenuvole/`). Scope: net diff
**196b86b (5.8.8) → 9759a13 (5.8.9)**. Read-only review — no file in the repo was changed; scratch PHP
harnesses live in `/tmp/rv4/`, working tree clean afterwards.

Verdict: shippable after **one** fix (finding 1). 2 should-fix, 2 nits, 1 gate weakness; all three
gates pass.

## Method

Every changed file read (end to end or hunk-by-hunk with surrounding functions), then behavioural
claims tested by loading the real repo functions with WordPress stubbed and quoting the output:
taxonomy base transform against the live URL shape, single-CPT feed/embed/comment-page rules and the
`disable_comments` gate, flush accounting across admin/frontend/cron, the schema context matrix, the
Redis Lua pattern escaping, and per-language tracked-meta clearing. Live configuration was read
**read-only** through Kinsta (permalink structure, Polylang URL mode, rewriter options).

## Should-fix 1 — slug-hash comparison runs once per registration on a partial registry (new in this release)

`core/rewriter/class-rewriter.php:519` and `core/rewriter/class-rewriter-path-utils.php:287`.

The hash comparison runs inside the per-post-type / per-taxonomy registration hook, before the full
registry exists. Because WordPress fills `rewrite['slug']` from the post-type name when the rewrite
array omits it, the comparison sees a *different* partial registry on every call, concludes "changed",
writes the hash and bumps the exclusion version each time.

Measured on this site: **8 registrations per request** (4 plugin CPTs + 4 public taxonomies) → roughly
16 `UPDATE` + 8 `DELETE` queries per request, and the `exclusion_patterns_v{version}` cache key changes
on every request, so that cache never hits. Confirmed live that `frl_rewriter_remove_cpt_base` and
`frl_rewriter_remove_tax_base` are both set, i.e. the catch-all path is hot rather than cold.

Smallest fix: compute and compare the hash **once, after registrations finish** (single deferred
check), not inside each registration.

## Should-fix 2 — "Flush Rewrite Rules" action never flushes (pre-existing since 5.8.8)

`includes/plugin-lifecycle.php:385`. The handler defers the flush to `wp_loaded`, but the `?frl_action=`
dispatcher at `init`/priority 12 redirects and `exit`s first, so the deferred callback never runs and
no pending-flush flag is left behind. It is dead in 5.8.8 as well, not a regression. The deferred-flush
machinery added in 5.8.9 could be reused to close it (set a flag instead of relying on the deferred
callback surviving the redirect).

## Nits

| # | Where | Problem |
|---|---|---|
| N1 | `core/cache/cache-cleanup.php:411` | tracked-meta lists stored under a since-removed language are never cleared; the clear path only walks languages that still exist |
| N2 | `includes/plugin-lifecycle.php:47` | activation schedules two flush events, so the first cron request flushes twice |

## Gate evidence (re-run at the end)

| Check | Result |
|---|---|
| `php -l`, 168 files | exit 0 |
| PHPStan level 5 | exit 0, `[OK] No errors` |
| PHPCS, 157 files | exit 0 (120/157 → 157/157, 5.18 s) |

The gate is not vacuous: injecting a deliberately undefined class/function produced 3 errors and exit 1.

**Gate weakness (pre-existing).** `.dev/phpstan.neon` carries an ignore for
`#Function .* should return .* but returns .*#`, which silently swallows real return-type faults —
`public/schema/definitions/CollectionPage.php:18` and `modules/call_to_actions/webhooks-call_to_actions.php:131`
sat in that blind spot. Worth narrowing separately rather than widening in this release.

## Could not verify / coverage

- The live plugin is still **5.8.8**, so no 5.8.9 code path could be exercised in production; findings 1
  and 2 rest on code reading plus stubbed-function output, not on a live request trace.
- Read end to end: `core/cache/class-cache-manager.php`,
  `core/rewriter/features/class-taxonomy-base-removal-feature.php`,
  `core/rewriter/features/class-cpt-base-removal-feature.php`, `includes/main/website.php`.
- Reviewed hunk-by-hunk with surrounding functions only (mostly unchanged admin/translator code, docs,
  CSS): the remainder of the changed set.

## Deploy note

Finding 1 is the only item worth gating the deploy on; the finding-2 flush fix is safe to piggyback on
the same release.
