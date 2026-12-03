---
id: "cabf07f2-a0a8-42d7-b719-5623eb06397c"
title: "kinsta-logs anomaly detection, severity and promotion rules (lead-gated)"
description: "How the kinsta-logs performance report decides which anomaly groups flag, whether they are red or amber, and why only the top few reach the overview: detection thresholds, anomalies.severity config, lead-gating, and the lead model."
status: "active"
created_at: "2026-11-21T01:53:11.443Z"
updated_at: "2026-11-21T01:53:11.443Z"
content_hash: "2e655e7310409fef5261492a3dfcaf28c6d97583992e12f43c1958c61e04163f"
source_paths:
  - ".agents/skills/kinsta-logs/scripts/build_performance_report.py"
  - ".agents/skills/kinsta-logs/scripts/perf_analyze.py"
  - ".agents/skills/kinsta-logs/scripts/perf_exec.py"
session_ids:
  - "99dee12e-99b2-4813-b6c4-84e01b219642"
memory_body_ids:
  []
---

# kinsta-logs anomaly detection, severity and promotion

How the executive performance report turns RUM/beacon group differences into the page-1 Anomalies table versus the appendix ("All anomalies"). Verified on the 20 Nov 2026 live run, when the owner asked why Visitors from RU (15.4% abandon) fired but stayed amber and appendix-only.

## 1. Detection — does a group flag at all?

Thresholds: `min_views 20`, `ratio 1.5`, `min_events 5`, `max_p 0.01`. A group flags when it is all of:

- ≥1.5× the rest of the site, AND
- ≥5 events, AND
- under 1% chance of being noise.

## 2. Severity — red vs amber — config `anomalies.severity`

Red requires BOTH conditions, using the low end of each 95% range:

- surely ≥3× the rest of the site — bottom of the group's 95% range ≥3× the comparison (`critical_ratio: 3.0`), AND
- at least 1 lead a week at risk (`critical_impact: 1.0`).

`critical_excess: 20` is the fallback for groups with no lead estimate (20 extra events); it is unused in this report because every row carries a lead estimate, so red is lead-gated here. Fail either test → amber; grey on a small sample.

Owner intent (config comment, 19 Nov): red was being used too easily, so red now requires a material lead risk — a large percentage gap worth under 1 lead/week stays amber.

## 3. Promotion to the overview

The overview (page-1 top-3 Anomalies table, summary points, top actions) is ranked by "Weekly Leads at risk". Rows below the top-3 cut stay in the appendix only. A group can be "very sure" statistically and still not promote because its absolute lead count is small.

## 4. Lead model

`Weekly Leads at risk = excess page views × site lead rate`, where site lead rate = form submissions ÷ total views. Small audience × high percentage = few leads.

Worked example (the RU case): 299 views, 46 abandoned, 40 excess, ~0.004 leads/view ≈ 0.2 leads/week (95% range 0.2–0.4) — below Paid visitors (0.5–0.9) and Mobile (0.4–0.8), so it stays in the appendix.

## Why this matters

A high-percentage group with a small audience reads as important on rate alone but is correctly held back unless the absolute lead risk is material. When asked "why wasn't X promoted?", check the three gates in order: detection → severity (ratio AND lead-gate) → promotion rank (leads at risk).

Related records: `e3925a5e-ea2a-4c34-bb3b-d3269a77cc33` (comprehensive skill audit), `2e6e0f6f-284d-4e0a-a2dc-586b14c8842e` (builder map and invariants).
