---
id: "8335b70f-3043-4a04-bc5d-d5187d2a2652"
title: "kinsta-logs evidence blocks — one dimension per table, ranked by requests, and the \"Shape\" line (Nov 2026)"
description: "Owner-corrected layout for the from-the-logs evidence tables in the kinsta-logs performance report: one dimension per table, every table sorted by requests, facts true of every row moved to a header, browser→browser-like, client-naming threshold, and the still-unapproved \"Shape:\" line (bursty vs distributed) with its proposed thresholds."
status: "active"
created_at: "2026-11-11T02:36:48.523Z"
updated_at: "2026-11-11T02:36:48.523Z"
content_hash: "12431f7c7f011ac8b48882304f891cf17fc5ff77c62fc7f14da86442d3ba8609"
source_paths:
  - ".agents/skills/kinsta-logs/scripts/perf_report.py"
  - ".agents/skills/kinsta-logs/scripts/signals.py"
  - ".agents/skills/kinsta-logs/scripts/tests/test_actionable.py"
  - ".agents/skills/kinsta-logs/scripts/tests/test_signals.py"
  - ".agents/skills/kinsta-logs/SKILL.md"
  - ".agents/skills/kinsta-logs/references/performance-analyst.md"
  - "Documents/Reports/pbservices.ge/kinsta-logs/MD/report_pbservices.ge_live_202611102317_performance.md"
session_ids:
  - "409195d4-bc0f-4a2d-9a36-b1e263f73640"
memory_body_ids:
  []
---

# kinsta-logs evidence blocks — table layout and the shape line

Follows `025170f3-d6bb-4b99-9f0c-18e48d14243e` (typography + "PHP time by matched rule"), on top of
`ca2ebd84-7a00-4c3e-ab83-e02dcdccdc0f` (one report only) and `d9563418-e2c7-473d-89f6-9650a6b81636`
(post-merge cleanup audit). Those stand unchanged. Repo `~/code/automations`, skill
`.agents/skills/kinsta-logs/`; run under test `report_pbservices.ge_live_202611102317_performance`
(validated, PDF exported).

Everything below came from owner review of the evidence cards, not from an audit.

## What the owner rejected, and why

**A per-URL column set does not fit these blocks.** Asked for
`Requests | URL | What | Who | Detail | Referer | Time window`, the answer was no: the block summarises
642 requests across 612 URLs and 177 clients, so Referer (no referer on all 642), Time window (one
10-hour window) and Detail (restates What/Who) would be blank or identical on every row. A URL-first
column set describes a *per-URL* table instead — `Requests | URL | Client | Referer | First → Last`,
top 10 URLs, placed under the summary block, not replacing it.

**One table mixing four dimensions does not read.** The block held a user-agent row, address rows, a
class row and URL rows under one header, so nothing said whether "529 UA requests" and "35 IP requests"
add up (they overlap). Also: the client must be named *first* — "one client or many, and who?" is the
question a reader asks of any cost.

## Rules that landed

1. **Every table is ordered by requests, descending, requests as the first column** — the status-code
   table, the signals table and the resolver tables too ("every table, every time").
2. **One dimension per table**, each sorted by requests: `Who sent them` (Requests · Share · User-agent ·
   Addresses) and `Where they went` (Requests · URL · Referer) are separate tables, never neighbours.
3. **Facts true of every row move to the header**, e.g. "no referer on 632 of 642" and the who split
   (`624 browser-like · 17 crawlers · 1 AI assistant`) become clauses above the tables, not rows. A
   three-row who table that sums to the total is collapsed to a line.
4. **`card_logs` row order** (`perf_report.py`): user-agent + share → busiest clients → distinct total →
   who → URLs → referers. A client is named only when it sent ≥ 3 requests **and** ≥ 25 % of them;
   otherwise the row reads "no single client" (previously "1 (50 %)").
5. **`browser` is renamed `browser-like`**: the class means "browser user-agent, network not checked",
   not a person. The evidence made the point — 529 of those requests came from one UA string on 140
   addresses.
6. **No judgement words in prose**: "inside Google's good band" became "inside Google's 0.8–1.8 s
   needs-improvement range" (TTFB 1.19 s for real users).

Guarded by `test_actionable.py` (`test_card_logs_are_tables_from_the_cited_signals_only`,
`test_card_examples_carry_urls_source_and_clients`) and `test_signals.py`; `seo/check.sh` ALL GREEN,
`VALIDATE: ALL PASSED`.

## Open, not approved: the Shape line

The owner's test question — *"the xxx requests: was it a burst, and from a single client?"* — was not
answerable in one glance from the proposed layout; it needed a "When" line, a "Who" line and the first
client row. Proposal (in the card, above the totals):

```
Shape:  bursty · one client
        10 minutes held 53 % (17:49–19:01, 21:59–22:14) · 82 % from one UA on 140 addresses

Shape:  distributed · many clients
        58 minutes, busiest 5 · largest client 9 % on 12 addresses
```

Rationale: the tables become evidence for that line instead of the place the reader works it out.
Rejected alternatives — two "Answer" rows in a two-column table (long cells wrap badly at card width);
badges `BURST` / `ONE CLIENT` (a badge without its number is a verdict, which the prose rule forbids).
Desired threshold is mechanical: "distributed" when the busiest 10 minutes hold under 30 % of requests,
"bursts" above.

**Missing data:** `signals.access_detail` stores `busiest`, `active`, `top10_share`, `top_client`, but
not the clock windows — grouping active minutes into runs (top two) is an addition to the same function,
no new data source. The owner gave feedback first; nothing in the Shape line is implemented.
