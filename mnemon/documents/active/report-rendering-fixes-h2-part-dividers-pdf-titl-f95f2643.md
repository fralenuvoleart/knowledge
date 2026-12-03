---
id: "f95f2643-b2e7-4440-93d1-339e350cd9ea"
title: "Report rendering fixes — H2 Part dividers, PDF title from first heading, locale-safe dates (Nov 2026)"
description: "Fix round closing six items from the kinsta-logs/report-export fidelity audit: Kinsta report now emits one H1 with ## 🧾 PART dividers, SEO PDF title derives from the report heading instead of a --title flag, short-series guards, locale-independent month parsing, and the heading-is-a-label rule. Includes evidence, gate results and the judgement calls."
status: "active"
created_at: "2026-11-09T08:42:33.236Z"
updated_at: "2026-11-09T08:42:33.236Z"
content_hash: "0a4f94a40c28a96f5f4c6bc7399fa396233d7b96bd8a7c9d370549f6691ee308"
source_paths:
  - ".agents/skills/kinsta-logs/scripts/analyze_logs.py"
  - ".agents/skills/kinsta-logs/scripts/verify_urls.py"
  - ".agents/skills/kinsta-logs/scripts/register.py"
  - ".agents/skills/kinsta-logs/references/report-structure.md"
  - "seo/report/visuals.py"
  - "seo/report/headings.py"
  - "seo/report/build_report.py"
  - "seo/COMMANDS.md"
  - "seo/check.sh"
session_ids:
  - "2a2f552c-e8f2-481c-8b0e-bbc28749715d"
memory_body_ids:
  []
---

# Report rendering fixes (Nov 2026)

Fix round for six defects raised in the earlier audit
(`8556967d-e692-4023-b06b-f62afe2c1efc`, "Report fidelity audit — kinsta-logs + report-export
inputs disagree"). That document records *what was wrong*; this one records *what changed and why*.
At the time of writing nothing was committed and no live Kinsta/Google call was made — all evidence
comes from local rebuilds of the existing 9 Nov Kinsta run and the 5 Nov SEO run.

## 1. Three H1s in the Kinsta management report

`analyze_logs.py` emitted `# PART 1: SUMMARY & FINDINGS` / `# PART 2: TECHNICAL APPENDIX` as H1s
beside the report title. They are now H2s with a shared emoji prefix:
`## 🧾 PART 1: …` / `## 🧾 PART 2: …` (`analyze_logs.py:375`).

- The divider **text** is unchanged (`PART 1: SUMMARY & FINDINGS`) so `analyze_logs.py --validate`
  keeps passing; only the heading level and the emoji moved.
- `verify_urls.py` (`PART1_RE = r'^#+ (?:\S+ )?PART 1:.*?(?=^#+ (?:\S+ )?PART 2:)'`, line 21) now
  matches both the old `# PART` form and the new `## 🧾 PART` form, so it still works on archived
  reports. Checked against a real old report (4,797 chars captured) and a real new one (4,800).
- Rebuilt report: 1 H1, both dividers present, `validate_report.sh` → `VALIDATE: ALL PASSED`,
  PDF title still `Kinsta Health Report - pbservices.ge (live)`.

## 2. SEO PDF titled `seo-audit` instead of the report name

The PDF takes the report's own first heading; `build_report.py:69` writes it via
`report_title(skill, site)` using the `SKILL_TITLES` map in `seo/report/headings.py:6`.

- `export_pdf.py` and `send_email.py` calls no longer pass `--title`; `seo/COMMANDS.md` and
  `seo/references/skill-common/pipeline.md` were corrected to match (they had disagreed).
- Rebuilt 5 Nov report: first line `# SEO audit — pbservices.ge`; `pdftotext` on the PDF agrees.
- `test_the_title_names_the_site_and_every_skill_has_one` fails if any `seo-*/` folder has no entry
  in the map, so the map cannot silently drift.
- One old assertion was deliberately changed: `test_build_contains_header_asof_and_sections`
  previously asserted `"# seo-audit" in md`; it now asserts the readable title and the absence of the
  slug. Behaviour change requested by the owner, not a weakened test.

## 3. Visual tiles that fabricate or crash

`seo/report/visuals.py`:

- The `10+ clicks and no paid term` segmentation rule was pulled out of a tile's *target* field into
  its *driver* prose (`visuals.py:478`). Rule: a tile's value and target are figures a run file can
  explain; a criteria/rule statement belongs in the prose field. Guarded by
  `test_numbers_trace_to_the_run_folder`.
- Both series loops are length-guarded (`visuals.py:252-262`): two click weeks with one impression
  week now renders "not available" instead of raising `IndexError`. Regression test
  `test_a_short_series_is_said_not_an_index_error`.

## 4. Locale-dependent `%b` parsing in `register.py`

`_window_bounds()` parsed `DATE UTC → DATE UTC` with `strptime("%d %b %Y %H:%M")`, which depends on
the process locale. Replaced with a fixed month table (`_MONTHS`, `register.py:453`).

Honest framing: forcing `it_IT.UTF-8` did **not** reproduce a failure on this machine — this locale's
data accepts both `Nov` and `nov` — so this is hardening, not a verified bug fix, and the code comment
says exactly that. Rubbish input still returns `(None, None)`.

## 5. Heading is a label, not a sentence

`references/report-structure.md` now states the rule: a heading is a label (≤ ~10 words), e.g.
`### Cache Root Cause Analysis`, never `#### ✅ Cache HIT at 84% … Edge Caching confirmed active …`.
Findings and verdicts belong in the body. `export_pdf.py` demotes any heading longer than 110
characters to a plain paragraph and prints a NOTE, so a slip stays readable — but the source should be
fixed, not the symptom.

## 6. Gate

`bash seo/check.sh` → **ALL GREEN** after the code changes; the two later doc edits were re-checked
with `resolve --check` plus the link/doc tests (`test_shared_contract_links_present`,
`test_shared_sections_come_from_includes`, `test_scratch_links_are_not_checked_but_other_broken_links_are`,
`test_visuals_compile`) and the kinsta suites (`test_analyze_logs.py` 9/9, `test_register.py`,
`test_report_v2.py`, `test_review*_fixes.py`, `test_actionable.py`). `VALIDATE: ALL PASSED`.

## Judgement calls worth keeping

- **The `except` clause in `build_report.py` was not widened.** Catching `IndexError` there would print
  `ERROR list index out of range` — a worse diagnostic than the traceback; the length guard removes
  the crash instead. Deliberately declined, owner informed.
- **Compatibility over cleanliness for the Part dividers:** keeping the divider text identical was
  chosen so validators and the URL verifier keep working on both old and new reports.
- Independent review was not run in that session (two review subagents hung); the diff was re-read by
  the author instead. Treat the change set as owner-reviewable rather than independently verified.
