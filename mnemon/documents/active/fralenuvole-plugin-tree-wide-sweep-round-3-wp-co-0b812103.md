---
id: "0b812103-73ae-4daa-adf5-9b4af9646dd1"
title: "Fralenuvole plugin — tree-wide sweep round 3: wp-config backup exposure, four verified defects, batch plan (Nov 2026)"
description: "Post-fix tree-wide audit of the Fralenuvole plugin: wp-config.php.frl backup committed to the pbservices repo (403 on Kinsta, repo visibility unverified), four verified bugs (purge guard __METHOD__ in closure, unescaped Lua pattern, plugin-list precedence, array action 500), unverified high findings, stale-code inventory, green gate, and a three-batch remediation decision left open."
status: "active"
created_at: "2026-11-09T14:28:17.398Z"
updated_at: "2026-11-09T14:28:17.398Z"
content_hash: "f56e9995e7ead81dc61419de879ee774c23856d34a737b9da429e06faec9725f"
source_paths:
  - "admin/helpers/functions-admin-ui.php"
  - "core/cache/class-cache-manager.php"
  - "core/environment/class-environment-config.php"
  - "includes/helpers/functions-access-control.php"
  - "core/environment/class-environment-monitor.php"
  - "admin/components/class-display-environment.php"
  - "admin/components/class-tag-validator.php"
session_ids:
  - "e7f47c93-e0db-4e7b-9612-ff504bcd1155"
memory_body_ids:
  []
---

# Fralenuvole plugin — tree-wide sweep, round 3

Follow-up to `6952cc8c-aa5b-4906-a08a-6ec5939e04d5` (defect register + P0–P12 plan),
`c27e1a00-f9a3-4830-b4cb-b0b028a780c5` (round 1) and `3afc5c0c-9502-4289-bda6-53f12f1b82e3` (round 2).
Those three describe the pre-sweep state; this round adds a tree-wide pass **outside** the 31-file
change set, plus the regression verdict on that change set. Paths are relative to the plugin root
(`~/code/pbservices/wp-content/plugins/fralenuvole/`).

## Change-set verdict

Regression review of the 31-file diff found **one regression, self-inflicted, already fixed**:
`reset_plugin` STEP 6 had become a no-op because the group-dedup latch already held `options`; it was
restored to `frl_cache_clear( 'all' )` with a comment explaining why a narrower call cannot work.
Everything else in the diff cleared — load order, call sites, hook args and the moved nonce helpers
were traced. Caveat: with V1 below unfixed, that restored line still cannot actually purge.

## Act today — outside the change set

**A copy of `wp-config.php` sits in the web root and is committed to git.**

| Evidence | Detail |
|---|---|
| Code | `admin/helpers/functions-admin-ui.php:609` sets `$backup_path = ABSPATH . 'wp-config.php.' . FRL_PREFIX`; line 623 copies the live config there on every Debug-tab save. Overwritten, never deleted. |
| File | `~/code/pbservices/wp-config.php.frl`, 3,446 bytes, mode 644, real `DB_PASSWORD` and `AUTH_KEY` defined (no `password_here` placeholder) |
| HTTP | Not exposed on Kinsta: `https://pbservices.ge/wp-config.php.frl` → **403**, same as `wp-config.php`, so host-level protection holds |
| Git | Tracked since the initial commit `0aea1d4` in the `fralenuvoleart/pbservices` repo; no `.gitignore` match. Repo visibility **not verified** — `gh` returned `HTTP 401: Bad credentials` |

Consequence depends only on repo visibility: if the repo is public, treat the DB password and salts as
leaked and rotate both. Remediation: `git rm --cached wp-config.php.frl`, add to `.gitignore`, delete
the file on the server, and point the backup at `FRL_DIR_PATH . 'backups/'` (already `.htaccess`-denied).

## Verified bugs — code was executed, not just read

| # | Bug | Evidence | Impact |
|---|---|---|---|
| V1 | Second `purge_all()` in one request does nothing. Guard key set with `__METHOD__` at `core/cache/class-cache-manager.php:841`, cleared **inside a closure** at `:924` where `__METHOD__` becomes `{closure:T::f():4}` | Ran PHP to confirm the closure value | Every second purge in a request is silently skipped (plugin reset, `env_enforce_full` after another purge). `purge_light` unaffected — no closure |
| V2 | Redis group-flush key pattern never escaped: `preg_replace('/([%(%)%.%%%+%-%?%[%]%^%$])/', …)` closes the class early at `%[%]` | Ran it: `wpdb:frl_cache_options:` unchanged, matches nothing | If the Redis key prefix contains a Lua magic char (`-`, `(`, `%`…) the flush deletes zero keys but still marks groups flushed and skips the per-group fallback. Dormant for `[a-z0-9_:]` prefixes |
| V3 | A plugin listed active and inactive ends up in **neither** list — `core/environment/class-environment-config.php:222-225` diffs against the pre-diff temps | Read code plus the real configs | `fralenuvole.art` and `master.fralenuvole.art` set `query-monitor` active while the base default lists it inactive. Likely the real cause of the reported "plugins not honoured". `pbservices.ge` unaffected |
| V4 | Unauthenticated 500: `$_REQUEST['action']` passed to `str_starts_with()` at `includes/helpers/functions-access-control.php:116-117` and `:286-287` | Read code | `admin-ajax.php?action[]=x` → `TypeError` → 500 with no auth. `frl_is_admin()` runs on every request |

