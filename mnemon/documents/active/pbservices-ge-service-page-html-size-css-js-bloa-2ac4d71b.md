---
id: "2ac4d71b-b210-417b-9a9b-1fda75b20d92"
title: "pbservices.ge Service Page HTML Size & CSS/JS Bloat Investigation (Nov 2026)"
description: "Measured HTML payload breakdown of live pbservices.ge Greenshift service pages (~700 KB raw / ~118 KB gzip), verdict to keep dedupe_css and skip render_block dedupe, and ranked no-theme-change optimization targets (WS Form 203 KB inline JSON/CSS, Greenshift File System CSS + 46 KB duplicate block, SVG sprites)."
status: "active"
created_at: "2026-11-24T06:32:54.417Z"
updated_at: "2026-11-24T06:32:54.417Z"
content_hash: "0e0e293ae2934134727a04d53fcaf228462842c952b4fac73a433de702d880aa"
source_paths:
  []
session_ids:
  - "2af7b0ee-8c0e-4913-9124-ec0a23249e6f"
memory_body_ids:
  []
---

# pbservices.ge Service Page HTML Size & CSS/JS Bloat Investigation (Nov 2026)

Related:
- `6cc83058-44ff-432a-a8a9-2bc48ecf2e06` (YMYL Content Audit & Staging Handoff — flagged 146–231 inline `<style>` tags per service page)

## Measured Baseline (Live Service Pages)

Measured directly against live HTML responses for two Greenshift service pages:

| Component | `/services/individual-entrepreneur-georgia/` | `/services/crypto-license-georgia/` | Share of HTML |
|---|---:|---:|---:|
| **Total HTML (gzip)** | **715.4 KB** (118.2 KB) | **695.5 KB** (117.2 KB) | 100% |
| Inline `<style>` tags | 359.8 KB (231 tags) | 343.4 KB (151 tags) | ~50% |
| Inline `<script>` tags | 180.9 KB (36 tags) | 183.0 KB (37 tags) | ~26% |
| Inline `<svg>` icons | 79.5 KB (76 SVGs) | 73.5 KB (61 SVGs) | ~11% |
| Actual page HTML & text | ~95 KB | ~95 KB | ~13% |
| DOM nodes | 1,599 | 1,416 | — |

## Decision: Keep `dedupe_css`, Skip `render_block` Dedupe

| Metric | IE Service Page | Crypto Service Page |
|---|---:|---:|
| Raw inline CSS (gzipped) | 355.5 KB (38.4 KB) | 340.2 KB (36.8 KB) |
| Exact duplicate `<style>` blocks surviving `dedupe_css` | **0 blocks (0 KB)** | **0 blocks (0 KB)** |
| Extra blocks a `render_block` ID-dedupe filter would catch | **3 blocks** (<1 KB gzip) | **2 blocks** (<1 KB gzip) |
| Identical rules with different `gsbp-*` IDs (selector-merge ceiling) | 44 blocks (−27.6 KB raw / −5.7 KB gzip) | 4 blocks (−9.5 KB raw / −5.0 KB gzip) |

- **Keep existing `dedupe_css` filter:** zero exact-duplicate `<style>` blocks survive on live.
- **Skip `render_block` ID-dedupe and selector-merging parsers:** negligible wire savings (<1 KB gzip for `render_block`; ~5 KB gzip ceiling for fragile selector-merging because Brotli/gzip already compresses repeated CSS rules by ~90%).

## Top Optimization Opportunities (No Theme Change Required)

Fixing WS Form + Greenshift CSS delivery can remove ~300–450 KB raw (~50–65% of uncached HTML):

1. **WS Form inline JSON + inline CSS (~203 KB raw on every page — highest impact)**
   - `ws-form-footer-inline-js`: **148.2 KB** of inline `window.wsf_form_json_config`.
   - Inline CSS: **55.1 KB** (`43.4 KB` `[data-wsf-style-id="1"]` + `11.7 KB` validation CSS).
   - **Action:** switch WS Form CSS from inline to external stylesheet (browser-cached across pages) and switch form loading to AJAX / load-on-interaction (especially for modal forms).

2. **Greenshift double-emitting post CSS (~46–90 KB wasted; bypasses `dedupe_css`) + 151–231 inline `<style>` tags**
   - Both pages emit `greenshift-post-css-inline-css` (**39.5 KB** on IE, **90.3 KB** on Crypto) **plus** an un-ID'd **46.0 KB** `<style>` block starting with the same `#gspb_row-id-gsbp-1eddc92` selector (`dedupe_css` misses it because the two strings are not byte-identical).
   - **Action:** switch Greenshift → Settings → CSS Management from inline CSS to **File System** (external, cacheable CSS per page) and investigate the source of the 46.0 KB un-ID'd `#gspb_row-id-gsbp-1eddc92` duplicate block.

3. **Repeated inline `<svg>` icons (~73.5–79.5 KB raw, 61–76 SVGs per page)**
   - **Action:** consolidate repeated checkmarks/UI icons into a single `<svg>` `<symbol>` sprite referenced via `<use href="#..."/>` to cut ~60 KB raw and trim several hundred DOM nodes.

4. **Lower priority (WP core inline CSS, ~43.1 KB raw):** `global-styles-inline-css` (22.7 KB) and `wp-block-navigation-inline-css` (20.4 KB).
