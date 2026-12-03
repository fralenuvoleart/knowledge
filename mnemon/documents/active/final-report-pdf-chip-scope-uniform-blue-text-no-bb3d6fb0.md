---
id: "bb3d6fb0-724c-4f9c-a1cd-1a38da055659"
title: "Final report-PDF chip scope: uniform blue text (no monospace) and no chips in the summary box or headings"
description: "Final chip styling state in the report-export PDF theme: #d3e8f8 background + #2563eb text, body font everywhere (monospace dropped from code), chips suppressed in the summary box and in headings via inline(chips=False), trailing punctuation kept outside the chip. Supersedes the typography/scope lines of e971087d and extends e09df40d."
status: "active"
created_at: "2026-11-10T04:31:11.774Z"
updated_at: "2026-11-10T04:31:11.774Z"
content_hash: "5dfa4fdf128704f160d6c6d5a0fc1a58fa239eae9dbeca3414ad93d77bb204c3"
source_paths:
  - ".agents/skills/report-export/references/theme-report.typ"
  - ".agents/skills/report-export/scripts/md_to_typst.py"
  - ".agents/skills/report-export/SKILL.md"
session_ids:
  - "723a7da1-66ce-4964-acca-d17039cccc96"
memory_body_ids:
  []
---

Supersedes the typography and scope lines of `e971087d` (final `#d3e8f8` colour) and extends `e09df40d`
(one-chip design). Same repo area: `.agents/skills/report-export/references/theme-report.typ`,
`.agents/skills/report-export/scripts/md_to_typst.py`, `.agents/skills/report-export/SKILL.md`.

## Settled chip style

```typst
#let code-fill = rgb("#d3e8f8")   // table-header blue; url-fill and link-fill alias it
#let code-chip(it, size, outset, radius) = box(fill: code-fill, outset: outset, radius: radius,
  text(font: <body font>, size: size, tracking: -0.07em, fill: link-col, it))
#let url-chip(body) = box(fill: url-fill, inset: (x: 2pt, y: 0.5pt), outset: (y: 1pt), radius: 2pt,
  text(fill: link-col, body))
```

- Background `#d3e8f8` and text `#2563eb` (`link-col`) for **everything** on a chip: backticked spans,
  Markdown links, bare URLs, site paths, `…/` abbreviations, IPv4s, and the card log tables built inside
  the theme.
- **One typeface for all chips**: the body font. Monospace was dropped from code spans on the owner's
  instruction ("Say the word if code should drop the monospace too" → yes), so code no longer looks
  different from an address. The earlier rule "only real code stays monospace" is dead.
- The pair (bg + text colour) came from the link styling on `https://cn.bing.com/`, which the owner
  pointed at as the reference. A request about one attribute must not silently change another.

## Where chips are deliberately NOT drawn

Two output paths skip them; both call the converter's `inline(..., chips=False)`:

1. **Summary box** — values pass through `_content_value()`, so headline and bullet prose in the summary
   panel stay plain (e.g. `legacy /service/ redirects` is not chipped).
2. **Headings** — the `#{1,6}` branch of the markdown loop parses heading text with `chips=False`, so a
   path in a `##` line prints as plain text.

Everything else (body prose, lists, tables, cards) goes through `_addresses()` and gets the chip.

## Punctuation fix

Trailing `.,;:)` are trimmed off the match and emitted outside the chip, so a sentence ending in a path
renders `/wp-login.php` + period rather than a chip swallowing the full stop.

## Verification used

Rebuild both PDFs (`report_pbservices.ge_live_202611100200_performance.pdf`,
`report_pbservices.ge_live_202611100204.pdf` in `~/Documents/Reports/pbservices.ge/kinsta-logs/PDF/`),
run the skill tests (`TESTS_OK`), and count exact-colour pixels on the rendered pages — the source `.typ`
only says what was written; the pixel count says what the reader sees. The summary-box exclusion was
confirmed by extracting text and checking that `Look at /wp-login.php now` and the panel body contain no
`#url-chip[...]`.

## Lesson

When the owner rejects a change, revert the *unrequested* attribute first and re-ask with a hex or a
referent instead of re-guessing; repeated blind recolours were the actual failure here, not the hue.