## Reported by reviewers — not independently confirmed

| Sev | Finding |
|---|---|
| high | ACF shortcode file loaded before the `get_field()` bail-out → `[frl_acf_calculated]` fatals with ACF inactive (`modules/acf/acf.php:18`) |
| high | `frl_is_valid_page_request()` memoises before `$wp_query` exists, so 404/attachment guards never run (`functions-access-control.php:331-377`) |
| high | Log-Manager AJAX handlers registered only in plugin context; a stripped Referer makes Refresh/Clear/Download vanish silently |
| medium | Schema `home` context unreachable — `is_singular()` tested before `is_front_page()` (`public/schema/class-context.php:42`); breadcrumb cache key ignores post-vs-term (post N collides with term N); transient preload ignores expiry and the keyed read skips the falsey unwrap (dormant on Redis); manual-edit tracking inert because `frl_get_option(IGNORE_*)` returns `''`, so `?? array()` never yields an array (`core/environment/class-environment-monitor.php:90`); autoload flag lost on seeded options (bool normalised twice); possible recursion on DB error — `frl_log()` with email reloads options (`includes/helpers/functions-options.php:322`); GeoDirectory empty property list means "no restriction" so every language is listed; `_frl_ui_dispatch()` evaluates `Frl_Tab_Manager::POSITION_FORM` before its class guard; `render_table_row()` does not escape and `admin/components/class-display-environment.php:104` passes raw `get_option()` → stored HTML runs in wp-admin |
| low | `pbs.php:40` language map keyed `en/ru/ar/zh` → warnings on other languages; `pbs.php:58` missing null guard; `wsform.php:145` unguarded object chain; `menu-sitemap.php:57` key omits `class`; `webhooks-wsform.php:213` dead `??` fallback; double-escaped titles in the visits widget |

## Stale code inventory

- Files never loaded: `modules/pbnova/code-snippets.php`, `admin/widgets/widget-stats.php` (raw Looker iframe with no `<?php`), `assets/js/admin.js` (0 bytes, never enqueued).
- Empty but enqueued: `modules/pbnova/assets/js/public.js` — one wasted request per page on pbnova sites.
- Dead subsystem: deferred cache writes — nothing queues a write, and failed writes are re-queued then wiped two lines later.
- 17 functions with no in-tree reference (e.g. `frl_wsf_get_submission_data`, `frl_wsf_get_form_name`, `frl_cache_display_get_dashboard_labels`, `frl_ui_render_section_header`, `frl_tab_get_registered_tabs`). Three more (`frl_cache_get_multi`, `frl_cache_is_bypassed`, `frl_delete_option`) are documented public helpers — leave them.
- Dead constant `FRL_ENV_PREFIX`; hooks `frl_environment_before_wp_options` and `frl_environment_state_changed` with no listeners; `flush_rewrite_rules` no longer fired by core (redundant, not harmful).
- Stale docs: `docs/ARCHITECTURE.md:156` describes the old hard-reset composition; `config/config-cache-operations.php:240` claims options cascades to rewriter (it does not); `functions-modules.php` types autoload as string (it is bool).
- Clean: no TODO/FIXME markers; every string/array hook callback resolves to a definition.

## Gate

`php -l` clean on all changed files · PHPStan 150 → 150, no new findings · phone regression test 35/35 ·
`✅ PATTERN-GATE TEST PASSED` · no stray files in the tree. Working tree changes this round: the STEP 6
restore and the tag-validator rejection message only.

## Open decision — three batches proposed, none applied

1. **Batch 1 (safe, high value):** V1 purge guard key, V2 Lua escape, V3 plugin-list precedence, V4 string guard on `$_REQUEST['action']`, plus the `wp-config.php.frl` cleanup.
2. **Batch 2:** the three high reported items (ACF load order, `frl_is_valid_page_request` memoisation, Log-Manager AJAX registration).
3. **Batch 3:** stale-code deletions — only after confirming no child theme or other site uses those functions.

## Process note

Audit fan-out ran ~10 parallel reviewers. Two failed under parallel load and were relaunched serially;
the cross-model route was unstable for the large scopes and both were re-run on the default route and
labelled as such. Scope the reviewer prompts smaller, or keep the cross-model route for narrow scopes
only.
