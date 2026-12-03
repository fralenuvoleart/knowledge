---
id: "de581059-7f7f-480e-8749-59b0edece312"
title: "kinsta-logs performance report — Key events holds the answers only; the peak block belongs in the appendix (Nov 2026)"
description: "Owner correction and resulting placement rule: the \"The peak, with its URLs and addresses\" block (statement, five busiest URLs, client addresses with network/country, user-agent) is an appendix section between \"Which requests used the most PHP time\" and \"Latency by page type\"; Key events keeps only its four burst answers. Also records the SKILL.md layout-line drift that hid the rule from the doc of record, and the checks used."
status: "active"
created_at: "2026-11-13T01:50:35.638Z"
updated_at: "2026-11-13T01:50:35.638Z"
content_hash: "98a03694887770f626a1b7a78f9e87516c0c5df24190fff229d87a70f7f9878f"
source_paths:
  - ".agents/skills/kinsta-logs/scripts/perf_exec.py"
  - ".agents/skills/kinsta-logs/scripts/build_performance_report.py"
  - ".agents/skills/kinsta-logs/scripts/validate_performance.py"
  - ".agents/skills/kinsta-logs/SKILL.md"
session_ids:
  - "099cf8df-444f-4319-8995-4b09d0728755"
memory_body_ids:
  []
---

# Key events holds the answers only — the peak block goes to the appendix

Status: **implemented and shipped, 2026-11-12/13, commit `85505f0` "kinsta-logs: keep the peak's addresses
out of the overview".** Report shape and section inventory: `ca2ebd84-7a00-4c3e-ab83-e02dcdccdc0f`
(one performance report, appendix carries the management sections). Implementation record of the
surrounding changes: `2ad6962c-6101-47a9-8319-4624f70bc27c`.

## The owner's correction

The request was that the peak block — "The peak, with its URLs and addresses" plus its tables — does not
belong in the overview. What happened instead was that the whole `Key events` section was moved. The
owner's words:

> As I said, you are n idiot. I asked you about the part "The peak, with its URLs and addresses" + table,
> its a detail tht doesnt go in the overview part. I didnt tell you to move the ENTIRE KEY EVENTS SECTION!!

The object named was one block *inside* a section; the change applied to the enclosing section. The
corrected instruction afterwards was explicit: `Key events` goes back exactly where it was with its four
bullets and nothing else; the peak block becomes an appendix section.

## The rule that now holds

- **Body:** Summary → Open high-priority tasks → Top 3 actions → **Key events (the four burst answers,
  never the peak's addresses)** → Key numbers → Timeline → Insights → What changed.
- **Appendix order:** … → Which requests used the most PHP time → **The peak, with its URLs and
  addresses** → Latency by page type → …
- The peak section itself is unchanged in content: the concurrency sentence (peak time, in-flight count
  against worker count, distinct client IPs in the sample), the busiest URLs table, the addresses table
  with network and country, and the user-agent.

Rationale: the burst answers are decision-level ("did we have bursts?"), the URLs/IPs/user-agent are
diagnostic detail. Mixing them makes the overview long and buries the answers under tables.

## Where the code and the doc of record live

- `perf_exec.py` — the `Key events` bullets, and no longer appends the peak detail.
- `build_performance_report.py` — places the peak block in the appendix (its `drop` list keeps the
  dashboard "Peak burst" key out of the body).
- `validate_performance.py` — section-order list updated to the new arrangement.
- `SKILL.md` — the layout line ("key events (four burst answers, never the peak's addresses) · … appendix
  (the peak with its URLs and addresses, …)").

**Drift found in the same pass:** the `SKILL.md` layout line still described the peak as part of key
events, i.e. the doc of record contradicted the builder. Fixing only the code would have left the next
run re-introducing the block. When a section moves, the layout line in `SKILL.md` is part of the change.

## Verification used

`validate_performance` → `VALIDATE: ALL PASSED`; the repo gate `seo/check.sh` → `ALL GREEN` (report,
visuals, block and path tests, plus the kinsta-logs script tests with 0 failed); PDF re-exported from the
rebuilt Markdown to `~/Documents/Reports/pbservices.ge/kinsta-logs/PDF/`. Both the Markdown and the PDF
were regenerated, not hand-edited.
