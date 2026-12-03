---
id: "f80655ee-908a-4a17-b31d-9f36efd042b6"
title: "kinsta-logs evidence block — the Question/Answer table (owner's option A), real burst windows, and the 53 % window that did not exist"
description: "Owner-approved replacement for the proposed \"Shape:\" line in the kinsta-logs from-the-logs block: a two-column Question | Answer table, the discovery that top10_share (53 %) is ten non-contiguous minutes so it cannot sit next to a clock window (the real busiest 10 contiguous minutes are 21:59–22:09 with 82 requests = 13 %), the \"between X and Y\" convention when there is more than one burst, and the rejected multi-scale 10x/5 % rule."
status: "active"
created_at: "2026-11-11T02:48:34.789Z"
updated_at: "2026-11-11T02:48:34.789Z"
content_hash: "bd75c353fa0d00a206dd8065c752a3decbfaf72a7efe1814eb1b7b2cca019761"
source_paths:
  - ".agents/skills/kinsta-logs/scripts/signals.py"
  - ".agents/skills/kinsta-logs/scripts/perf_report.py"
  - ".agents/skills/kinsta-logs/scripts/tests/test_actionable.py"
  - ".agents/skills/kinsta-logs/scripts/tests/test_signals.py"
  - ".agents/skills/kinsta-logs/SKILL.md"
  - ".agents/skills/kinsta-logs/references/performance-analyst.md"
session_ids:
  - "3ed3c824-b6e9-46b9-a1f1-2bef489b373e"
memory_body_ids:
  []
---

# kinsta-logs evidence block — the Q&A table and the real burst window

Follows `8335b70f-3043-4a04-bc5d-d5187d2a2652` (one dimension per table, ranked by requests,
`browser-like`, client-naming threshold) and `5dce941c-cd0a-4eec-9a3d-54451a6fccc6`
(`signals.access_detail` minutes + top_client, D20 prose rules). Those stand; this record extends them
and **corrects one number they quote**. Stage-2 background: `345c656b-967c-4972-87f6-ce3e7b9647e9`.

Repo `~/code/automations`, skill `.agents/skills/kinsta-logs/`; run under test
`report_pbservices.ge_live_202611102317_performance`; data source the 642 page-404s of 10 Nov 2026.

## The owner's decision: a two-column Q&A table, not a "Shape:" line

The earlier proposal put a free-standing `Shape: bursty · one client` line above the block. The owner
asked whether the table itself could answer his question — *"the xxx requests, was it a burst, and was
it from a single client?"* — and then chose the row-label form ("I like A"):

```
Page URL answered by WordPress with 404

| Question                | Answer                                                                    |
| 642 requests — a burst? | Yes · 53 % of them happened in just 10 minutes · 17:49–19:01, 21:59–22:14  |
| From a single client?   | Yes · 82 % came from one user-agent, using 140 addresses                  |
```

Rejected alternative B, one row with columns `Requests | Distribution | Top 10 minutes | When | Top
client`: it scans in one sweep but wraps to four lines in an ~80 mm card column. Keep B only for a
full-width appendix table. Also rejected: badge-only verdicts (`BURST`, `ONE CLIENT`) — a badge without
its number is a verdict, which the prose rules forbid; and a per-URL column set
(`Requests | URL | What | Who | Detail | Referer | Time window`), rejected a second time because the
block summarises 612 URLs and 177 clients, leaving Referer/Time window/Detail blank or identical on
every row.

Why the Q&A form works: the reader finds his own question in the first column, the answer is keyed to
it, two columns wrap once, and the ranked tables underneath become evidence rather than the place
where the reader has to assemble the answer from headers.

## The number that had to be withdrawn

`minutes.top10_share = 53.3 %` is the ten **busiest separate minutes**, not ten consecutive ones. Printed
next to a clock window it is a false statement, and the owner caught the implication. Measured on the
real log:

| Window | Requests | Share of 642 |
|---|---|---|
| Busiest single minute (21:59) | 41 | 6 % |
| Busiest 3 contiguous minutes (17:48–17:50) | 60 | 9 % |
| Busiest 10 contiguous minutes (21:59–22:09) | 82 | 13 % |
| Busiest 15 contiguous minutes (18:30–19:55) | 272 | 42 % |

So the honest sentence for that report is *"No · the busiest 10 minutes held 82 (13 %), between 21:59
and 22:09"*, not the 53 %/"10 minutes held half of them" phrasing used in `5dce941c…`. **Rule: a share
may only be printed beside a window if both were computed on the same contiguous window.** Checks:

- 45 runs of active minutes at a 2-minute gap, 35 at 5, 21 at 10, 11 at 15 — so "the burst" depends
  entirely on how far apart minutes may be and still count as one run; the gap must be stated.
- Eight minutes had 30 or more requests, spread from 13:32 to 22:08. There is no single burst here.

## "Between X and Y" only when there is one burst

When the peak is one spike, name it: "between 17:48 and 17:50". When the load arrives in many short
spikes, naming one window implies the rest did not happen, so the sentence names the biggest spike and
says it repeats:

> Yes · 60 of them arrived in 3 minutes, between 17:48 and 17:50 · eight minutes had 30 or more

## The rule the owner rejected

A multi-scale test (burst when any scale is ≥ 10× the window's own average rate and holds ≥ 5 % of the
requests, printing the scale that won) was rejected as over-complicated and confusing for the reader;
he asked to discuss thresholds separately and keep the earlier simple proposal in the meantime. The
underlying point still stands and should not be lost: a percentage-in-10-minutes test misses a
steady hour-long bot campaign (≈ 17 % in any 10 minutes), while a 15-minute or 3-minute scale catches
it. Do not reintroduce the multi-scale wording in a report without asking him first.

## Plain-English requirement for the answers

"10 minutes held 53 %" was rejected as something no English reader would understand. Use the verb a
person would use, and put the percentage in front of what it measures:

| Don't | Do |
|---|---|
| 10 minutes held 53 % | 53 % of them happened in just 10 minutes |
| one UA on 140 addresses | one user-agent, using 140 addresses |
| bursty · one client | Yes, in bursts · Yes, one client |

This is a standing communication requirement, not a one-off: he repeats "answer first, clear and simple
English" and reacts strongly when a reply opens with reasoning or uses invented phrasing.

## Implementation state at handoff

`signals.py` gained `_busiest_window()` (contiguous-window search; returned
`{minutes: 10, requests: 51, share: 42.9, start: 21:59, end: 22:09}` on a partial sample) and
`perf_report.py` was mid-refactor of `card_logs`/`_cites`. Three tests failed at the checkpoint
(`test_build_refuses_a_number_not_in_the_data`,
`test_card_examples_carry_urls_source_and_clients`,
`test_card_logs_are_tables_from_the_cited_signals_only` — the latter two on `NameError: _cites`),
so the report was unchanged and the Q&A table, the burst windows and the client share carried by
`signals.access_detail` were **not** shipped. `SKILL.md`, `performance-analyst.md`, D20 and the
checklist already carry the shape/concentration prose rules; the Q&A table still needs its own
guard test.
