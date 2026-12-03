---
id: "6952cc8c-aa5b-4906-a08a-6ec5939e04d5"
title: "Fralenuvole plugin audit — verified defect register and P0–P12 remediation plan (Nov 2026)"
description: "Verified critical/high defect register for the Fralenuvole (FRL) WordPress plugin — environment manager, translator and rewriter subsystems — with the anonymous ?frlmode=migrate break-glass, feed 301 issue, ignore-list self-poisoning, and an ordered P0–P12 fix plan with acceptance gates. Nothing implemented yet."
status: "active"
created_at: "2026-11-09T10:53:43.730Z"
updated_at: "2026-11-09T10:53:43.730Z"
content_hash: "67ce9f7258087f8b4f2d90c08f2c773739ee9b484c55fbd4197cba19c5d55932"
source_paths:
  - "core/rewriter/features/class-taxonomy-base-removal-feature.php"
  - "core/rewriter/features/class-cpt-base-removal-feature.php"
  - "core/rewriter/features/abstract-base-feature.php"
  - "config/config-options.php"
  - "bootstrap.php"
  - "functions-access-control.php"
  - "functions-class-helpers.php"
  - "functions-admin.php"
session_ids:
  - "c2361398-ccfa-4347-a7e7-21bac8e8bb6f"
memory_body_ids:
  []
---

# Fralenuvole plugin audit — defect register and remediation plan

Three parallel audit passes over the Fralenuvole (FRL) WordPress plugin: **Environment Manager**,
**Translator**, **Rewriter**. Findings marked *verified* were traced end-to-end in code during the
audit; *reported* means the code shape was read but the runtime consequence was not confirmed.
Nothing has been implemented — the only changes made were three comments (php -l clean).
Paths below are relative to the fralenuvole plugin root.

## Headline

- **P0, new and critical:** `?frlmode=migrate` is an unauthenticated break-glass that reaches full
  environment enforcement. Chain: `bootstrap.php:23-25` sets `FRL_MODE` from `$_GET` →
  `frl_has_access()` returns true at its first statement when it equals `migrate`
  (`functions-access-control.php:24-28`) → `frl_environment_is_loaded()` passes (host mapped) →
  `enforce_environment_settings()` clears its `if ( ! frl_has_access() )` gate, skips the throttle
  because `$is_migrate`, **applies the config**, deletes all website transients, redirects to wp-admin.
  Anonymous and repeatable on any mapped host: a cache/transient wipe per hit on a healthy site; on a
  half-migrated site it also rewrites `siteurl`/`home` and toggles plugins. A break-glass belongs in
  `wp-config.php`, not in a GET parameter.
- **P1, critical:** every category/tag feed 301s to the HTML archive — see RW-1.
- Two earlier findings were independently confirmed: dead translator meta layer (TR-1) and
  state-committed-before-apply (EM-3).

## Environment Manager

| ID | Sev | Finding | Status |
|---|---|---|---|
| EM-1 | critical | `?frlmode=migrate` → anonymous full enforcement (chain above) | verified |
| EM-2 | high | **Enforcement poisons its own ignore list.** `monitor:33-43` hooks `updated_option` for every managed key; the applier writes those same keys at `applier:147/181`; the tracker appends each changed key to `IGNORE_OPTIONS_KEY`; `applier:129` then skips ignored keys forever. The plugin-manager unhooks its tracker during activation (`plugin-manager:57-58`) — the options tracker has no equivalent. First successful enforcement of a key disables all future enforcement of that key. | verified |
| EM-3 | high | State committed before the work (`state:95-99`) **and** the throttle refreshed before the work (`manager:232`): a failed apply is never retried, and there is no rollback. | verified |
| EM-4 | high | `check_urls()` uses `current_host` (always set), so `env_host` is never used (`monitor:161`); on mismatch it rewrites siteurl/home and calls `reset_customizations()` (`:180`) — **wiping both ignore lists**. | verified |
| EM-5 | med-high | Subdirectory/multisite collapse: `'https://' . $target_host` discards path and hard-codes https (`applier:69-70`); config cache keyed on host only. | verified |
| EM-6 | medium | Snippet `php -l` failure is logged and the content is **still stored** (`files:104-127`) — a broken snippet reaches the option. | verified |
| EM-7 | medium | `ENVIRONMENT_STATE` / `IGNORE_*` are not registered options, so `frl_set_missing_option_default` logs "not registered" on read; `frl_log` defaults to email. | reported |
| EM-8 | medium | "Reset Environment" reports "Light Caches Cleared" but `force` selects `env_enforce_full` (full purge + flush) and skips the transient purge and change log. | verified |

