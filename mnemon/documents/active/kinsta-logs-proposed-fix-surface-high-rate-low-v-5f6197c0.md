---
id: "5f6197c0-af86-49af-b3b9-8505e2f84286"
title: "kinsta-logs proposed fix: surface high-rate low-volume segments and detect country-level throttling (general, not Russia-specific)"
description: "Design proposal (not yet implemented) for the kinsta-logs performance report: surface statistically-confirmed rate outliers regardless of lead count, and add per-country connection timing + TTFB anomaly measure so network-layer throttling flags itself. General across dimensions, not a Russia patch."
status: "active"
created_at: "2026-11-21T03:35:51.330Z"
updated_at: "2026-11-21T03:35:51.330Z"
content_hash: "824ee5590d60b8143f08af18f54a0c6a2770687e1bc90a738a674855a50603dc"
source_paths:
  - ".agents/skills/kinsta-logs/scripts/rum.py"
  - ".agents/skills/kinsta-logs/scripts/perf_analyze.py"
  - ".agents/skills/kinsta-logs/scripts/build_performance_report.py"
session_ids:
  - "ff8a9396-23c5-4d00-a316-072d1d2f0cd9"
memory_body_ids:
  []
---

# kinsta-logs proposed fix: surface rate outliers and detect country-level throttling

Status: **proposal only — not implemented.** Owner requirement (21 Nov 2026): fix the *general* gap (any dimension), keep estimates/analysis/interpretation honest and accurate, no country patch.

## Root cause

The report has **one output — "Weekly Leads at risk" — and gates everything on it**. That conflates volume (customers lost) with rate (segment broken). A group extreme on rate but small on volume (RU: 15.4% abandon vs 2.0% site, but only 40 excess views ≈ 0.2–0.4 leads/week) is statistically confirmed yet hidden. See `cabf07f2-a0a8-42d7-b719-5623eb06397c` for the current detection/severity/promotion rules.

## Three facts already computed, but collapsed into one

For any segment the skill already computes, and should keep distinct:

- **Rate** — how atypical: 95% range ratio + p-value. (RU 5.9×, p < 0.01.)
- **Volume** — how many people: abandoned / excess views. (RU 46 / 40.)
- **Value** — how many leads at risk. (RU 0.2–0.4, honestly small.)

## Fix 1 — surface the rate fact (presentation rule, not a threshold)

> The summary names the segment with the highest statistically-confirmed rate ratio, using its real numbers, regardless of lead count.

Example line: "RU visitors left at 15.4% — 5.9× the site's 2.0% — the steepest segment, though only 46 of 299 views and 0.2–0.4 leads a week." Nothing invented: `p < 0.01` + the 95% range is already the "real, not luck" gate. The `≥1 lead/week` gate stays **only** for severity (red = costs the business); it stops being the *only* thing mentioned.

## Fix 2 — detect a country-level throttle

Beacon already records `ttfb`, `connect`, `tls`, `dns`, `wait` per view with `country` (rum.py `connection()`), but:

1. `connection()` aggregates timing only by Paid/Organic, never by country.
2. Connection time is not an anomaly measure — detector checks only abandon rate, JS error rate, LCP.
3. "Beacon never loaded" (unseen) is broken down by page type, not country.

Two plumbing changes surface already-collected data, reusing the existing test (1.5× ratio, min views, p < 0.01), no new threshold:

- Aggregate connection timing by country (`country × ttfb/connect/tls`).
- Add **"server response (TTFB)" as an anomaly measure** next to abandon rate and LCP, so "RU TTFB is 3× the rest" fires with the same "very sure" language.

## Honest interpretation: two measured numbers → one derived statement

The throttle fingerprint is a *contrast* derivable from measured numbers:

- **TTFB/connect high + LCP normal = connection/edge layer** (network throttle).
- **LCP high + TTFB normal = page layer** (heavy page / slow render).

A true throttle also shows: **abandon ↑ + failed file loads (`no_message` class) ↑ + TTFB/connect ↑, while site JS errors stay flat.** The flat-vs-rising contrast separates network throttling from page/script bugs. Important nuance: throttling raises *failed file loads* (no_message — "file failed to load; no script involved"), NOT *site JS errors* (runtime script bugs). The only indirect site-error path is an inline call into a never-arrived script ("… is not defined"), which is noisy.

Report wording should say "points at the connection/edge layer" — a hypothesis, not proven cause.

## What not to do

- Don't inflate RU's lead estimate — leave it at 0.2–0.4.
- Don't add a "≥20 views" (or similar) new gate — the p-value test already decides what's real.
- Don't name any country in the logic — every change is dimension-agnostic (country, device, page type, ad source behave the same).

## Earlier concrete variant (event 2569, superseded by the general design)

A narrower one-liner was considered: make red an OR in `severity()` — "surely ≥3× AND (≥1 lead/week OR ≥20 extra views)", reviving the dead `critical_excess: 20` config. The final design above is preferred because it introduces no new threshold and separates rate/volume/value instead of folding volume back into severity.

## Skill files

- `.agents/skills/kinsta-logs/scripts/rum.py` — beacon columns, `connection()` (timing aggregation, currently Paid/Organic only), `summarize()`, `lead_rate()`.
- `.agents/skills/kinsta-logs/scripts/perf_analyze.py` — `anomaly_rows()`, `severity()` (detection/severity logic).
- `.agents/skills/kinsta-logs/scripts/build_performance_report.py` — overview promotion/ranking.

Related records: `cabf07f2-a0a8-42d7-b719-5623eb06397c` (current rules), `f26db2d0-a550-4639-96e5-549aad5625b2` (lead investigation — do not conflate RU *language* leads with RU *country* visitors).
