---
id: "58b2e2e0-8be7-44a9-9ed6-75476d5a7f46"
title: "Correction to the address-chip rule: the chip is the pale #eaf1f9, and code spans share it"
description: "Supersedes the colour and font detail in e09df40d on one point: the one background behind URLs/paths/IPs/links/code is the pale #eaf1f9 (not #dbe4ee), addresses keep the body font, and a background-only request must not change colour choice or typeface."
status: "active"
created_at: "2026-11-10T04:14:52.034Z"
updated_at: "2026-11-10T04:14:52.034Z"
content_hash: "3d560434cdd0d2e2f69a622853a4ba6cb06710126841592792a1eddaf8f9b44d"
source_paths:
  - ".agents/skills/report-export/references/theme-report.typ"
  - ".agents/skills/report-export/scripts/md_to_typst.py"
  - ".agents/skills/report-export/SKILL.md"
session_ids:
  - "264b0cae-abed-4788-81e2-5d0e81d85278"
memory_body_ids:
  []
---

# Correction: the one chip background is `#eaf1f9`, not `#dbe4ee`

Read this alongside `e09df40d-dc5a-4732-9e73-a0c8485ac4f9` (the address-chip rule in the report-export
converter). That record is right about *why* it broke and about the converter work; **one detail in it is
now wrong** — it states the single background is `code-fill` = `#dbe4ee`. The owner rejected that value
and the change was reverted. Everything below is the settled state.

Files: `.agents/skills/report-export/references/theme-report.typ` (the colour lives here, one place),
`.agents/skills/report-export/scripts/md_to_typst.py` (bare-address detection → `#url-chip[...]`),
`.agents/skills/report-export/SKILL.md` (the written rule).

## The settled rule

- **One background, `#eaf1f9`,** the pale blue: `let code-fill = rgb("#eaf1f9")`, then `url-fill =
  code-fill` and `link-fill = code-fill`. Backticked spans, Markdown links, bare URLs, site paths,
  `…/` abbreviations and IPv4 addresses all sit on that same chip. The darker `#dbe4ee` is not to be
  reintroduced.
- **The background is the only thing that changes.** Addresses keep the body font at body size; only
  real code (e.g. `x-kinsta-cache: HIT`) stays monospace. So the two kinds of span differ in typeface,
  never in colour.
- The owner's follow-up confirmed code spans on that same pale chip too — hence one `code-fill` used by
  every primitive (`code-chip`, `url-chip`, the `show link` rules, the dashboard's inline `raw` rule,
  and the card log-table cell classifier in `_card()`).

## Why this correction had to be written down

Two consecutive turns broke the "do exactly what was asked" rule in the same way, and the owner's
reaction was explicit: *"I wanted the other color, not this one for bg, and it also changes the font
style for URLs!! Why are you not able to do JUST WHAT i SAY"*. A request to add a background is not a
licence to repick the colour or the typeface. When the owner says "I want only consistent light blue"
or "add a background", the existing colour value and the existing font are fixed constraints; the change
is the *coverage*, not the styling.

## How the final state was verified

Rebuilt the management PDF and counted pixels by colour: the old darker chip `#dbe4ee` appeared **0**
times, the pale `#eaf1f9` about 55 800, and `x-kinsta-cache: HIT` sat on the same pale blue as
`/wp-login.php`. Counting exact-colour pixels in a rendered page image is the cheap, unambiguous proof
that a theme change actually reached the paper — a diff of the `.typ` source is not.

Related, still valid: `ba457a3a-64ba-42ef-8f31-5fe8a41d3681` (the invisible dashboard chip and the
`50 % under` / `95 % under` latency labels).
