---
id: "e09df40d-dc5a-4732-9e73-a0c8485ac4f9"
title: "One light-blue chip for every URL, path and IP in PDF reports — report-export converter auto-detection"
description: "Final state of the address-chip rule in the report PDFs: one `code-fill` background for backticked spans, Markdown links, bare paths/URLs/IPs; how md_to_typst.py detects them; the Typst pitfalls (two fills, `*/` comment collision, semicolon swallow, break opportunities) and how the render was verified."
status: "active"
created_at: "2026-11-10T03:59:55.474Z"
updated_at: "2026-11-10T03:59:55.474Z"
content_hash: "77a8978fe4dee1bdfaf55813fde84531ae595206df1583b98a162800618a41d8"
source_paths:
  - ".agents/skills/report-export/scripts/md_to_typst.py"
  - ".agents/skills/report-export/SKILL.md"
  - ".agents/skills/report-export/references/theme-report.typ"
session_ids:
  - "f180aa3c-ad4b-4d1b-8f0a-da28e868a7b1"
memory_body_ids:
  []
---

# One light-blue chip for every URL, path and IP in PDF reports

Follow-up to `ba457a3a-64ba-42ef-8f31-5fe8a41d3681` (dashboard inline-code chip was near-white on
white paper, so table URLs looked unhighlighted). That document covers the first fix: point the
dashboard's `show raw.where(block: false)` at the shared `code-chip`, and chip address-looking cells in
card log tables. This one records the **final rule** the owner settled on, and why the first fix was not
enough.

Files: `.agents/skills/report-export/scripts/md_to_typst.py`, `.agents/skills/report-export/SKILL.md`,
and the shared Typst themes (`theme-report.typ` and the classic/management theme) under
`.agents/skills/report-export/references/`.

## The rule (owner's wording)

*"there are 2 bg colors for urls, I want only consistent light blue … I want also IPs highlighted:
94.59.84.97"* — with a list of addresses that were still bare: `https://pbservices.ge/wp-login.php`,
`https://pbservices.ge/ar/offers/international-it-company-ar`,
`…/aktivnee-vsego-v-gruzii-zastraivaetsya-tbilisi-i-poberezhe-chernogo-morya-1024x512.jpg` + its size
list, `POST /wp-admin/adminajax.php`, `GET /blog/page/6/`, `/.well-known/`, `94.59.84.97`.

Final rule, now also stated in `SKILL.md`:

- **One background for everything**: `code-fill` (`#dbe4ee`). `link-fill` is defined as `link-fill =
  code-fill`, so a Markdown `[text](url)` link, a backticked span, a bare path and an IP all sit on the
  same chip. Link *text* may stay blue; the background never varies.
- The chip marks *this is an address*, not decoration — plain words ("no referer", "crawler") stay bare.
- Highlighting must not depend on the author remembering backticks.

## Where it lives — three render paths, one primitive

The inconsistency had three independent sources, which is why fixing the theme alone did not remove it:

1. **Body/prose** goes through `md_to_typst.py`. Backticked spans produced a code chip; plain-text
   addresses produced nothing.
2. **Card log tables** are built *inside* the Typst theme from raw strings (`_card()` in
   `theme-report.typ`), so no markdown converter ever sees them. They classify each cell: URL, path or
   IPv4 → `url-chip`; otherwise plain `text()`.
3. **Dashboard vs classic theme**: the dashboard once painted inline code with `fill: paper`
   (`#f7f9fc`, near-white) instead of `code-fill` — present in the PDF, invisible to the eye.

All three now call the same chip primitive: `code-chip(it, size, outset, radius)` = `box(fill:
code-fill, outset: …)` + monospace text, and `url-chip(body) = code-chip(body, 1.06em, (x: 2pt,
y: 1.2pt), 2pt)` for bare addresses. The themes' `raw` show rules and the converter both import
`url-chip` by name, so a theme missing the symbol fails at first render instead of silently changing
the layout.

## Detector in the converter

A new `_addresses()` pass runs over the plain slices between markdown tokens (so it cannot touch code
spans, already-highlighted links, or emphasis), and wraps each hit in `#url-chip[…]`:

- full URLs — `http`/`https`/`www.` prefixes;
- site paths — a token starting with `/`, e.g. `/wp-admin/admin-ajax.php`, `/blog/page/6/`,
  `/.well-known/`; trailing punctuation (`,`, `.`, `;`, `)`) stays outside the chip;
- abbreviated paths beginning `…/` (e.g. the long `-1024x512.jpg` srcset variant);
- IPv4 only, anchored: `regex("^[0-9]{1,3}(\\.[0-9]{1,3}){3}$")` — a plain `1/3`, `24/7`, `p50/p95`,
  `read/write` is not a path and stays bare.

Typst details that bit during implementation:

- `**/.well-known/…**` broke the build because Typst reads `*/` as the end of a block comment; bold is
  therefore emitted as `#strong[…]` rather than `*…*` (same weight, no comment syntax collision).
- `#strong[a]; b` prints "ab" — Typst ends an embedded call at `;` and swallows it, so a semicolon
  directly after a call is escaped (`\1\\;`).
- Long hostnames/URLs get invisible break opportunities (zero-width spaces) via `break_long_tokens`, so
  a chip can wrap in a narrow column without changing the printed text.
- Table cells ask for a chip size proportional to the cell text (`(table-code-size / cell-size) * 1em`)
  so code never dominates the row.

## How it was verified

- Convert the sample markdown, then inspect the emitted `.typ`: every listed address appears inside
  `#url-chip[…]` and non-addresses (`24/7`, `1/3`, `read/write`) do not.
- Rebuild the PDF and **count chip-coloured pixels** in the rendered pages (Pillow), per page: e.g. the
  Legacy `/service/` card page went from 0 to 995 chip pixels, and the URL-bearing pages held ~127 /
  995 / 1759. Pixel counts are the useful check because a near-white chip on white paper still "renders
  fine" by exit code.
- `VALIDATE: ALL PASSED` from the export, plus the skill test suite (`TESTS_OK`) and both PDFs rebuilt
  (`report_pbservices.ge_live_202611100200_performance.pdf`, `…_202611100204.pdf`) under
  `~/Documents/Reports/pbservices.ge/kinsta-logs/`.
- The management report (classic layout) already used `code-fill`; it is unchanged, so any visible
  difference between the two reports now means a regression.

## Open points

- Detection is deliberately conservative: bare hostnames without a scheme (`pbservices.ge/foo`) and
  IPv6 are not chipped. Extend only with a failing example in hand.
- The detector runs on text after `html_inline()`, so addresses arriving inside raw HTML spans are
  chipped only if that pass leaves them as plain text.
