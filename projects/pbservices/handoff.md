# Handoff — Service Pricing Blocks SEO/GEO Update (`pbservices.ge` EN)

**As of:** 2026-12-17
**Status:** **DONE LIVE & VERIFIED (`25/25` EN pages, `44/44` offers, `0` failures)**

## Completed & Live (2026-12-17)
- **Master `Service Prices` Sheet (`1tLEEQdym9uyZPRud0LARGv6IawpqBtwkx174Nprbzrg`):** Fixed statutory state fees on Work Permit (`G11`/`G42`: `200 GEL` 30 calendar days / `400 GEL` 10 working days), Visa & Property Residency (`G9`/`G26`/`G41`: `300 / 450 / 600 GEL`), Close LLC (`G7`: `200 / 400 GEL per registry filing`), and Tax Residency HNWI (`G10`: `No Fee`). Confirmed PSP License `5,000 GEL` is statutorily accurate.
- **Synced pricing pattern (`45364`) live & staging:** All 4 tab `option-description` slots unhidden + single-option card centering CSS (`:not(:has(.gs_tab:nth-child(2)))` + `grid-area` reset) active.
- **`fralenuvole` (`60dc9af`) live & staging:** `FRL_ENV_PBS_TEMPLATE['schema']['service_offers']` uses `'name' => 'option-title'` (fallback `tab-title`); live `environment` cache group refreshed via `frl_cache_clear(..., null, false)`.
- **All 25 live EN service pages (`https://pbservices.ge/services/*/`):** Promoted one `wp eval-file -` per page (no sitewide cache flush) and verified `25/25` canonical HTTPS responses (`HTTP 200`, `0` staging URLs, balanced CSS braces, `44/44` visible DOM descriptions, monthly/per-document billing clarity, `Included` deliverables on 10 non-government services, and `44/44` full `Offer.name` + `Offer.description` in `OfferCatalog` JSON-LD).
- **Tracker updated:** `SEO/GEO Strategy Tasks` (`1AWvV2TcWOV33EZOkvPc_VLA9BWWDPeB1ogC-lX10fjk`) `SEO Tasks` `P3` and `GEO Tasks` `G01` notes updated.

## Next Step in Fresh Session
- Pick the next open EN SEO/GEO backlog track from `handoff-seo-geo.md` (`O1`/`G05` Off-Site Authority & GBP reviews, `G06` Georgia hiring-model comparison guide, `G07` PB vs. Big Four & vertical hubs, or `BACKLOG.md` PSP body-copy `10,000 GEL` → `5,000 GEL` fix).
