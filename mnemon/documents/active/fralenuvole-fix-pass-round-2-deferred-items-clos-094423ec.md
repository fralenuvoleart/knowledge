---
id: "094423ec-7623-4e2b-890d-6a5c478bf3af"
title: "Fralenuvole fix pass, round 2 — deferred items closed after challenge: cached-miss helper, Polylang sibling meta, JSON-LD array guard (Nov 2026)"
description: "Follow-up to 7fd50f6d: the three items previously left on the \"deliberately not changed\" list that were fixed (shortcode cache-miss TTL, sibling meta clearing, tag-validator array @type/@context), the corrected Polylang stub signature, the two items still deliberately unchanged, and the exact green gate."
status: "active"
created_at: "2026-11-10T06:01:05.931Z"
updated_at: "2026-11-10T06:01:05.931Z"
content_hash: "3ca8ce18bc3d158e2914cf2885545094b982b95d198f96cea44fa75b0201b08e"
source_paths:
  - "public/shortcodes.php"
  - "core/cache/cache-cleanup.php"
  - "admin/components/class-tag-validator.php"
session_ids:
  - "db964eee-bac6-4b99-a4e4-39532f43b401"
memory_body_ids:
  []
---

# Fralenuvole fix pass, round 2 — the deferred list re-opened

Follow-up to `7fd50f6d-afe7-48e3-b02f-5e20600d1847` (52 review items closed, vacuous PHPStan gate),
which itself resolves the register in `8a691f07-7e6d-4f80-9649-8ede5f9f3711`. Paths are relative to
the fralenuvole plugin root.

**Trigger.** After the round-1 report, the user challenged the five items left deliberately unchanged
("And why did you not fix these?"). Re-examination found three of the five reasons to be judgement
calls rather than blockers; those three were fixed in this round. Net effect: of the five, three
closed, two still deliberate — so `7fd50f6d`'s "still not changed" list is stale for those three.

## What changed, and the reasoning that mattered

| Item | Round-1 reason to leave it | Why that was wrong | Fix |
|---|---|---|---|
| `[frl_permalink slug=…]`, `[frl_slug id=…]` translated branch, `[frl_category_link]` cached a *miss* for the group TTL (1 week) | "a missing target is a content mistake, so it is rare" | Same stale-after-content-change class fixed everywhere else; a slug pointing at a page published later is normal editorial flow. The cheap pattern (cache the miss for minutes) already existed in the codebase — it was used in the menu-sitemap fix in the same pass | new helper `frl_shortcode_cached_lookup()` in `public/shortcodes.php`: hit unchanged, miss cached **300 s** instead of the group TTL |
| Polylang sibling meta sync does not fire `save_post`, so synced meta on sibling posts was never cache-cleared | "costs languages² reads on every save" | Saves are admin events, not the hot path, and the code's own comment already claimed siblings were handled | loop over `pll_get_post_translations( $post_id )` calling `frl_clear_tracked_meta_cache( 'post', (int) $sibling_id )` in `core/cache/cache-cleanup.php` |
| Tag validator passed `@context`/`@type` straight to `str_contains()` / `switch` | "plugin only emits strings, so it cannot happen" | JSON-LD allows arrays there → latent `str_contains()`/`switch` TypeError; also printed "Array" for `@graph` type reporting | array guard in `admin/components/class-tag-validator.php`; `@graph` types reported per-item |

Side finding while fixing the sibling loop: the Polylang stub declared
`pll_get_post_translations()` as returning `array<string, WP_Post>`; the real function
(`polylang/src/api.php:508`) returns `array<string, int>` (language slug → term/post ID). Stub type
corrected — this is the kind of mistake that makes a PHPStan pass silently useless.

Verification of the cached-miss helper used the real helper against a stub cache:
`1st call returns ''`, `sets: [["k1",300]]`, `2nd call returns ''` with `lookup ran 1 time(s)`,
`3rd call (hit)` returns a seeded value from cache.

## Still deliberately unchanged

1. **`[frl_meta_rel]` related-post title staleness.** The cache key follows only the *source* post's
   version, so a retitled related post stays stale up to the group TTL. The fix requires the related
   post IDs before the key is built — an extra meta read on the hot render path. Saving the related
   post does refresh its own entry.
2. **Comment-feed redirect stays 302.** A 301 would be cached by browsers/CDNs and would persist if
   comments are turned back on; the user does enable comments sometimes.

## Gate (exact, proven)

| Command | Result |
|---|---|
| `php -l` over the plugin | 168 files clean, exit 0 |
| `phpcs --standard=phpcs.xml` | exit 0 |
| `phpstan analyse -c .dev/phpstan.neon --no-progress --memory-limit=2G` | `[OK] No errors`, exit 0 |
| same phpstan line **without** `--memory-limit` | fatal: crashed at the default 128 MB on a cold run (5 MB WordPress stub bootstrap) |

The `--memory-limit=2G` flag is required for a real check; the cached-result run hides the crash. The
gate was proved non-vacuous by adding a file with an undefined function and seeing exit 1.

## Still unverified (live site only)

Schema output on a real `/xx/` front page; a language add/edit/delete cycle; the Redis flush path; the
CodeMirror editors in a browser; whether content uses `core/page-list` or `[frl_repeater default=…]`;
the WS Form window against real rows. The Kinsta WP-CLI tool returned `NOT_FOUND` for every
environment, so verification went through the access/error logs: cron fires every minute, Redis object
cache active, nonce field format `frl_<action>_nonce` confirmed.