## Translator

| ID | Sev | Finding | Status |
|---|---|---|---|
| TR-1 | high | Post/term/user meta translation **never runs**: WP always passes `null` as the first arg (`meta.php:664`) and the guard returns on `null === $value` (`field-translator.php:657`). The `metafields` group, `track_cached_meta`, `process_tracking_queue`, `frl_clear_tracked_meta_cache` are all dead. | verified ×2 |
| TR-2 | high | Safe Mode is unreachable: the only caller of `frl_get_translation_block()` is registered by `frl_translator_init()`, which returns on the exact condition Safe Mode exists for. Deactivate Polylang → raw `{{TOKEN}}` prints. | verified |
| TR-3 | high | Key-level clears are language-prefixed: `frl_cache_clear('metafields', $key)` clears only the admin's current language copy; ru/ar/zh survive to TTL (1 week / 1 day). | verified |
| TR-4 | med-high | `pll_set_current_language()` does not exist in Polylang 3.8.5 → the force-source-language block and its restore are dead. | reported |
| TR-5 | med-high | When a block has no real translations, nothing is cached — every view re-extracts and re-looks-up. | verified |
| TR-6 | medium | `polylang-admin-access` adds a duplicate `mlang_strings` menu (blank for admins, 403 for editors). | reported |

## Rewriter

