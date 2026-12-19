# Active Context — fralenuvole

**2026-12-17**

## Where it stands

- **Uncommitted local fix (ready to commit & deploy to staging, `./check.sh` & `phpcs` green, fresh-context verified):**
  - `core/rewriter/features/class-taxonomy-base-removal-feature.php` + `tests/invariants/rewriter-routing-test.php` + `tests/invariants/lib/wp-stub.php`: gated the multi-segment post fallback in `resolve_request()` on `%category%` in `permalink_structure` AND an existing `category` term for the leading path segments, stopping bogus prefixes (`/ru/uslugi/<blog-slug>/`, `/services/<blog-slug>/`, `/ru/<anything>/<blog-slug>/`) from serving blog posts with HTTP 200.
- **Committed & deployed to PBS staging + live (`2026-12-17`, `60dc9af`, `./check.sh` & `phpcs` green):**
  - `config/environment/config-environment.php` + `tests/invariants/schema-env-repeater-offers-test.php` (+ `config-options.php` / `config-defaults.php` default suppression cleanup): swapped `FRL_ENV_PBS_TEMPLATE['schema']['service_offers']` to use `option-title` as primary `Offer.name` (`tab-title` fallback); live `environment` cache group cleared and all `25/25` `pbservices.ge` EN service pages verified emitting full `Offer.name` + `Offer.description`.
- **Previously committed (`2026-12-14`, `5fb3227`, ready to deploy to live):**
  - `modules/wsform/wsform.php` (`frl_wsf_translate_fields`) + `tests/invariants/wsform-translate-fields-test.php`: translates WS Form `tel` field validation labels (`intl_tel_input_label_number`, `_country_code`, `_short`, `_long`) during `wsf_pre_render` without requiring `frl-translate` class. After deploying to live `pbservices.ge`, purge Kinsta site + edge cache and paste RU/AR/ZH strings in Polylang.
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
