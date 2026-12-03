---
id: "9060f852-011e-470c-a80e-3dffcc7a8bec"
title: "pbservices.ge lead investigation — canonical merged document map (dsh-investigation.md)"
description: "Routing/handoff note: the investigation is consolidated into dsh-investigation.md; the older dsh-* files are superseded. Conclusion evidence lives in b68103b6/f26db2d0/8c52265c."
status: "active"
created_at: "2026-11-15T08:37:08.721Z"
updated_at: "2026-11-15T08:37:08.721Z"
content_hash: "9f3eb4015472c8ec65a03c0f2e4bd64cfa66a3e0b67d5d0d7d2a234b26643637"
source_paths:
  - "~/code/knowledge/projects/pbservices/lead-investigation/dsh-investigation.md"
  - "~/code/knowledge/projects/pbservices/lead-investigation/dsh-findings.md"
  - "~/code/knowledge/projects/pbservices/lead-investigation/dsh-report.md"
  - "~/code/knowledge/projects/pbservices/lead-investigation/dsh-PERF-RUM-CLARITY.md"
session_ids:
  - "0c4fbb15-969f-4fea-ab11-2c8ad1b8cdd1"
memory_body_ids:
  []
---

# pbservices.ge lead investigation — canonical document map (15 Nov 2026)

The whole investigation was merged into one canonical file:

- `~/code/knowledge/projects/pbservices/lead-investigation/dsh-investigation.md` — the final merged
  document. It answers the owner's four questions first, then backs each with evidence. **Read this file
  going forward.**

Superseded files (kept for reference only; each carries a "Superseded → `dsh-investigation.md`" banner):

- `dsh-findings.md`
- `dsh-report.md`
- `dsh-PERF-RUM-CLARITY.md` (the beacon/Clarity metric definitions were merged in)
- `dsh-comparison.md` — **deleted 15 Nov** while the merge was in flight; its reconciled content is now
  inside `dsh-investigation.md`.

Separate, not part of this merge:

- `claude-investigation.md` — the independent reviewer's own merged document (appeared 15 Nov, not
  touched by DSH).

Minor known wrinkle: `dsh-investigation.md` still cites `dsh-comparison.md` as one of its sources even
though that file was deleted (flagged at the time, not fixed). Do not treat that cite as a live path.

## Where the actual conclusion evidence lives

The full cross-source evidence and each correction round are in three active documents — read them for
numbers, do not re-derive:

- `b68103b6-d414-4abd-8e29-43c709448a7c` — second correction: the **recent** 6-week decline is
  **Yandex-ads-led, not organic** (Yandex conv 4.24→3.35/day −21%, clicks −22%; Google "Georgia RU"
  −65% clicks; concentrated in Russian-language leads, 59% of the drop).
- `f26db2d0-a550-4639-96e5-549aad5625b2` — first correction: the **8-month baseline** trend is
  organic-led (Google organic 5.2→3.5, −33%).
- `8c52265c-76fa-4175-b0bd-a5a4867f72c0` — original 14 Nov reconciliation (form healthy, Russia
  throttle, bot traffic, weekday low-lead causes).

One-line verdict: the recent lead drop is Yandex ads + the Google "Georgia RU" campaign (Russian-language
paid ads), not organic and not visitors-in-Russia. The Russia throttle (~60% never finish loading) is a
real but separate defect; "slow Western desktop" is bots; Friday is the weak weekday. Fix order:
restore/rebalance Yandex + Google RU campaigns → Russia throttle → Clarity review of the 43/92
typed-and-left form drop-offs → bot filter in GA4.