| ID | Sev | Finding | Status |
|---|---|---|---|
| RW-1 | critical | **Every category/tag feed 301s to HTML.** `maybe_redirect_canonical()` (`taxonomy-base-removal:688-738`) has no `is_feed()`/`is_embed()` guard — grep finds zero `is_feed` in the whole subsystem — and `rewriter_remove_tax_base` **defaults to `category`** (`config-options.php:691`), so it is on out of the box. | verified |
| RW-2 | critical | Archive canonical hard-codes `/{lang}/{base}/` while the rules accept the unprefixed form → loop under Polylang `hide_default`, or every non-default archive 301'd to the default language when `get_query_var('lang')` is empty. | code verified, HTTP outcome suspected |
| RW-3 | high | The catch-all swallows every URL not in its exclusion list and sets **only `pagename`** (pages only). Standard posts survive only via the taxonomy resolver's last-segment fallback — also why arbitrary deep URLs return 200. | structure verified, runtime unconfirmed |
| RW-4 | high | `late_rescue()` clears `tax_query` (Polylang's language filter), clears `error`, and sets `is_404 = false` (`:113`) → wrong-language content under a valid URL, real 404s converted to 200s. | verified |
| RW-5 | high | `rebuild_url()` discards the input host and query string → cross-domain (Polylang subdomain) links rewritten to the current domain; query args dropped. | reported |
| RW-6 | medium | `json_encode(..., JSON_THROW_ON_ERROR)` in `get_config_hash()` throws uncaught on any non-UTF-8 option → white screen on save. | reported |

## Plan (ordered)

| ID | Item | Caller chain / isolation | Acceptance |
|---|---|---|---|
| **P0** | Close the migrate break-glass: require either `wp-config.php` (`define('FRL_MIGRATE', true)`) or a logged-in user with `delete_plugins`; ignore the GET parameter when unauthenticated. | One function (`frl_has_access`) + bootstrap. Audit every `FRL_MODE === 'migrate'` site: `has_access`, `environment-is-loaded`, `enforce`, `is_administrator_action`, `apply_plugin_options` — all must keep working for a configured constant. | Anonymous `curl -s -o /dev/null -w '%{http_code}' https://staging/?frlmode=migrate` → no redirect, no purge (compare `wp option get frl_environment_state` before/after). With the constant set, enforcement still runs. |
| **P1** | Stop non-HTML requests being canonicalised (RW-1): add `is_feed() \|\| is_embed() \|\| is_robots() \|\| is_404()` to the early bail in all three `maybe_redirect_canonical()` implementations. | Three methods, each already has an early-bail block. No rule changes, no cache keys touched. | `curl -I /category/<slug>/feed/` → 200, not 301; `curl -I /<base>/<slug>/feed/` → 200; the HTML archive still 301s from the legacy URL. |
| **P2** | Stop the ignore-list self-poisoning (EM-2): remove the `updated_option` tracker around applier writes (same pattern as `plugin-manager:57-58`), or make the tracker skip while enforcement runs. | Tracker registration + applier loop. `reset_customizations()` and manual-edit detection must keep working. | Reset the ignore list, change a managed option, run Reset → value applies **and** is not added to `frl_environment_ignore_options`; then edit the option by hand → it **is** added. |
| P3 | Facade argument forwarding — pairs with P4. | `functions-class-helpers.php:157-172`; no operation-hook listeners exist (grepped). Keep the settings-save cascade (`functions-admin.php:238`). | `frl_cache_clear("options","all_options",false)` clears exactly `["options"]`. |
| P4 | Nonce enforcement, tiered + per-user cache key. The adminbar builds four nonce-less action URLs (`logged-user.php:243`) — they must stay Tier 2 or the links break. | Dispatcher + the two nonce-bearing widgets. P3 exposes P4: today the incidental `adminui` purge hides the shared-nonce bug. | Strip a Tier-1 nonce → rejected. All four adminbar links still work. Admin B's click on Reset works while A's page is cached. |
| P5 | Rewrite rule ordering: the generic single rule must be registered last; drop `prioritize_translated_cpt_rules()` in the same commit. | One method, ~8 lines reordered. | `wp eval` rule dump shows the generic rule after the specific ones; `/…/feed/` returns 200. |
| P6 | Archive canonical from the request, not `/{lang}/` (RW-2). | One method; must honour `hide_default` and fall back to the resolved `lang` query var. | Default-language archive 301s to the unprefixed URL; no loop (`curl -IL`, max 1 hop). |
| P7 | ACF handler typing — `string\|int $post_id`. | Only `config-translator.php` references them. | Options-page/term ACF field renders without fatal. |
| P8 | Translator dead layer (TR-1/2/3) — **decide first**: remove the dead meta layer and Safe Mode, or fix them. Fixing TR-1 needs its own DB read (the filter must fetch the raw meta): a design change, not a patch. | — | — |
| P9–P12 | Language-scoped keys, tag validator, reset purge count, main-query guard + pbnova args + flush deferral. | unchanged | unchanged |

**RW-3 needs one runtime probe before any code change:** request a standard post permalink and a deep
junk URL on staging and confirm what actually happens. Do not guess at a catch-all rewrite.

## Sequence rationale

P0 and P1 first: both small, isolated and live-facing (an unauthenticated cache-wipe endpoint, and
every category feed 301'ing to HTML — a felt SEO problem). Then P2, because a broken ignore list makes
the whole Environment Manager unreliable in a way that is hard to notice.

## Watch items

- `compute_exclusion_patterns()` already merges post-base mappings, CPT base slugs (plus lang-prefixed
  variants), public taxonomy rewrite bases, and top-level page slugs (capped at
  `FRL_REWRITER_PAGE_TOPLEVEL_CAP`, default 500 × languages, hard ceiling 1000, `'lang' => ''` to
  bypass Polylang's per-language `get_pages` filter). The cached alternation is keyed by md5 of the
  input set. Pagination rules must stay registered **before** the single-slug rule (both `top`).
- `rewriter_remove_cpt_base` defaults to `flag\njurisdiction`; `rewriter_remove_tax_base` defaults to
  `category` — i.e. the feed 301 is default-on for a fresh install.
