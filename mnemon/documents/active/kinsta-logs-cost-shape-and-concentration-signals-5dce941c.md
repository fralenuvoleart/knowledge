---
id: "5dce941c-cd0a-4eec-9a3d-54451a6fccc6"
title: "kinsta-logs cost shape and concentration — signals.access_detail gains minutes + top_client, and the prose must state burstiness and origin (owner, 2026-11-11)"
description: "How the kinsta-logs performance report stopped reporting a bare rate: signals.access_detail now carries minutes (busiest, active, top10_share) and top_client (requests, share, distinct_ips), guarded by test_depth.py::test_access_detail_states_shape_and_concentration, plus the D20 additions that every cost states its shape and concentration and every summary topic names its subject."
status: "active"
created_at: "2026-11-11T02:11:47.296Z"
updated_at: "2026-11-11T02:11:47.296Z"
content_hash: "7ae405807bd0d5413415bce619a652f9e8f9ad9fe76ab5656938237be856ca02"
source_paths:
  - ".agents/skills/kinsta-logs/scripts/signals.py"
  - ".agents/skills/kinsta-logs/scripts/tests/test_depth.py"
  - ".agents/skills/kinsta-logs/SKILL.md"
  - ".agents/skills/kinsta-logs/references/performance-analyst.md"
  - ".agents/skills/kinsta-logs/references/conciseness-directives.md"
  - ".agents/skills/kinsta-logs/references/analyst-rules.md"
session_ids:
  - "bc7da754-3dd2-4a30-b922-334714a53971"
memory_body_ids:
  []
---

# Cost shape and concentration (owner, 2026-11-11)

Repo `~/code/automations`, skill `.agents/skills/kinsta-logs/`. Report under revision:
`~/Documents/Reports/pbservices.ge/kinsta-logs/` (`live-2026-11-10_231707`, window 10 Nov 11:52 → 23:16 UTC);
`perf_context.json` in the run folder, MD/PDF in `MD/` and `PDF/`.

**Status: permanent — implemented in the skill, guarded by a test, report rebuilt, `VALIDATE: ALL PASSED`,
PDF re-exported, gate (`bash seo/check.sh`) ALL GREEN.**

Builds on the D20 prose rule and its final blacklist form (`03a35225-0ef6-4008-8e40-84e3b943a4ab`, which this
**extends**, not replaces), and on the earlier plain-prose drafts
(`00b6f843-a90d-4b6e-b1fe-dfa138f40e18`). Cards and tables stay exempt; the rules below are prose-only.

## What was wrong

The headline shape the owner had approved was a **rate**: "404s went from 2 to 56 an hour". He rejected it on
evidence grounds, not on length: *"'2 an hour' and '56 an hour' doesn't tell me if it was distributed or a burst
during peak time (bot, server down)."* A rate is an average over a window; it hides both the spread of the events
and who caused them. Two further problems sat behind it:

- The rate was not computable at all: `perf_context.json` carried only the 404 **count**, never a per-run rate,
  so that sentence was uncitable and the validator refused it.
- The existing card said "624 came from browsers", which a reader takes as real visitors hitting dead links.

## What the data actually showed

A `per hour` / `busiest minutes` breakdown of the 642 page 404s:

| Fact | Value |
|---|---|
| Active clock minutes containing 404s | 60 |
| Busiest single minute | 41 requests |
| Top 10 minutes | 342 requests = 53.3 % |
| Clusters | 17:00–19:00 (337) and 21:00–22:00 (229) |
| Client | 82.4 % from one browser-like UA string (`Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36`) |
| Origin addresses behind that UA | 140–150 distinct IPs (529 of 642 requests) |
| Facebook crawler | 10 requests (`facebookexternalhit`) |
| Nature of the hits | plain WordPress 404s; the rest of the site answered 200 in the same minutes |

So: **bursty, not a drizzle; one distributed scraper, not a crowd; not the server.** That is the insight worth a
headline, and it is why shape replaced trend.

## The chosen sentence (owner: "I like that")

> 99 % of pages were built in 1.2 s, but 404s came in bursts — 10 minutes held half of them — and took a quarter of
> everything the server does.

Summary topics became the subjects: **Page speed**, **404s**, **Server capacity**, **Capacity check**. Labels like
"Busy spells" and "Capacity unseen" are banned because they do not say what they are about.

## The instrument

`signals.access_detail()` (`scripts/signals.py`) computes two new blocks from rows already stored — no extra log
fetch, no new log field:

```
minutes:    { busiest: 41, active: 58, top10_minutes: 10, top10_share: 53.3 }
top_client: { ua: "Mozilla/5.0 (Macintosh…", requests: 529, share: 82.4, distinct_ips: 140 }
```

`minutes` = busiest minute, count of active minutes, size and share of the busiest ten; `top_client` = the single
most frequent user-agent string with its request count, share of the signal and the number of distinct IPs behind
it. Both are written into `perf_context.json`, so every run can answer "steady or bursty?" and "one client or many?".

Guard: `test_depth.py::test_access_detail_states_shape_and_concentration` (plus the existing `access_detail` shape
assertions). All test files reported 0 failed; gate ALL GREEN.

## The rules added to D20 (and its mirrors)

1. **Every cost states its shape and concentration** (owner, 2026-11-11): bursts or a steady drizzle, one client or
   many. Use the recorded `minutes` / `top_client` — "10 minutes held 53 % of them, 82 % from one browser-like
   client on 140 addresses".
2. **The summary topic names the subject** (owner, 2026-11-11): "Page speed", "404s", "Server capacity" — never a
   metaphor or label.

Stated in `SKILL.md` ("Plain but precise prose"), `references/performance-analyst.md`,
`references/conciseness-directives.md` (D20, with the audit check) and `references/analyst-rules.md` (checklist).

## Trap for future edits

The `top_client` share is about *one user-agent string across many IPs*, not one person or one address. Prose that
says "one client" must keep "browser-like" or "on N addresses" attached, or it reads back as a single visitor — the
same misreading the old "came from browsers" card caused.

## Rationale worth keeping

The owner did not want a different topic label or a shorter sentence; he wanted the sentence to be **true at the
level a non-engineer can act on**. A rate answers "how many"; he needed "when, and from whom" — which is the
difference between a broken site and a scraper campaign. The fix therefore landed in the data layer (compute the
shape once per run, store it) rather than in prompt wording, so the next report cannot regress into an average.
