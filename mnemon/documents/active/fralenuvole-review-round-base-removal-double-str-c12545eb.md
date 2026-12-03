---
id: "c12545eb-3f64-4a9a-ab07-67096a0bbff9"
title: "Fralenuvole review round — base-removal double-strip, static-front anchoring, per-session nonce keys (Nov 2026)"
description: "Implementation handoff from the four-review fix round: regressions the reviews caught in the base-removal and schema changes, the per-session dashboard cache key, the dead Polylang curlang swap, and the two open decisions (Query Monitor on production, undefined FRL_MIGRATE_KEY)."
status: "active"
created_at: "2026-11-09T16:06:43.522Z"
updated_at: "2026-11-09T16:06:43.522Z"
content_hash: "e3217ea48f4b7600384255782807e0ca1b2e818fe31a499d8fcf6c06bcd6e29b"
source_paths:
  - "core/rewriter/features/class-taxonomy-base-removal-feature.php"
  - "core/rewriter/features/class-cpt-base-removal-feature.php"
  - "core/translator/class-translation-service.php"
  - "admin/components/class-dashboard.php"
  - "admin/components/class-tag-validator.php"
  - "includes/bootstrap.php"
  - "config/environment/config-environment.php"
session_ids:
  - "1e8789e9-f7d5-4819-a72f-e700f9fcad08"
memory_body_ids:
  []
---

# Fralenuvole — review round: base removal, static front, per-session nonces

Follow-up to `19ea6845-7c09-4509-84ce-558d25a2c85d` (CPT precedence, bounded negative index, open
rewriter items), `552d829a-22cc-432a-9fdc-7ab4e1798bb1` (hardening round) and
`97568b4e-ef2f-46cb-b998-b08dc873acb6` (migrate access, lazy widget cache). Paths are relative to the
fralenuvole plugin root. Diff: **51 files, +1107/−1016**, fully staged so index matches worktree.

## Gate evidence

| Check | Result |
|---|---|
| `php -l`, all touched files | clean |
| PHPStan level 5 | baseline 150 → **145**, no new findings |
| PHPCS | 0 errors, 2 pre-existing warnings (1 file) |
| Phone pattern-gate regression | 35/35 |
| Base-strip harness | all 10 cases correct, with and without a static front |
| Schema/pagination harnesses | page/N still excluded; 8 shards, max 39, 301 entries |

## 1. Double base-strip in the taxonomy transform (regression of mine)

`core/rewriter/features/class-taxonomy-base-removal-feature.php`: the rewrite left the old
replacement line in place next to the new one, so the transform ran twice with different
replacements. Symptom was severe: `/category/category/` → `/` (homepage) and `/it/category/category/`
→ `/`, i.e. a term link redirecting to home. Fixed by deleting the leftover line. Correct output now:
`/category/category/` → `/category/`, `/it/category/category/` → `/it/category/`,
`/category/my-category-news/` → `/my-category-news/`.

## 2. Anchored pattern broke on a static front

On a `/blog/%postname%/` site the term URL is `/blog/category/tech/`, which the anchored pattern
stopped matching — base removal silently stopped working site-wide, not just on that one URL. Fixed by
allowing the optional front as a fixed capture group (`$1/` replacement). Output verified:
`/blog/category/tech/` → `/blog/tech/`, `/it/blog/category/tech/` → `/it/blog/tech/`,
`/blog/category/category/` → `/blog/category/`, `/blog/category/my-category-news/` →
`/blog/my-category-news/`.

## 3. A schema "fix" that was wrong, reverted

Testing `is_front_page()` before `is_singular()` routed a static front page to the `home` context,
which builds *archive* schema — the front page lost WebPage + BreadcrumbList. Reverted to `is_home()`
only; a static front page stays `singular`, as before. Lesson: context selection must follow the
schema contract, not the visual page type.

## 4. Nonces are per session, not per user

The per-user dashboard cache key still served a stale nonce to the same admin in another browser or
after re-login. `admin/components/class-dashboard.php:39` now derives the suffix from user id **plus**
the session token (`u<id>_<md5(session)[0:10]>`), used in both cache-key sites (~51, ~89). Dashboard
TTL is 10 minutes so the `adminui` preload stays bounded.

## 5. `late_rescue()` page-wins on both paths

`core/rewriter/features/class-cpt-base-removal-feature.php`: `late_rescue()` was re-applying the CPT
override after `filter_request()` deferred to a real page. It now calls
`query_vars_already_resolve()` after the resolution check (~line 87) — placed there on purpose so the
check only runs when the feature would actually inject; moving it earlier caused a query on every page
load. The old first-segment guard against `$this->cpt_slugs` was already dead for base-removed URLs
(first segment is a post slug, never the CPT type name) and stays removed.

## 6. Polylang `register_string()` never reads `curlang` — swap deleted

Verified against Polylang's own `register_string()` source (it normalises context/name and writes the
`polylang_wpml_strings` option; no `curlang` read). The defensive `PLL()->curlang` save/swap/restore in
`core/translator/class-translation-service.php::process_string_registration_queue()` was dead weight and
is removed. This refines the rationale in `552d829a`, where the swap was described as the supported
route.

## 7. Smaller corrections from the reviews

- Tag validator (`admin/components/class-tag-validator.php`): `is_string()` guard on the URL; separate
  messages for nonce failure vs foreign host (`reject_reason`); `1000` fallback instead of the string
  `'form'`; `@param array $options`.
- Post-slug cache key uses `md5` (so `a/b` ≠ `ab`) and `abs(crc32())` for shard selection.
- `multi_index` overflow reset no longer drops the current entry (would return null → TypeError).
- CLI loader (`includes/bootstrap.php:50`) reads the raw option instead of triggering a full options
  load at bootstrap.
- Migrate-mode admin grant limited to the plugin capability, not `superadmin`.

## Verification done by the reviewers, not just by me

Deleted functions have zero references plugin-wide including themes and mu-plugins; no duplicate
definitions; load order safe. Purge guard releases on exceptions. Lua escaping validated against a real
Lua interpreter. Reset step 6 clears exactly the key that is written. No `frl_cache_get()` call passes a
non-callable third argument. Eviction keeps the newest 128. Dashboard markup identical between bypass
and cached paths. Tag-validator JS/server contract intact.

## Process lesson

The double-strip bug passed my own check because the harness tested a **copy of the pattern**, not the
function that actually runs. It is the second time this session that testing a replica instead of the
real path hid a defect. Test the shipped function.

## Open decisions for the user

1. **Query Monitor on production.** With active-wins, the environment config now *activates*
   `query-monitor` on production and master (both environment templates list it active; the base default
   lists it inactive). Old behaviour left it unmanaged. To keep it off production, remove it from the
   active arrays in `config/environment/config-environment.php` — not touched in this round.
2. **`FRL_MIGRATE_KEY` is defined nowhere in the repo.** Migrate mode now needs it or a logged-in
   administrator; the constant must be added on the server before relying on `?frlmode=migrate`.
