---
id: "025170f3-d6bb-4b99-9f0c-18e48d14243e"
title: "kinsta-logs report typography and the \"PHP time by matched rule\" table semantics (Nov 2026)"
description: "Owner corrections after the single-report merge: appendix sections must be real headings with specified h2/h3 sizes and h3 spacing; the PHP-time table is renamed to \"PHP time by matched rule\" with a lead stating rows are matched rules and the time is attribution, not causation. Includes the theme lines to change and verification."
status: "active"
created_at: "2026-11-10T06:11:41.350Z"
updated_at: "2026-11-10T06:11:41.350Z"
content_hash: "38ba14cd489aececef7b96e318b8fe0f85e5da504269238f77d7356eb8ad586b"
source_paths:
  - ".agents/skills/kinsta-logs/scripts/perf_report.py"
  - ".agents/skills/kinsta-logs/scripts/build_performance_report.py"
  - ".agents/skills/kinsta-logs/scripts/render_performance_typst.py"
  - ".agents/skills/kinsta-logs/SKILL.md"
  - "Documents/Reports/pbservices.ge/kinsta-logs/PDF/report_pbservices.ge_live_202611100200_performance.pdf"
session_ids:
  - "7edc6abe-779f-479c-b2c5-6cda351a5d49"
memory_body_ids:
  []
---

# kinsta-logs report — typography and table-labelling correction

Follows `d9563418-e2c7-473d-89f6-9650a6b81636` (post-merge cleanup audit) and builds on the one-report
migration. Repo `~/code/automations`, skill `.agents/skills/kinsta-logs/`. Run under test:
`~/Documents/Reports/pbservices.ge/kinsta-logs/` with a live PDF export (15 pages). All of this came
from owner review of the rebuilt report, not from the audit itself; the audit record stands unchanged
and does not contain these items.

## 1. Appendix titles must be real headings, and their size is owner-specified

The owner asked whether titles like *Attack/Security Findings* were bold text or headings. They are
`###` headings, styled by the theme (12 pt semibold navy), and are present in the PDF outline — the
export carried 19 outline entries. They *read* like bold text because level-3 size sat close to body
size.

Owner instruction, applied verbatim — do only this:

| Level | Size | Spacing |
|---|---|---|
| h2 | 15 → **17.5 pt** | unchanged |
| h3 | 12 → **14 pt** | **18 pt above, 9 pt below** (was 12 / 5) |

Theme rules to edit live in the Typst template's heading `show` rules
(`show heading.where(level: 2)` / `level: 3`), not in the markdown builder — so any future report-style
request of this kind belongs in the template, not in `perf_report.py`.

## 2. "Load by finding" was mislabelled — renamed to "PHP time by matched rule"

The owner rejected "Load by finding": the section implied a link to a *finding*, but the rows are
whatever rule the request matched — a Sheet finding only when the rule is mapped to one, otherwise the
raw signal. Two distinct facts had to be stated, and the section renamed to say both without a
glossary:

- **Rows are matched rules**, e.g. `.php path answered by PHP with 404` next to `#8 301 redirects…`.
- **The time is attribution, not causation** — the PHP time of the requests that matched that rule,
  each request counted once under the first rule it matched, so shares never overlap.

The lead sentence now in the report (`perf_report.load_table`, called from
`build_performance_report.py`, two call sites: main section and technical appendix):

> PHP-seconds in the window: 612.9. A row is a rule that requests matched — a Sheet finding when the
> rule is mapped to one, otherwise the signal itself. Each request is counted once, for the first rule
> it matched, so the shares never overlap; the time is those requests' PHP time, not time that finding
> caused.

Names were updated everywhere the string appeared: `SKILL.md` (report shape line, which earlier still
said "load by finding"), `build_performance_report.py` (two dict keys), and the template's section
order kept in step.

## Reusable lesson

A table title that names a causal relationship the data does not support costs a review round. Label
by the mechanical predicate actually evaluated ("matched rule"), and put the non-causality in the lead
rather than relying on the title. The same pass also shows the owner distinguishes advisory offers
("say the word and I'll add a hairline") from instructions; he answered with a different, minimal
change and expected exactly that change.
