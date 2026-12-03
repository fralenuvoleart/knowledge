---
id: "6d8d6079-b0e0-48a7-8ac5-982f20c15efa"
title: "pbservices.ge hero text pinned to bottom — scroll-driven animation gs_2714 (translateY 50vh), not late CSS"
description: "pbservices.ge RU/EN homepage hero investigation: .hero-content shifted ~50vh down and clipped is the scroll-driven animation gs_2714 ending at translateY(50vh), with a conditional-only disable; one-line fix and the unresolved browser condition."
status: "active"
created_at: "2026-11-15T01:58:38.958Z"
updated_at: "2026-11-15T01:58:38.958Z"
content_hash: "521578e84f569d55280f0cb11a0fe732b6c73daaa47bbe47666293637af9775a"
source_paths:
  []
session_ids:
  - "483f3bd9-ec4e-4bf4-8f28-18b819e2d3bc"
memory_body_ids:
  []
---

# pbservices.ge hero text pinned to the bottom (15 Nov 2026)

Default site `pbservices.ge`, WordPress + Kinsta, theme `pbs`/greenshift. Symptom from a RU-homepage recording (identical CSS on EN): the `.hero-content` block holding the h1 «Ваш местный партнер для жизни и бизнеса в Грузии» sits at the bottom of the hero, only the h1 is partly visible, and the excerpt/subtitle overflow hidden below. The hero image renders at full height and the text stays in the wrong position the whole recording — it never moves on scroll.

## Root cause (confirmed from live HTML/CSS)

Not late-loading CSS. The block is positioned by an inline `<style>` that ships with the HTML, and the movement comes from a scroll-driven animation whose end state is a half-viewport downward shift.

```css
.hero-content {
  position: sticky; top: 100px; height: 100vh;
  padding-top: 120px; /* later overridden to 100px */
  display: flex; flex-direction: column;
  justify-content: center; align-items: center;
  animation: gs_2714 both;
  animation-timeline: scroll();
  animation-range: entry 0 cover 33%;
}
@keyframes gs_2714 {
  from { transform: translateY(0); }
  to   { transform: translateY(50vh); }
}
```

The disable is only conditional, so it does not fire in browsers that do support `animation-timeline: scroll()`:

```css
/* critical.css */
@supports not (animation-timeline: scroll()) {
  .hero-content, .hero-image { animation: none !important; }
}
/* inline */
@media (prefers-reduced-motion) {
  .hero-content { animation: none !important; }
}
```

In a browser that mis-handles scroll-driven animation, the animation collapses to a 0 s time-based animation with `fill-mode: both`, jumps straight to `translateY(50vh)`, and holds it at every scroll position. `.section-hero { overflow: hidden }` then clips the bottom half — matching the recording exactly.

## Fix (one line)

Make the disable unconditional — delete the `animation`, `animation-timeline`, and `animation-range` lines from `.hero-content`, or replace the `@supports not (...)` wrapper with a plain `.hero-content, .hero-image { animation: none !important; }`.

## Unresolved (flagged, not proven)

Which browser/condition triggers it for the one affected visitor is not pinned from CSS alone. The working hypothesis is a browser without proper `animation-timeline: scroll()` support **and** a stale cached `critical.css` predating the `@supports` fallback. The confirming data-point is the recording's browser/device (visible in Clarity session details) plus the computed `top`/`transform` of `.hero-content` in that browser. Related but distinct investigation: header navbar dead-zone document `c93876cb-1658-4e5b-8b9e-21ad2785449d` (that one owns the font-swap "About us" question).

## Artifacts
- EN rendered HTML: `/home/francesco/code/knowledge/projects/pbservices/lead-investigation/dsh-homepage-rendered-2026-11-15.html`
- RU HTML read live: 731788 bytes
- Working context doc: `/home/francesco/code/knowledge/projects/pbservices/lead-investigation/dsh-PERF-RUM-CLARITY.md`
