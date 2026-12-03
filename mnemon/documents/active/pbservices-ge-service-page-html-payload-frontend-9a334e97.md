---
id: "9a334e97-1cd7-4815-84fc-83f6ba2331a8"
title: "pbservices.ge Service-Page HTML Payload & Frontend Optimization Investigation (Nov 2026)"
description: "Measured HTML/CSS/JS/SVG payload breakdown for pbservices.ge service pages (700 KB raw), why dedupe_css should be kept while render_block dedupe, Greenshift Css location changes, and WS Form AJAX lazy-loading are ruled out, and the agreed plan to replace WS Form native inline CSS (-55 KB) with an external stylesheet."
status: "active"
created_at: "2026-11-24T07:06:18.267Z"
updated_at: "2026-11-24T07:06:18.267Z"
content_hash: "9e8d3f46e6e8708beead00e278697c39ad737db3ad0a0d3bec59ade785c487b1"
source_paths:
  []
session_ids:
  - "0ad0b5ba-2710-4cc0-be74-91ddcb1f9d42"
memory_body_ids:
  []
---

# pbservices.ge Service-Page HTML Payload & Frontend Optimization Investigation (Nov 2026)

Related:
- `6cc83058-44ff-432a-a8a9-2bc48ecf2e06` (pbservices.ge YMYL Content Audit & Staging Handoff — Greenshift DOM/CSS verification)
- `7f249645-d405-43cd-a999-cec06487ffce` (WS Form end-to-end submission verification)
- `6a0f7f25-3700-412b-82f7-b2bf589ec101` (WS Form REST 401 resolution — deferred footer config)

## Measured Live Payload Breakdown

Measured directly on two live `pbservices.ge` service pages:

| Component | `/services/individual-entrepreneur-georgia/` (715.4 KB raw / 118.2 KB gzip) | `/services/crypto-license-georgia/` (695.5 KB raw / 117.2 KB gzip) | Share of HTML |
|---|---:|---:|---:|
| Inline `<style>` | 359.8 KB (231 tags) | 343.4 KB (151 tags) | ~50% |
| Inline `<script>` | 180.9 KB (36 tags) | 183.0 KB (37 tags) | ~26% |
| Inline `<svg>` | 79.5 KB (76 SVGs) | 73.5 KB (61 SVGs) | ~11% |
| Remaining HTML/text | ~95 KB (1,599 DOM nodes) | ~95 KB (1,416 DOM nodes) | ~13% |

Largest inline contributors:
- `ws-form-footer-inline-js`: **148.2 KB** raw (`window.wsf_form_json_config`, ~18–22 KB gzipped).
- WS Form inline CSS: **55.1 KB** raw (`43.4 KB` `[data-wsf-style-id="1"]` + `11.7 KB` validation CSS).
- Greenshift post CSS: `greenshift-post-css-inline-css` (**39.5 KB** IE / **90.3 KB** Crypto) plus a second un-ID'd **46.0 KB** `<style>` block starting with `#gspb_row-id-gsbp-1eddc92` (not byte-identical, so it bypasses `dedupe_css`).
- WordPress core inline CSS: `global-styles-inline-css` (**22.7 KB**) + `wp-block-navigation-inline-css` (**20.4 KB**).

## Evaluated & Ruled-Out Optimizations

1. **`render_block` Greenshift CSS ID-dedupe filter — Ruled out (keep existing `dedupe_css` only):**
   - Existing `dedupe_css` already leaves **0 exact-duplicate `<style>` blocks** on both service pages.
   - A `render_block` same-ID `gsbp-*` dedupe filter would catch only **3 blocks** (IE) / **2 blocks** (Crypto) — <1 KB gzipped.
   - Selector-merging identical rules with different `gsbp-*` IDs (44 blocks on IE / 4 on Crypto) would save only **~5.0–5.7 KB gzipped** (38.4→32.7 KB IE; 36.8→31.8 KB Crypto) and is not worth the parser fragility.
2. **Switching Greenshift `Css location` away from `Inline in Head` — Ruled out:**
   - Greenshift generates block CSS at **post-save time**, not dynamically on page load. Switching to `File system` or `Inline in block` breaks existing posts until every post is re-opened and re-saved (plus Kinsta/Cloudflare cache purge).
   - `On-Fly Inline Merged CSS (Beta)` is unreliable in hybrid themes. **Leave Greenshift on `Inline in Head`.**
3. **Click-triggered AJAX lazy-loading of the WS Form modal — Ruled out:**
   - Hero form (always visible on service pages) and site-wide modal share the **same WS Form ID** (no duplicate JSON).
   - `Dynamic Enqueuing`, `Defer`, and `Enqueue in Footer` are already enabled, so the 148.2 KB JSON (~18–22 KB gzip) does not render-block first paint/LCP.
   - Lazy-loading on click would introduce a ~250–600 ms AJAX/init delay on high-intent CTA clicks.

## Agreed Optimization Action

- **Disable WS Form native styling (`Styling` tab) and replace with a slim external custom CSS file:** removes **~55.1 KB** of inline CSS from every page with zero UX or lead-conversion delay. Must preserve minimal layout/state rules (grid/column classes, `.wsf-invalid-feedback`, hidden/disabled states) and verify both valid submission and validation-error states on Staging.
- *(Optional future win)* Consolidating repeated inline `<svg>` UI icons (61–76 SVGs, ~75 KB raw) into a `<symbol>` sprite would trim ~60 KB raw and several hundred DOM nodes.
