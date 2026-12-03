---
id: "7fd50f6d-afe7-48e3-b02f-5e20600d1847"
title: "Fralenuvole fix pass — 52 review items closed, the vacuous PHPStan gate, and the front-page schema verdict (Nov 2026)"
description: "Resolution handoff for the Fralenuvole commit review (follow-up to 8a691f07): what was fixed and why, the discovery that the PHPStan gate had been doing nothing, the Polylang source evidence that the language-root schema context must be `singular`, the rewrite-flush design, the five items deliberately left, and what still needs a live site."
status: "active"
created_at: "2026-11-10T05:39:29.782Z"
updated_at: "2026-11-10T05:39:29.782Z"
content_hash: "55b330280fd846c3f7f38a27cf6eb08f6bfe2807d938ceb9b681cb1815974b3f"
source_paths:
  []
session_ids:
  - "8b986485-2b13-4b46-80c2-6ee1cf412df3"
memory_body_ids:
  []
---

# Fralenuvole fix pass — review items closed, gate repaired

Resolution round for the open findings register in `8a691f07-7e6d-4f80-9649-8ede5f9f3711` (commit
review), after the hardening round `552d829a-22cc-432a-9fdc-7ab4e1798bb1` and the review round
`cf493f47-318c-4986-9d24-639ee04613ce`. Paths are relative to the fralenuvole plugin root unless
absolute. Polylang source was read in the pbservices tree at
`/home/francesco/code/pbservices/wp-content/plugins/polylang`; WP core line refs are from
`wp-includes/class-wp-query.php`.

**Result: 52 items fixed** (the 22 should-fix, 28 nits, plus two found during the pass). Gate green,
with one caveat about *how* PHPStan must be run.

## Gate

| Command | Result |
|---|---|
| `php -l` on all files | exit 0, 0 bad |
| `phpcs --standard=phpcs.xml` | exit 0 |
| `phpstan analyse -c .dev/phpstan.neon --no-progress --memory-limit=2G` | `[OK] No errors`, exit 0 |
| same line **without** `--memory-limit` | **crashes** at the default 128 MB on a cold result cache |

So the gate line as handed over only passed because PHPStan was reusing its cache. Clear the cache and
it dies at 128 MB, because the WordPress stub is a ~5 MB bootstrap file. Keep `--memory-limit=2G` in
the gate; it was verified to really check by adding a file with an undefined function (exit 1).

### The gate had been vacuous

`.dev/phpstan.neon` loaded `config/config.php`, which `exit`s when `ABSPATH` is undefined. Every
"phpstan green" in the preceding rounds — including the subagents' — was therefore meaningless. Once
fixed, it surfaced **40 real errors**, all now fixed. Treat any older "PHPStan 150 → 146" style claim
in earlier handoffs as unproven.

## Front-page schema context: `singular` (confirmed in Polylang source)

The commit's home-first ordering was the regression; singular-first is correct. Chain for `/ru/` with
`show_on_front = page` and a translated front page:

1. Rewrite rule yields `['lang' => 'ru']`; WP sets `is_home = true` because nothing else is set
   (`wp-includes/class-wp-query.php:1041-1045`).
2. WP's own static-front-page correction does **not** run: it requires the query to hold nothing but
   `preview/page/paged/cpage`, and `lang` is not in that list (`:1047-1069`).
3. `parse_query` fires after those flags are set (`:1154`); Polylang hooks it at priority 2
   (`frontend/choose-lang.php:66`).
4. `page_on_front_query()` sets `page_id`, `is_singular = true`, `is_page = true` and **never clears
   `is_home`** (`frontend/frontend-static-pages.php:176-180`).

Result: on a translated language root, `is_home()` and `is_singular()` are both true.
`is_front_page()` is also true (`class-wp-query.php:4472-4482`). Home-first therefore emitted a
CollectionPage for a URL that renders a page. Singular-first returns `'singular'` and matches pre-commit
behaviour.

| Request | Flags after Polylang | Context |
|---|---|---|
| `/ru/`, translated static front page | `is_home` **and** `is_page`/`is_singular` | `singular` |
| `/ru/`, front page not translated | `is_home = true`, `is_page` false (`frontend-static-pages.php:182-184`) | `home` |
| `/ru/` Posts page | `is_singular=false; is_page=false; is_home=true; is_posts_page=true` (`:250-253`) | `home` |
| `/ru/`, `show_on_front = posts` | `is_home` only | `home` |
| `/`, default language with `hide_default` | `home_requested` sets `page_id` (`:67-69`) → `is_page` | `singular` |

## Language deletion and rewrite flushing

`Languages::delete()` calls `wp_delete_term()` per taxonomy (`Model/Languages.php:540`) then
`flush_rewrite_rules()` (`:546`), so **`delete_term` is the correct hook** (see also the dead-hook fixes
below). Because Polylang flushes immediately after deletion, our own flush must be deferred — otherwise
the deleted language's rules are written straight back.

`frl_flush_rewrite_rules()` now regenerates the rules itself, so it works with the rewriter disabled, and
deactivation deletes the `rewrite_rules` option so a catch-all cannot hijack URLs once the plugin is off.
`model.php:119` hooks `update_option_permalink_structure` to `clean_languages_cache()`, and the rewritten
flush still fires that action before regenerating, so Polylang's language cache is refreshed first.

## Other fixes worth remembering

- **Dead hooks:** `flush_rewrite_rules`, `delete_nav_menu`, `deleted_term` do not exist in WordPress →
  now `generate_rewrite_rules`, `wp_delete_nav_menu`, `delete_term`.
- **wsform bootstrap:** every page load logged `Option 'wsform_external_footer' not registered … cache
  bypass` because two module options were read at include time; now read cheaply after definitions exist.
- **Menu tree:** an int/string ID comparison meant nested items never rendered (`children: 0` → rendered).
- **Caches:** `purge_light()` reports real counts; expired transients skipped on preload; per-language
  meta clearing cannot orphan entries; `false` is cached and returned on both backends; post versions
  monotonic within a second.
- **Shortcodes/schema:** shortcodes inside HTML attributes expand again; repeater keys include
  `default`; archive ItemList no longer consumes the main loop; four more keys honour
  `translation_version`; term paths with duplicate leaf slugs resolve.
- **Docs:** every contradiction from the review corrected, including a phantom `init/200` flush.

## Deliberately not changed

1. Polylang sibling meta sync does not fire `save_post`, so synced meta on siblings is not cache-cleared
   — fixing costs languages² reads per save.
2. `[frl_slug]` and the slug branch of `[frl_permalink]` still cache a miss for the full group TTL.
3. `[frl_meta_rel]` embeds related titles but follows only the source post's version.
4. The tag validator would mishandle an array `@context`/`@type`; the plugin only emits strings.
5. Comment-feed redirect stays 302 because comments are re-enabled occasionally and a 301 sticks in caches.

## Still needs a live site

Schema output on a real `/xx/` front page, a real language add/edit/delete cycle, the Redis flush path,
the CodeMirror editors in a browser, whether content uses `core/page-list` or `[frl_repeater default=…]`,
and the WS Form window against real rows. The Kinsta WP-CLI tool returned `NOT_FOUND` for every
environment, so live facts came from the access/error logs instead: server cron fires every minute, Redis
object cache is active, and the action nonce field is `frl_<action>_nonce`.
