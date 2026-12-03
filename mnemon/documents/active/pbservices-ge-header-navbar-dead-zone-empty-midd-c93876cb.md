---
id: "c93876cb-1658-4e5b-8b9e-21ad2785449d"
title: "pbservices.ge header navbar \"dead zone\" — empty middle is a CSS layout gap, not a replay glitch"
description: "pbservices.ge header investigation: rage clicks on .navbar caused by a flex space-between dead zone (fixed 1200px width, hidden Home item, absolute z-index:2 header), plus deferred.css anchors and unconfirmed font-swap shift."
status: "active"
created_at: "2026-11-15T01:29:29.074Z"
updated_at: "2026-11-15T01:29:29.074Z"
content_hash: "9282f8f0da16ecf81c8357fc9fbe85cae8cf1d1f75cf518b503a93bfc34075e3"
source_paths:
  []
session_ids:
  - "b7ade876-be09-4cfe-aa31-5738697533d2"
memory_body_ids:
  []
---

# pbservices.ge header navbar dead zone

Investigation 15 Nov 2026 (default site pbservices.ge, WordPress + Kinsta, theme `pbs`/greenshift). Symptom: devtools highlights `.navbar` itself when clicking the blank middle of the header, and Clarity rage clicks cluster there. Conclusion: the middle is a real, empty, clickable zone.

## Root cause (confirmed from live markup/CSS)
- `.site-header` is `position:absolute; z-index:2; top:0; right:0; left:0` — floats over the hero, so clicks anywhere in the header strip hit it.
- `.navbar` is `display:flex; justify-content:space-between; width:var(--wp--style--global--wide-size,1200px); max-width:100%; column-gap:10px; padding-top/bottom:15px; padding-left/right:min(3vw,20px)`. Logo far left, menu far right → empty middle.
- `.site-header .main-nav-home { display:none !important }` hides the "Home" menu item, shortening the menu and widening the gap.

Net effect on desktop: a ~1200px-wide band whose middle is an empty clickable zone, so rage clicks land on `.navbar`.

## Plausible but unconfirmed: font-swap shifts "About us" left
Nav layout CSS lives in `deferred.css`; fonts are local Raleway/Ubuntu. If a web font swaps in after first paint, menu items widen and the right-anchored menu grows leftward, moving "About us" toward the middle. Classic font-swap layout shift — the strong candidate, not yet proven from files.

## Live DOM structure
`header.wp-block-template-part` → `.site-header-inner.alignfull` → `.topbar` (Polylang language flags + CTA buttons + sliding review/form panel) → `.navbar` → `.navbar-logo` (logo SVG link) + `.navbar-menu` (`.is-responsive.main-nav.wp-block-navigation` with responsive-container mobile panel).

Template parts/blocks holding the header:
- "Header Hero" — post 23256, `wp_template_part`
- "Main Menu" — post 23287, `wp_block`
- "Header Landing Page" — post 48670, `wp_template_part`

## deferred.css anchor points (line refs)
- footer nav rules ~78
- `.site-header .wp-block-navigation .wp-block-navigation__submenu-icon` ~198–222
- `.main-nav>li.has-child` ~244, `.main-nav>li>a` ~248, `.main-nav>li.has-child>a` ~254
- `.wp-block-navigation__container` ~335
- `.wp-block-navigation__responsive-container` / dialog / item.megamenu ~339–342

## Artifacts
- Rendered HTML snapshot: `/home/francesco/code/knowledge/projects/pbservices/lead-investigation/dsh-homepage-rendered-2026-11-15.html`
- Working context doc updated with same findings: `/home/francesco/code/knowledge/projects/pbservices/lead-investigation/dsh-PERF-RUM-CLARITY.md`

## Open question
Settle "menu too far right" vs "font-shift moves the menu" with a real desktop screenshot (F12 open, cursor over the blank spot) plus the Clarity click-map X/Y.

Related record: `c8cfc310-64af-426e-bf82-f15a5cd36c99` (how to read Clarity rage/dead-click counts — rage clicks are the signal, dead clicks mostly noise).
