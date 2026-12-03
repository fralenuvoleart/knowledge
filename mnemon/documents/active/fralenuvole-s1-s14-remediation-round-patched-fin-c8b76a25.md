---
id: "c8b76a25-fcde-4451-858a-cc7aec93adec"
title: "Fralenuvole S1–S14 remediation round — patched findings, behaviour changes, deferred items and unverified list (Nov 2026)"
description: "Handoff for the round that patched the S1–S14 review findings of the large Fralenuvole commit: design decisions (layer precedence, deferred rewrite flush flag, safe-mode marker, feed rules vs disable_comments), gate and proof results, behaviour changes to expect on deploy, items deliberately not patched, and what was not verified live."
status: "active"
created_at: "2026-11-10T03:19:18.167Z"
updated_at: "2026-11-10T03:19:18.167Z"
content_hash: "1544e971a27d0cf11b818425f9bedc019abf106435f54fa8155f61767efdaf13"
source_paths:
  - "core/cache/cache-cleanup.php"
  - "core/environment/class-environment-config.php"
  - "core/rewriter/class-rewriter.php"
  - "includes/plugin-lifecycle.php"
  - "core/rewriter/features/class-cpt-single-base-translation-feature.php"
session_ids:
  - "4a7599f4-69b6-49ea-856f-fcfc347649ee"
memory_body_ids:
  []
---

# Fralenuvole S1–S14 remediation round (working tree, uncommitted)

Follows `8a691f07-7e6d-4f80-9649-8ede5f9f3711` (findings register S1–S14), `cf493f47-318c-4986-9d24-639ee04613ce` and `552d829a-22cc-432a-9fdc-7ab4e1798bb1`. Paths relative to the fralenuvole plugin root. Diff: 49 files, +761/−721. Nothing committed; nothing run on a live site. A second reviewer found no blockers.

## Gate
- `php -l` all files clean; phpstan exit 0; phpcs errors (`-n`) exit 0.
- 3 phpcs errors in untouched files fixed (incl. `public/schema/definitions/CollectionPage.php`, `modules/acf/acf-shortcodes.php`). 18 pre-existing warnings remain in untouched files.
- Proofs = PHP scripts loading real repo functions with WordPress stubbed (in /tmp/impl_B, disposable).

## Decisions now in code
- **Environment layers** (`core/environment/class-environment-config.php`): instance layer wins over lower layers; within one layer `active` wins. An instance `inactive_add` now disables a plugin a lower layer lists active. Proven over 8 environments: only fralenuvole.art and master.fralenuvole.art change (Query Monitor active, accepted).
- **Tracked meta clear** (`core/cache/cache-cleanup.php`): each language's own list is read; only languages with a non-empty list are cleared. Test: lists en+it, current ru → ru 0 deletes, unlisted ru entry stays.
- **Rewrite flush** (`includes/plugin-lifecycle.php`, `core/rewriter/class-rewriter.php`): a settings change only sets option `_frl_rewrite_flush_pending`; the next logged-in admin, cron or WP-CLI request flushes once and resets it. Cron `frl_flush_pending_rewrite_rules` is a fallback only. Guards: anonymous admin-ajax cannot consume the flag; a flag raised in the same request cannot be reset by an explicit flush. Proof sequence save/ajaxanon/front/admin/cron → 0,0,0,1,0 flushes.
- **Safe Mode**: hook registers only if a multilingual plugin was active once (marker `_frl_translator_seen`) and is gone now. Proven never/active/removed.
- **Feeds** (`core/rewriter/features/class-cpt-single-base-translation-feature.php`): the plugin disables feeds only via `disable_comments`, which redirects comment feeds home; a single post's `/foo/feed/` is a comment feed. With that option on, feed rules are not emitted (`/foo/feed/` falls back to plain 404); off → 4 feed rules before the generic rule. Redirect bug fixed: it copied the whole query string so `?feed=comments-rss2` looped; now carries only non-WordPress args. Embed rules left alone (`disable_oembed` does not stop `/embed/`).
- **N11**: existing exclusion version added to the two derived cache keys; no extra clear/flush.

## Behaviour changes on deploy
- Reading time counts Russian/Georgian properly (700 words: 1 → 3 min); bare numbers count as words.
- CodeMirror handle fixed so editors load on `header_html`/`footer_html`.
- `frl_get_current_user()`: WP-CLI and application-password users no longer guests.
- Saving the five bootstrap options (`disable_plugin`, `disable_cache`, `disable_environment`, `disable_rewriter`, `disable_translator`) now keeps autoload on.
- Missing rewriter CPT slug option rows are written once with `''`.
- WS Form stats window converted to UTC; cached stats keep old window up to 1 h.
- Cache keys changed (language switcher, permalink, meta, wp-config viewer) → refill once.
- After deploy, clear the options cache so the new defaults map is built.
- CSS minifier keeps spaces in `calc(1px + 2px)` and `.x :not(.y)`.

## Deliberately not patched
- Polylang sibling sync does not fire `save_post` → synced sibling meta gets no cache clear (fix costs languages² reads per save).
- Renaming a parent page/term does not refresh children's breadcrumbs until the week TTL (needs per-ancestor version lookup per render).
- `[frl_slug]` and slug branch of `[frl_permalink]` cache misses for a week.
- `[frl_meta_rel]` embeds related titles but is versioned only by the source post.
- Tag validator: array `@context` would throw; ~10 status rows get stray class `1`.
- Dead branch in `get_multi`: cached `false` returned wrapped in chunked-key loader.
- Reset Plugin deletes `_frl_translator_seen`; if Polylang is absent then, Safe Mode stays off until a plugin is active again.
- Comment-feed redirect still 302 (301 would be a visible change).

## Not verified
Real settings save (redirect page consuming flag, persisted rules); Polylang language add/update/delete firing deferred path; real permalink save (WP flushes itself, flag adds one more flush next admin request); Polylang `/en/` schema context and language-switcher output; Redis per-language clear (transient path only); CodeMirror in a browser; `/foo/feed/` live with `disable_comments` on.
