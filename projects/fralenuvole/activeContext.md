# Active Context — fralenuvole

**2026-12-22**

## Where it stands

- **Uncommitted local `W2-43` CTA cluster (`2026-12-22`, `./check.sh` & `phpcs` green):**
  - Added `close-business` cluster in `config/environment/post-cta/pbs.php` routing to `close-business-georgia` (with Accounting Recovery and Legal Services secondary links) and invariant assertions in `tests/invariants/post-cta-test.php`. Categories `close-business` (`1185`, EN) and `zakrytie-biznesa` (`1187`, RU) are created, Polylang-linked, and assigned to posts `43099` and `43096` on staging and live (no per-post meta override needed; activates automatically on plugin deploy).
- **Previously committed (`2026-12-22`, `737eaf1` / `ef0cea1`, `./check.sh` & `phpcs` green):**
  - Folded real-module batch, multi-number split, Unicode/vanity/zero-width normalization, and `PHONE_COUNTRY_CONFIGS` structure checks into `tests/phone-pattern-gate-test.php` (64/64 passing) and deleted the stale copy-pasted `tests/phone-sanitizer-audit.php`.
  - Reorganized `tests/invariants/` from 18 audit-diary and micro-fix files into 13 subsystem files (`cache`, `channel-tracking`, `core-and-admin`, `currency-conversion`, `environment`, `language-permissions`, `post-cta`, `public-seo-and-performance`, `rewriter`, `rum-contract`, `schema`, `translator-and-modules`, `wsform`), preserving all **554** invariant assertions (`0` failed, `0` `phpcs` issues).
  - Updated `AGENTS.md` and `tests/invariants/README.md` with the one-file-per-subsystem test rule.
- **Previously committed (`2026-12-17`..`2026-12-21`, `./check.sh` green):**
  - Rewriter taxonomy-base-removal multi-segment `%category%` + existing term gate (`rewriter-test.php`), `reference_id` fallback & live page language in channel tracking (`84e72d3`, `704c8d1`, `channel-tracking-test.php`), per-size `.avif`/`.webp` featured-image preload (`1e9f768`, `public-seo-and-performance-test.php`), and `option-title` Service `Offer.name` (`60dc9af`, `schema-test.php`).
- **Previously committed (`2026-12-14`, `5fb3227`, ready to deploy to live):**
  - `modules/wsform/wsform.php` (`frl_wsf_translate_fields`) + `tests/invariants/wsform-test.php`: translates WS Form `tel` field validation labels (`intl_tel_input_label_number`, `_country_code`, `_short`, `_long`) during `wsf_pre_render` without requiring `frl-translate` class. After deploying to live `pbservices.ge`, purge Kinsta site + edge cache and paste RU/AR/ZH strings in Polylang.
  - Note: full-repo `phpcs` flagged 1 pre-existing associative-array spacing line in `core/cache/class-cache-manager.php:1468`.
- **Previously committed and deployed to live prod (`pbservices.ge`):**
  - Greenshift `pre_render_block` hidden-block short-circuit, `render_block` cloned-ID CSS collision guard, and `wp_kses_allowed_html` SVG preservation in `modules/thirdparty/thirdparty.php`, plus DB SVG/ID cleanup across 58 posts (`enable_head_inline` enabled, caches purged, 0 PHP errors).
  - Audit remediation batches (59 initial findings + 3 deep-sweep waves + 2 regression-review rounds; verified locally via `php -l`, `phpcs`, invariant/phone/audit tests).
  - RUM beacon v2 (46 columns + `messenger_click` + `fetch keepalive` fallback; downstream `website-analysis` parser wired).
  - `importmap-polyfill` module option (`thirdparty_importmap_polyfill`, default `0`).
  - `wsform_external_footer` shared-file patch (default `0`).
  - `subdomain_adapter` (`ru.pbservices.ge`, registered off/unmanaged).
- **Feature inventory:** full current subsystem/module state is up to date in `progress.md`.

## Open

- All deep-audit remediation batches (C1 intentional docs, H1–H6, M1–M12, L1–L10, and valid doc/comment discrepancies) implemented, verified via `./check.sh`, and committed locally on `main` (ready to deploy to live prod when desired).
- Deferred activation/doc items remain parked in `~/code/knowledge/BACKLOG.md`.
