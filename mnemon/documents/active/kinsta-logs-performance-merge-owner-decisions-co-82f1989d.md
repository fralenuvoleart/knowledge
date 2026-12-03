---
id: "82f1989d-fb9f-422a-8e17-de36df00df68"
title: "kinsta-logs performance merge — owner decisions confirmed (Nov 2026)"
description: "Owner's accepted answers for the kinsta-logs performance merge: report order, pass/fail criteria, canonical pbservices.ge section paths (legacy /xx/service/ are 301s), findings-table columns, 7-day edge TTL, admin IP. Follow-up to 95e74940 and 9cfa290b."
status: "active"
created_at: "2026-11-08T00:31:24.115Z"
updated_at: "2026-11-08T00:31:24.115Z"
content_hash: "18917b98bd0fb3916526cddb802b494be14132e8a65c3a04364f5923d6eff0b9"
source_paths:
  - ".agents/skills/kinsta-logs/references/site-context.md"
  - ".agents/skills/kinsta-logs/references/kinsta-history.md"
  - ".agents/skills/kinsta-logs/scripts/analyze_logs.py"
  - "specs"
session_ids:
  - "f8d8d676-230d-412d-9a7a-e227cab05f19"
memory_body_ids:
  []
---

# kinsta-logs performance merge — owner decisions confirmed

Follow-up to `95e74940-5d43-4ee8-b91e-6b525d730071` (revised design) and
`9cfa290b-4918-4399-8553-fc702f3b460f` (evaluation). That pair settled *whether* and *how* to fold the
uploaded access-log performance analyser into `kinsta-logs`; those two owner decisions were open there.
This document records the owner's answers, plus the site facts they corrected.
**Status: decisions accepted, no code change yet.** The spec `specs/kinsta-performance-merge.md` was
still to be written when this pass ran.

## Decisions the owner gave

- **Performance section comes first in both reports** — it is the most important section, above
  everything else in the management report and the performance report alike.
- **Criteria are pass/fail with the number beside the verdict**, not bare numbers:
  `PHP p99 < 2 s — PASS (1.04 s)`. A third state, "not verifiable — needs Kinsta APM", is required for
  anything the logs cannot answer; it is what stops a missing signal reading as a clean bill of health.
- **Findings-table shape kept, four columns added** to the existing Sheet
  (Issue identified · Description · Impact · Priority · Proposed solution · Benefit · Status):
  **Evidence** (source, UTC window, numbers — no row carries a measurement today),
  **ID** (stable `P-01`; today the title text *is* the identity, so rewording loses history),
  **Ticket kept separate from Status** (`#12345, opened 5 Nov`; "Kinsta Ticket" is currently a Status
  value, so number and open date have nowhere to live), and **Last checked** (date + window).
  Status becomes a closed list: Open, With Kinsta, Monitor, Done, No action. Priority P0–P3 left as is.
- **Two outputs from one run, same evidence**: the performance report carries every metric, signal and
  full evidence; the management report carries a short performance block — three to five headline
  numbers plus any red finding — aimed at a reader who will never open the technical report.
- **Page types, not a URL list**, for high-value paths (homepage, about, service, blog index, single
  post; EN and RU). A hand-written URL list rots; page types plus a helper that proposes section
  prefixes from the log's first path segment are the intended mechanism.

## Site facts corrected by the owner (pbservices.ge)

- **Canonical section paths** are `/services/`, `/ru/uslugi/`, `/ar/offers/`, `/zh/fuwu/`.
  The English service section is `/services/` — *not* `/service/`.
- **`/service/`, `/ru/service/`, `/ar/service/`, `/zh/service/` are legacy redirects, not sections.**
  Verified in the 3,000-line sample: all twelve such URLs return `301`. They are hit regularly, which
  makes "a 301 set still alive and receiving traffic" a small finding of its own. Treating them as
  structure was an earlier analysis error worth remembering — stray URLs in a log are not structure.
- Section request counts in that sample (3,000 lines, ~6.7 h): `/services/` 126, `/ru/uslugi/` 102,
  `/ar/offers/` 44, `/zh/fuwu/` 34. `/ar/about/` 115 and `/zh/about/` 106 sit beside `/ru/about/` 135,
  so AR and ZH about pages carry comparable traffic even though the brief names EN and RU only.
- **Admin IP to add:** `180.194.202.116` (owner-confirmed) — it was doing plugin updates and cache
  clears in the log, so without it the owner's own admin traffic counts as visitor traffic.
- **Edge TTL is 7 days again** (owner-confirmed, supersedes the July test that set 24 h). Because a
  non-browser request to the live site answers `403`, this is the owner's confirmation rather than a
  measured header; a run should confirm it from a real browser before printing it as measured.
- **Stall duration discrepancy to settle:** the findings Sheet says stalls run 40–180 s, the uploaded
  skill says 40–65 s. One is stale; resolve before the merge prints either.

## Criteria set used by the reports

No page over 10 s; PHP p99 under 2 s; no thread-limit event caused by visitors; no 5xx on a high-value
path. The third and fourth are the ones that distinguish capacity/availability trouble from slowness.

`audit.sh` in the conciseness directives only runs the D-checks, it does not enforce section order —
moving performance to the top is a template change, not a validator fight.
