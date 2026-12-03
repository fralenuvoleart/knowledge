# Active Context — fralenuvole

**2026-11-28**

## Where it stands

- **All recent batches committed and deployed to live prod (`pbservices.ge`):**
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
