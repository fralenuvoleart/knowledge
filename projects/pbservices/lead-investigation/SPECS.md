# `lead-investigation` — Spec (`SPECS.md`)

**Date:** `2026-12-01` | **Status:** Approved spec, 2026-12-02 (`advise → confirm → approve → apply`). Amended 2026-12-02 with the 2 Dec audit (V14–V22, D5–D10, §2.8, §4.4, §5.6). Batches 1–5 implemented & accepted 2026-12-02 (§9).
**Target:** `/home/francesco/code/automations/.agents/skills/lead-investigation/`
**Lineage:** v2 (deterministic pipeline, gates `C1–C10`) is implemented in code — `scripts/audit_gate.py` is the source of truth for `C1–C10`; its mistake → gate rationale is kept in Appendix A. This spec merges and replaces the v3, skill-driven and leads-driven drafts (deleted 2026-12-02). Canonical investigation ground truth & historical baseline (superseding `BASELINE.2026-11-30.md`, merged 2026-12-14): `HANDOFF.md`.

---

## 0. Verified Against Code & Live Sources (2026-12-01)

| # | Fact | How verified |
|---|---|---|
| V1 | `gads_daily.json` already pulls `search_impression_share`, `search_budget_lost_impression_share`, `search_rank_lost_impression_share`; **does not** pull `campaign_budget.amount_micros` | `pull_sources.py:365-380` |
| V2 | `gads_bank_search_terms.json` is a one-off: `ad_group.name LIKE '%bank%'`, limit 200 | `pull_sources.py:421-446` |
| V3 | **Live bug:** `load_yandex_xlsx` keeps one value per `(day, campaign)` and the last file in name order wins, so `2026-11-30_..._nov.csv` (0 conv, Report Wizard without goal) overwrites the Nov 1–12 conversions from `2026-11-13_*.xlsx`. Campaign key mixes `Campaign No.` and `Campaign name` across files | `metrics.py:454-483` |
| V4 | **Live bug:** `dark_campaigns` = `≥100` prior clicks and `0` clicks in the last 14 days of the merged export; `118620449` is absent from the Nov 30 CSV (Campaign Wizard exports separately), so it is flagged dark | `metrics.py:525-540` |
| V5 | **Live bug:** `render_report.py` hardcodes the two disproved claims as prose: *"after campaign X went inactive"* and *"restore inactive campaign X, fix conversion tracking"* | `render_report.py:238-240, 274-277` |
| V6 | Both waterfall lenses already exist: Webforms (`wf_peak_to_curr`, `wf_normal_to_curr`) and all-leads (`all_peak_to_curr`, `all_normal_to_curr`); baselines are selected from `monthly_all_wk` | `metrics.py:1850-1873, 1208` |
| V7 | `Channel of Aquisition` is read but `Backlog` has no special handling; no `incidents.json`, `probes/`, or `findings` exist | `grep` over `scripts/` |
| V8 | A low-lead-weekday **counter** exists (`<10` leads, Mon–Fri, by weekday); no statistical test or causal join | `metrics.py:1471-1512` |
| V9 | `ga4_paid_landing.json` already splits a sessions query from an events query (`sourceMedium × campaign × landingPage [× eventName]`); no `country` dimension | `pull_sources.py:690-722` |
| V10 | Google Search Status feed is a **top-level array**; ongoing incidents have **no `end`**; ranking updates have `service_name = "Ranking"`. **December 2026 core update began `2026-11-24T15:02Z` and is still rolling**; November core update ran `2026-11-10 → 2026-11-24` | Live fetch of `https://status.search.google.com/incidents.json` |
| V11 | `check.sh --scope lead-investigation` exists; `tests/test_lead_investigation.py` has 20 tests | `check.sh:8`, `grep` |
| V12 | GSC is pulled as `date`, `page` (monthly, weekly) and `query` (monthly, `rowLimit 2000`) only; **no** `query × page`, `country` or `device`. Lead ranking exists for pages (`top_dropped_organic_pages` by `delta_leads_wk`), not for queries | `pull_sources.py:451-512`, `metrics.py:1823-1832` |
| V13 | `ga4_ai_referrals.json` = `yearMonth × sessionSource → sessions` only (no key events, landing page or week); AI-sourced Monday leads fall into `Other` in `classify_wf_channel` | `pull_sources.py:600-612`, `metrics.py:167-196` |
| V14 | **Live bug:** `PIN_CORE_RE` expects `PIN-XXXX-PBS`, Monday "Reference ID" holds the bare code (`H63X7YQK`): pre-backfill Nov Telegram matched by join `0/109` (bare code: `69`). A Telegram fallback rule (current month only) hides it; the PIN check reads only the latest 15 messages and only the last 45 days, so baseline months are never PIN-checked | `metrics.py:78, 686-875`, `pull_sources.py:221-240`, replay of `runs/20261201T083207Z` |
| V15 | **Live bug:** `_count_rows` ignores the `google` key, so GSC truncation is never recorded: 8/8 monthly query exports at the 2,000-row cap, 11/13 weekly page exports at 1,000; 1,299/2,000 Aug queries land in "Disappeared". Status "OK" is inherited on `--reuse-raw` | `pull_sources.py:92-105`, raw row counts |
| V16 | **Live bug:** weekly GSC sums ignore missing days: `gsc_daily` pulled 30 Nov 03:35 UTC ends 27 Nov, W48 has 5 of 7 days, clicks `-58.0%` raw vs about `-41%` per day (position 8.5 → 13.8 is real) | `gsc_daily.json`, `metrics.py` inflection |
| V17 | **Live bug:** reconciliation counts Respond.io contacts for the whole calendar month but Monday only to `--end`; Monday items are logged up to 1 day late (30 Nov contacts dated 30 Nov / 1 Dec in Monday) | `reconcile_respond_io`, replay |
| V18 | Monday holds **160** `Backlog` items; `backfill_receipt_20261201.csv` lists **156** (missing `13682086050`, `13682077834`, `13682057192`, `13682031577`) | live Monday pull 2026-12-02 |
| V19 | Respond.io custom field `telegram` = `@username`: filled for 98.2% of Oct and 92.7% of Nov Telegram contacts, ≈0% Aug–Sep. 62/101 Nov Monday Telegram items carry `@handle`; 3 duplicate handles in 296. Backfilled WhatsApp items carry the phone in the item name; backfilled Telegram items are named without `@handle` | `respond_io.json`, `monday_api.json` |
| V20 | Post-backfill keyed match, 1–29 Nov (§2.8 order): **307/313** matched (WhatsApp 206/208, Telegram 101/105); 6 unmatched, all without PIN (+0.9% on 162.4 leads/wk) | replay of `runs/20261202T054030Z` |
| V21 | Spec D has never run: 0 of 7 run folders hold `adversarial_review.json`; `--draft` writes into `MD/`; the stamp check accepts plain text containing the sha and "PASS" | `run_audit.py:41-55, 198-218`, `runs/` |
| V22 | Pulled but never read: `ga4_monthly_commercial`, `ga4_daily_commercial`, `ga4_monthly_countries`, `gsc_pages_monthly`; `shapley_split` unused. `is_staff` misses `fralenuvole`. Monday relabelled Jul → Aug (Other/Manual 67.5 → 21.0/wk, WhatsApp + Telegram 20.8 → 66.8/wk) with no detector | `grep`, replay |

**Confirmed by Francesco (2026-12-02):** (D1) the headline uses reconciled all-leads (`all_*` waterfalls + unmatched Respond.io contacts) — amended by D10; (D2) backfilled `Backlog` items carry the original lead date in `Date`; (D3) cache flushes are **ruled out** as a direct cause of low-lead days (his check of recent days) — no flush join is built; (D4) `gads_bank_search_terms.json` is replaced by the general `gads_search_terms.json`.
**Confirmed by Francesco (2026-12-02, audit):** (D5) failure window `2026-10-23 → 2026-11-30`; (D6) Monday stores PINs as the bare 8-char code, no `PIN-` prefix; (D7) Monday cannot hold the Respond.io contact id; (D8) Telegram is matched on the `@username` in Monday item names; (D9) `google/cpc` traffic with no campaign or spend is labelled "Mis-tagged", not "Spoofed"; (D10) approved: reference baseline (§5.6) instead of best-month comparisons; PIN cache + full message history (§2.8); wording "not logged in Monday" with PIN / no-PIN shown as source only; interpretation stays as §3–4 with engine validators reused in C11 (§4.4); GSC paging (§2.8); Test A Direct row → `HYPOTHESIS`; §7.1 Monday fixture post-backfill. D1 amended: unmatched Respond.io contacts are added to the headline only with the §2.8 keyed match and only when baseline and current months are matched the same way; otherwise they are shown as an upper bound.

**Assumed, not verified:** (A4) RUM is only available as a weekly report, not daily; (A5) Monday stores WhatsApp phones with a consistent country prefix (needed for phone-prefix country in §6 Layer 5); (A6) the frozen run `20261130T033508Z` raw window covers Jul–Nov, so stress test B can be cut from it with `--end 2026-09-30`; (A7) what the search-console MCP tool `genai_query_insights` returns.

---

## 1. Principle & Architecture

Code decides **where** the drop or opportunity is; the LLM only explains **why** for an already-located slice; the gate checks the explanation, its evidence and its wording mechanically.

```
Stage 1 (deterministic)   pull_sources.py -> metrics.py -> scripts/probes/* (+ incidents.json)
                          out: raw/*, metrics.json, findings.json (pre-filled), must_explain[]
Stage 2 (bounded LLM)     only if must_explain[] non-empty; max 3 queries/item; receipts logged
                          out: findings.json (updated), receipts/*
Stage 3 (gate & publish)  audit_gate.py C1–C11 -> Spec D (fresh subagent) -> render_report.py
                          out: adversarial_review.json, Brief (1/1 A4) + Full Report (MD + PDF)
```

Invariants carried from v2 (Appendix A): rates `/wk`; never bundle `WA + TG` or `google/cpc + yandex/cpc`; never average a falling month into a baseline; every reconciliation sums to `100.0% ± 0.5%` of **the headline denominator**.

---

## 2. Stage 1 — Deterministic

### 2.1 `pull_sources.py` changes
1. **Google Search Status** → `raw/google_search_status.json`: store the array as fetched; parser filters `service_name == "Ranking"`, treats missing `end` as `ongoing: true` (not an error). Offline → `{"available": false, "incidents": []}` + `SOURCE_STATUS: MISSING`, non-blocking.
2. **Paid campaign × country** → `raw/ga4_paid_campaign_country.json`: same two-query pattern as `ga4_paid_landing` (V9), dimensions `yearMonth × sessionSourceMedium × sessionCampaignName × country`, sessions query (`sessions`, `engagedSessions`) and events query (`+ eventName` ∈ `FRL_submit_conversions`, `FRL_click_whatsapp`, `FRL_click_telegram` → `eventCount`, `totalUsers`). Paid mediums only, `limit 25000`, truncation recorded. WA / TG / Webform stay separate.
3. **Google Ads budgets:** add `campaign_budget.amount_micros` to the `gads_daily.json` query (IS fields already present, V1).
4. **Generic search terms** → replace `gads_bank_search_terms.json` with `raw/gads_search_terms.json`: `search_term_view` per campaign for both comparison periods, ordered by `metrics.conversions DESC`, every clicked term (`limit 10,000` per month; `TRUNCATED` only if a month reaches it), no ad-group name filter. Remove the bank-specific query. Report search-term coverage per month (visible clicks / cost / conversions ÷ campaign totals from `gads_daily.json`) wherever search terms are used: Google hides low-volume terms, so coverage < 100% is a completeness figure, never a truncation. *(Amended 2026-12-02: was `limit 500`, which cut the zero-conversion tail — 7–17% of clicks, the waste the negatives screen needs — unevenly by month.)*
5. `pull_sources.py` only ingests. All cross-file comparison logic lives in `metrics.py` / probes.

### 2.2 Yandex export loader fix (`metrics.py::load_yandex_xlsx`) — fixes V3/V4
- Keep every file's value per `(day, campaign_id, file)`; never overwrite.
- Key by campaign **ID**; resolve name-only files via a name→ID map built from the other files; unresolved names flagged `UNRESOLVED_CAMPAIGN_KEY`.
- On overlapping `(day, campaign)`: if clicks agree within `±5%` but conversions are `0` in one file and `>0` in another → keep the non-zero value, emit `EXPORT_ARTIFACT{file, campaign, dates, metric:"conv"}`.
- `dark_campaigns` is computed only from files that **contain** the campaign in the recent window. A campaign absent from the newest file is `MISSING_FROM_EXPORT`, not dark.
- Second source for Yandex activity and conversions: GA4 `yandex/cpc` sessions and FRL events by `sessionCampaignName` from 2.1.2.

### 2.3 `config/incidents.json` — two incident types, date-bounded, non-muting
```json
{
  "incidents": [
    {"id": "INC-2026-10-23-INTEGRATELY-EMPTY-PIN", "type": "crm_backfill",
     "start_date": "2026-10-23", "resolved_date": "2026-12-01",
     "monday_tag": {"column": "Channel of Aquisition", "value": "Backlog"},
     "summary": "Integrately empty-PIN overwrite; 160 Respond.io leads backfilled.",
     "certainty": "FACT", "evidence": "backfill_receipt_20261201.csv"},
    {"id": "KNOWN-RU-THROTTLING", "type": "known_issue",
     "start_date": "2026-01-01", "resolved_date": null,
     "slice": {"source": "rum", "segment": "RU", "metric": "unfinished_load_pct"},
     "baseline_value": 46.3, "requeue_if": {"worsens_by_pp": 5.0},
     "certainty": "FACT", "evidence": "Website Analysis RUM 23–29 Nov"}
  ]
}
```
- **Dual lens** (`metrics.py`): `raw_live` excludes `Backlog` rows; `reconciled` includes them at their original `Date` (A1). Both lenses computed every run.
- **Non-muting:** `crm_backfill` annotates only `[start_date, resolved_date]`; anything after `resolved_date` fires at full severity. `known_issue` annotates its slice (rendered under *Ruled Out and Also Noted*) and is kept out of `must_explain[]` unless `requeue_if` triggers.

### 2.4 Probes (`scripts/probes/`) — pure modules returning `Finding` objects

| Module | Trigger | Check | Falsification / tier rule |
|---|---|---|---|
| `crm_sync.py` | `wa_gap_pct > 15%` or `tg_gap_pct > 15%`, evaluated separately | PIN vs. no-PIN split of unmatched Respond.io contacts; unchecked `>45d` separate; clobbered/duplicate Monday rows | `FACT` (no-PIN sync failure) only if `with_pin_match_rate ≥ 85%` and `no_pin_match_rate < 25%`; else `HYPOTHESIS`. Cause = `HYPOTHESIS` unless in `incidents.json` |
| `seo_inflection.py` | GSC 2–3 wk clicks `< -20%` or AvgPos `> +2.0` | Overlay Ranking incidents; Wave 1 / Wave 2 split; `2×2` YMYL × EN/RU (`n ≥ 5` pages, `≥ 20` base clicks); Brand vs. Non-Brand; URLs ranked by Monday organic webform leads lost/wk (GSC `delta_clicks` tie-break, small-n tagged) | Pre-rollout GSC **clicks** stable `±10%` over `W-7..W-1`. If the inflection window touches **two** Ranking incidents (e.g. Nov core + Dec core from Nov 24) → attribution `HYPOTHESIS`, timing match stays `FACT` |
| `paid_search.py` | `google/cpc` or `yandex/cpc` drop `> 15%`, separately | Per-campaign weekly trend; geo cliff per campaign from `ga4_paid_campaign_country` (countries jointly holding `≥ 50%` of base **conversions** each drop `> 80%` while core countries grow); spoofed-CPC (`€0` spend); `EXPORT_ARTIFACT` / `MISSING_FROM_EXPORT` from 2.2 | `dark_campaign` / `zero_value` claims need GA4 + export agreement (C11d) |
| `search_terms.py` | Any Google Ads campaign or landing page with conv drop `≥ 3/wk` or `≥ 15%` on `≥ 20` base conv | Concentration of the conversion delta by search term; same-URL CVR in unaffected geos | If one term drives `> 50%` of the delta and other geos held CVR on the same URL → `FACT` (not a landing-page bug) + negative/navigational-term action |
| `demand.py` | Always on | Per-campaign eligible searches (`imp / IS`); continuous-core weekly `W-12..W0`; GSC 4-bucket partition + binomial sign test; Trends clipping | Aggregate-masking flag when one campaign `> +50%` while core `< -20%`. Demand share = `ESTIMATE` |
| `opportunities.py` | Always on | 5 screens (2.6) | Thresholds below |
| `contribution_tree.py` | Always on | **New-pattern detector** (2.5) | Min-n per node |
| `daily_pattern.py` | Always on | Weekday test + daily joins (2.5) | Min-n per weekday |

Every `Finding`: `id, kind, channel, slice{}, claim_type, tier, status, drill_depth, claim, evidence[], impact_wk, impact_unit ("leads/wk"), contributes_to[] (waterfall row names), run_status`.
- `kind` ∈ `drop | gain | opportunity | change | risk | ruled_out | residual` (§5).
- `tier` ∈ `FACT | HYPOTHESIS | ESTIMATE | SIGNAL` (`SIGNAL` = short-window early warning, §5.4).
- `claim_type` ∈ `outage | dark_campaign | zero_value | geo_cliff | search_term | budget_cap | rank_cvr_constraint | algorithm_timing | sync_gap | demand | visibility | ctr_shift | tracking_integrity | capture_gap | ai_shift | brand_shift | quick_win | conversion_leak | weekday_pattern | other`.
- `run_status` ∈ `new | persisting | worsened | resolved` (§5.3).

### 2.5 New-pattern detection (closes the gap in both source specs)
**`contribution_tree.py` — deterministic "where":**
- Root = headline waterfall delta (same object as the headline, see 2.7). The tree is **symmetric**: it ranks children by `|delta|`, so gains surface exactly like drops (§5.1).
- Split dimensions, in order: `channel → language → device → country → landing_page`; `campaign` under paid channels.
- At each node, split the parent's `/wk` delta across children; descend only into children with `|delta| ≥ max(3.0/wk, 15% of parent delta)` and base `n ≥ 20`; max depth 3.
- Output ranked leaves `{path, base_wk, curr_wk, delta_wk, share_of_root_pct, covered_by_finding_id|null}`. Uncovered leaves feed `must_explain[]` with the exact slice, so Stage 2 never searches from channel level.

**`daily_pattern.py` — owner Q1 (abnormally low weekdays):**
- Upgrade the existing counter (V8): per weekday, mean leads/day for the last 8 weeks vs. the prior 8 weeks, Poisson z-test; flag `|z| ≥ 2.5` with `≥ 20` base leads → `FACT` (pattern) `weekday_pattern`.
- Each low day (`< 10`) is classed `traffic_low` (GA4 sessions `< -15%` vs. same weekday's 8-week mean) or `traffic_normal`; only `traffic_normal` low days feed the contribution tree as a funnel-capture question.
- Cache flushes are **not** joined (D3); rendered under *Ruled Out* as "cache flushes — not a direct cause (owner check, Dec 2026)".

### 2.6 Opportunity screens (`opportunities[]`, all in est. leads/wk)

| ID | Rule | Change vs. leads-driven |
|---|---|---|
| `OPP_CAPPED_WINNER` | `budget_lost_is ≥ 15%` and `CPA ≤ 1.2×` account avg | Adds `idle_funding_sources[]` = campaigns spending `< 40%` of `amount_micros` cap |
| `OPP_RANK_CVR_CONSTRAINED` | `budget_lost_is < 5%`, `rank_lost_is ≥ 25%`, CVR `< 0.6×` peer | From skill-driven Guard D; action = **do not raise budget**; fix terms / landing page |
| `OPP_RISING_DEMAND` | Eligible searches or GSC imp `≥ +25%` and (`rank_lost_is > 35%` or CVR `< 0.6×` peer) | Unchanged |
| `OPP_SPEND_BLEED` | Spend `≥ 3×` account CPA in window with `0` conv, or CPA `> 2×` avg with `≥ 3` conv | Idle caps removed (unspent budget costs nothing); `€20/mo` floor replaced |
| `OPP_CONVERSION_LEAK` | Segment `≥ 100` sess/mo, expected conv `≥ 5`, one-sided binomial `p < 0.05` below peer CVR; or RUM unfinished `> 10%` not covered by a `known_issue` | Ratio test replaced by binomial |
| `OPP_ORGANIC_STRIKING` | Commercial page avg pos `4.0–15.0`, `≥ 200` imp/wk | **Suppressed** while `seo_inflection` fires or a Ranking incident overlaps the last 4 weeks; upside = `ESTIMATE` from a CTR curve in `config/methods.json` |

### 2.7 `explained_share_pct` & `must_explain[]`
- **Denominator = the headline waterfall** (`metrics.json["headline"]["denominator_ref"]`, e.g. `all_peak_to_curr` + reconciled Respond.io per A2). Webforms-only waterfalls stay as attribution benchmarks, never as the explained-share denominator.
- A negative waterfall row counts as explained when a finding with `status ∈ {verified, needs_ui_check}` and `drill_depth ≥ campaign_or_page_group` lists it in `contributes_to[]` (any tier). Demand is attached to rows as a contributing cause, never added as its own row, so nothing is counted twice.
- `explained_share_pct` = explained gross negative delta ÷ total gross negative delta.
- `must_explain[]`: max **5 drops** (uncovered contribution-tree leaves, ranked by `|delta_wk|`), max **3 opportunities** (by est. leads/wk), plus `RESIDUAL-01` if `explained_share_pct < 85%`. Empty queue → Stage 2 skipped.

### 2.8 Reconciliation & data completeness (audit 2026-12-02)

| # | Criterion | Proven by |
|---|---|---|
| AU1 | Match order per Respond.io contact: PIN (bare code in "Reference ID") → phone (Phone column or digits in the item name; WhatsApp) → `@username` (Respond.io field `telegram`, lowercase, no "@") vs `@handle` in the Monday item name (Telegram) → backfill receipt (incident window only) → exact full name (≥ 2 words) within ±1 day, single candidate. No other name match | unit test per key; frozen run 1–29 Nov: 307/313 matched (PIN 174, phone 98, `@username` 2, receipt 32, name + date 1) |
| AU2 | Telegram fallback rule deleted; baseline and current months use one matching rule | unit test: equal inputs give equal gap % |
| AU3 | PIN check cached per Respond.io contact id (a PIN never changes); full message history read, not the latest 15 | unit test with a 20-message fixture |
| AU4 | A GSC week with missing days (lag ≥ 3 days) is excluded or normalised per day in every weekly series, inflection and YMYL included; the report says which | unit test; frozen run W48 (5 of 7 days) |
| AU5 | GSC export at its row limit under the `google` key → `TRUNCATED`; `rowLimit` 25,000 + `data-engine/paginators.split` when still capped; `TRUNCATED` only if incomplete after that; status survives `--reuse-raw`; query views report coverage % (C11k); "Disappeared" requires a base-impressions floor | unit test; frozen run: 8 query months at 2,000 rows |
| AU6 | Respond.io contacts counted only up to `--end`; Monday read to `--end` + 2 days | unit test on a boundary fixture |
| AU7 | `is_staff` excludes `fralenuvole` names and emails | unit test |
| AU8 | Incident scope from Monday's `Backlog` tag; the receipt is used only as a mapping where present | frozen run: 160 `Backlog` rows in the `reconciled` lens |
| AU9 | Respond.io comparison never adds leads unless D1 conditions hold (keyed match, baseline and current matched the same way); otherwise unmatched contacts render as an upper bound. Wording: "not logged in Monday" | unit test: asymmetric coverage → no top-up |
| AU15 | Every raw file pulled is read, or its pull is removed; `shapley_split` deleted (LMDI §6.1 replaces it) | test: pulled file set ⊆ read file set |

---

## 3. Stage 2 — Bounded Drill-Down (LLM)

- Ladder from the slice the tree already found: `campaign_or_page_group → landing_page × geo/device → leaf_mechanism` (`search_term_view`, `conversion_action_name`, `export_overlap`, `rum_error`, `core_update_timing`, `crm_id_match`, `cache_purge_timing`).
- **Max 3 live/local queries per item.** Leaf behind a locked UI → `status: needs_ui_check`, `tier: HYPOTHESIS`, `ui_check_required` names platform, campaign ID and screen.
- **Receipts:** every query writes `runs/<ts>/receipts/<finding_id>-<n>.json` = `{tool, args, ran_at, row_count, truncated, saved_path, sha256}`; `saved_path` holds the raw response.
- `findings.json`: pre-filled by Stage 1, locked to `metrics_sha256`; Stage 2 edits only `must_explain` items. Added fields: `sources_checked[]`, `receipts[]`, `second_source_verified`, `disproved_hypotheses[]`, `ui_check_required`, `action`.
- **Promote-on-discovery:** a Stage-2 mechanism becomes a `scripts/probes/*.py` module only when confirmed in 2 separate runs or shown to generalise beyond this site; every promotion ships with a golden fixture. Single-site quirks go to `incidents.json` or nowhere.

---

## 4. Stage 3 — Gate, Review, Render

### 4.1 Rendering (`render_report.py`)
- Remove the hardcoded causal prose (V5). All cause/action text is built from `findings.json`.
- The qualifier is **written from the tier**: `HYPOTHESIS` → "to verify" / "points to"; `ESTIMATE` → "~" / range / "at risk". The LLM never writes the qualifier.
- Emit `runs/<ts>/render_map.json` = `{finding_id: {file, line_start, line_end}}` for Brief and Full Report (no markers inside the MD, so the `report-export` strict rules are unaffected).
- Brief: top causes + top 1–2 opportunities folded into *Actions by Priority* / *Ruled Out and Also Noted*; `1 / 1` A4 checked with `pdfinfo` in a temp dir before publishing to `PDF/`.
- Full Report adds: *Verified Leaf Causes & Disproved Hypotheses*, *Opportunities & Budget Headroom*, *Incident Overlay*, *Open Questions (On-Demand Checks)*.

### 4.2 Gate `C11` (`audit_gate.py`) — warns on `--draft`, fails non-zero on publish; `--findings` required iff `must_explain` non-empty

| Rule | Check |
|---|---|
| **C11a** Hash lock | `findings.json.metrics_sha256 == metrics.json.metrics_sha256` |
| **C11b** Queue coverage | Every `must_explain` id is in `findings.json` |
| **C11c** Leaf depth | No `drill_depth == "channel"` unless `needs_ui_check` with non-empty `ui_check_required` |
| **C11d** Second source | `claim_type ∈ {outage, dark_campaign, zero_value}` with `tier == FACT` requires `≥ 2` `sources_checked`, `second_source_verified`, every source mapping to a non-`MISSING` `raw/` file or a receipt whose `sha256` matches its `saved_path` |
| **C11e** Prose boundary | For each `render_map` span: `HYPOTHESIS` span contains a tier qualifier; `ESTIMATE` span contains an approximation marker and no bare "lost" (P7) |
| **C11f** Open questions | `explained_share_pct < 85%` or `open_questions[]` non-empty → Full Report renders *Open Questions (On-Demand Checks)* |
| **C11g** Inclusion & page lock | Every verified drop/opportunity rendered in the Full Report; top causes in Brief; Brief `1 / 1` A4 |
| **C11h** Denominator identity | `explained_share_pct` and every cause share use `headline.denominator_ref` (extends C7) |
| **C11i** Export-artifact consistency | If `EXPORT_ARTIFACT` or `MISSING_FROM_EXPORT` exists for a campaign, no span may state it "went inactive" / "logs 0 conversions" / "tracking broken" unless a `FACT` finding with that `claim_type` passes C11d |
| **C11j** Signal boundary | A `SIGNAL` finding renders only under *Early Signals* with the label "early signal"; never in *Main Causes* or the headline |
| **C11k** Query-table honesty | Every GSC query table states coverage %, window and timezone; brand and `third_party_navigational` absent from Views 2 and 4 (§6.2, Layer 2 query views) |
| **C11l** Funnel identity | Each LMDI bridge (§6.1) sums to `100.0% ± 0.5%` of its segment delta; `Landing`/`Capture` shifts `> 15%` are rendered as `tracking_integrity` / `capture_gap`, never as SEO causes |

### 4.3 Spec D (hardened, `SKILL.md`)
- Fresh `research` subagent, zero prior context, inputs: `metrics.json`, `findings.json`, `source_status.json`, `receipts/`, draft MD.
- Rejects: v2 accounting faults (C1–C10 list); stops at channel/campaign when a deeper slice was available (checked against `contribution_tree` leaves and raw files present); single-source outage / dark-campaign / zero-value `FACT`s; Ranking-attribution claims that ignore an overlapping or ongoing incident.
- Writes `adversarial_review.json` stamped with **both** `metrics_sha256` and `findings_sha256`; `run_audit.py` verifies both (extends `_verify_adversarial_stamp`).

### 4.4 Publishing integrity (audit 2026-12-02)

| # | Criterion | Proven by |
|---|---|---|
| AU12 | `--draft` writes only inside `runs/<ts>/`; `MD/` and `PDF/` are written only by a verified final run | unit test on output paths |
| AU13 | The review stamp must be JSON; the plain-text sha + "PASS" fallback is deleted | unit test: plain text refused |
| AU14 | MD and PDF footers carry the run id and short `metrics_sha256`; "Mis-tagged" replaces "Spoofed" in labels, glossary and anomaly titles | final-run footer check; unit test on rendered text |

- C11 reuses report-engine validators where they fit (figure tracing as in `data-engine/number_check.py`, verdict-word refusal) instead of a second interpretation contract (D10).

---

## 5. Trend Mode — Drops, Gains, Opportunities, Changes, Risks

The skill tracks trends every run; the drop investigation is one case of it, not the only output.

### 5.1 Symmetric detection
- `contribution_tree.py` ranks by `|delta_wk|`; positive leaves become `kind: gain`, negative leaves `kind: drop`. Same min-n and depth rules (§2.5).
- Expected gains on the November data: Telegram contacts `28 → 115`, Google Ads `+12–19%` vs. Aug, brand clicks `+19%`, `work permit | ru` eligible searches `+123.7%`.

### 5.2 Finding kinds
| Kind | Meaning | Source |
|---|---|---|
| `drop` / `gain` | Measured lead change in a segment | Contribution tree + probes |
| `opportunity` | Upside not yet captured | §2.6 screens, §6.2 Views 2 and 4 |
| `change` | Structural event, no lead effect measured yet | `gads_changes.json`, new/removed GA4 events, campaign leaving an export, new Ranking incident, new/removed pages in GSC |
| `risk` | Not yet a loss, but likely to become one | Ongoing Ranking incident, IS cap about to bind (`budget_lost_is` rising 2 weeks running), `known_issue` near its `requeue_if` |
| `ruled_out` | Tested and rejected | Probes' falsification results + owner checks (D3) |

### 5.3 Two windows, run-over-run status
- **Trend window (every run):** last 4 full ISO weeks vs. prior 8 weeks, `/wk`.
- **Investigation window (only when the headline falls `> 10%`):** current month vs the pinned reference period (§5.6); peak and normal months appear only as table columns. A growth or flat month never opens a drop investigation.
- **Run-over-run:** each finding is matched to the previous run's `findings.json` by `(claim_type, slice)` and labelled `new | persisting | worsened | resolved`. Replaces v2 `run_delta`.

### 5.4 Short window (1–2 full ISO weeks) — `SIGNAL` tier
- Compare 1 or 2 full ISO weeks against the **prior 4-week mean** (never against the single prior week).
- Full ISO weeks only (Mon–Sun); window ends `≥ 3` days ago for GSC, `≥ 2` days for GA4.
- Noise bands (2σ, Poisson), stored in `config/defaults.json` and recomputed from the live means each run:

| Series (~/wk) | 1 wk vs. prior 4 wk | 2 wk vs. prior 4 wk |
|---|---|---|
| All leads (~160) | `±17.7%` | `±13.7%` |
| Webforms (~60) | `±28.9%` | `±22.4%` |
| Single channel (~20) | `±50.0%` | `±38.7%` |

- A move outside the band → `tier: SIGNAL`. Promoted to `FACT` when it repeats in 2 consecutive weeks or reaches `p < 0.01` in one week.
- **EWMA control chart** (`λ = 0.3`, `±3σ` limits) per headline series and per channel, to catch slow drifts no single week shows.

### 5.5 Brief layout by data
- Drop month (headline `< -10%`): causes first, as today.
- Flat or growth month: gains and opportunities first; drops listed after.
- Same gates, same `1 / 1` A4 limit.

### 5.6 Reference baseline (audit 2026-12-02)

- A best month among a few noisy months is biased upward, so comparing against it reports a return from a spike as a drop; a rolling median absorbs a lasting decline within about three months. The reference is therefore a **pinned period** in `config/defaults.json` (now Mar–Aug 2026), changed only on purpose.
- Noise band from the reference period's weekly spread; month vs reference tested with `report-engine/analytics.exact_two_poisson_tail`. Webform tracking starts Mar 2026; per-category references start Aug 2026 (Monday relabel, V22).

| Series (/wk) | Mar–Aug mean | Sep | Oct | Nov | Nov vs reference |
|---|---:|---:|---:|---:|---:|
| All leads | 180.6 | 204.2 | 177.7 | 162.4 | -10.1% |
| Webforms | 89.6 | 129.7 | 117.2 | 88.6 | -1.2% |
| Non-webform | 91.0 | 74.5 | 60.5 | 73.9 | -18.9% |

| # | Criterion | Proven by |
|---|---|---|
| AU10 | A share shift above a set threshold between adjacent months in a Monday category emits a `change` finding and blocks cross-period comparison of that category | unit test; frozen run flags Jul → Aug |
| AU11 | Headline and investigation window use the pinned reference with its noise band | unit test on synthetic Poisson months: no flag inside the band; frozen run reproduces the table above |

---

## 6. Organic Funnel (Deep Layer)

### 6.1 Funnel identity and exact decomposition
Per segment (language × page group, optionally × country) and **per lead type** (Webform, WA, TG):

```
organic leads = Demand × Visibility × CTR × Landing × Action × Capture
  Demand     = eligible searches (Layer 1 index)
  Visibility = GSC impressions ÷ Demand
  CTR        = GSC clicks ÷ impressions
  Landing    = GA4 organic sessions ÷ GSC clicks
  Action     = GA4 key-event unique users ÷ sessions
  Capture    = CRM leads ÷ key-event unique users
```
- Change is split across the six factors with **LMDI** (log-mean index decomposition): factor shares sum exactly to the segment delta, so each bridge satisfies C7 / C11l.
- `Landing` and `Capture` are integrity checks: a `> 15%` shift is `tracking_integrity` (consent, bots, tagging) or `capture_gap` (CRM sync), never an SEO cause.
- Demand index for the identity = the Layer-1 median (an `ESTIMATE`), so the `Demand` and `Visibility` shares are `ESTIMATE`; `CTR`, `Landing`, `Action`, `Capture` shares are `FACT`.

### 6.2 Layers

**Layer 1 — External demand (triangulated)**
- Three indices on the same ISO weeks: (a) Google Ads eligible searches (`imp ÷ IS`), continuous-core campaigns only; (b) GSC impressions of stable-rank queries (`|Δpos| ≤ 1`, `pos ≤ 10`); (c) Google Trends (clipping check).
- Mapped to language × topic via `config/topic_map.json` (campaign → topic, query class → topic).
- Direction = `FACT` when `≥ 2` of 3 agree in sign beyond `±10%` and none contradicts; size = `ESTIMATE` (median).
- Divergence flag: stable-rank GSC impressions down while Ads eligible flat → `visibility` / SERP-layout question, not demand.

**Layer 2 — SEO performance by landing page, language, country**
- New pulls (paginated past `rowLimit`, truncation recorded): `gsc_query_page_monthly.json`, `gsc_query_page_weekly.json` (`query × page`), `gsc_page_country_monthly.json`, `gsc_page_device_monthly.json`.
- Every query-level result states **coverage** = query clicks ÷ total clicks (GSC hides anonymised queries).
- Methods: position-bucket mix shift (Top 3 / 4–10 / 11–20 / 20+); **CTR residual at constant position** vs. the page group's baseline CTR curve; contribution tree on clicks; inflection vs. Ranking incidents (§2.4).
- Grouping via `config/page_groups.json` (service / blog / home × YMYL × topic; language from path).

**Layer 2 — GSC query views (four sorts over one query × page table)**
- **Grain:** query clusters = normalised query (lowercase, Latin/Cyrillic transliteration, stop words removed) mapped via `query_taxonomy.json` to service × geo × language. Cluster base clicks `≥ 20`, or impressions `≥ 200/wk` for opportunity views.
- **Page lead rate:** Monday organic leads ÷ GSC clicks over the baseline; pages with `< 20` leads use their page group's rate (shrinkage). All lead figures are `ESTIMATE`, shown with "~".
- **CTR curve:** fitted on the site's own baseline per page group × language, positions bucketed by 1.0.
- **Excluded from Views 2 and 4:** `brand`, `third_party_navigational`.

| View | Score (sort desc.) | Filter |
|---|---|---|
| **1. Lead impact** | `Δclicks/wk × page lead rate`, signed; losers and gainers listed separately | All classes |
| **2. Highest opportunity** | `imp/wk × (CTR_curve(top 3) − CTR_actual) × page lead rate` | Non-brand, `pos ≤ 20` |
| **3. Commercial** | `imp/wk × page lead rate` (demand value) + `% change` of imp, pos, CTR, est. leads | `commercial_service`, `commercial_geo` |
| **4. Quick wins** | View-2 upside ÷ effort weight | Subtypes below |

Quick-win subtypes (effort weight):
1. **Snippet fix (1):** `pos ≤ 5` and CTR `< 0.7×` curve at current position.
2. **Cannibalisation fix (2):** `≥ 2` site pages each with `≥ 20%` of a cluster's impressions, best `pos 4–15`.
3. **Striking distance (3):** `pos 4.0–15.0`, imp `≥ 200/wk` (`≥ 50/wk` commercial), position σ `≤ 1.5` over the last 4 weeks; lower effort if the same page ranks top 3 for another query in the cluster.
- Subtypes 2–3 are **suppressed** while `seo_inflection` fires or a Ranking incident overlaps the last 4 weeks (currently: December 2026 core update, ongoing since Nov 24) — the view then shows snippet fixes plus the suppression note.
- YMYL pages awaiting content fixes are flagged as content work, not quick wins.
- A query already listed as a View-1 loser is not repeated in View 4; it is tagged "recovering" in View 1.
- **Calibration:** every View-2/View-4 estimate is stored in `findings.json`; after 4–8 weeks the run-over-run step measures realised clicks/leads and reports hit rate per subtype, re-fitting the CTR curve and effort weights.
- **Columns (all views):** est. leads/wk (first, highest first), query cluster, page, pos, CTR, `% change`, imp/wk. Full Report: top 15 per view. Brief: top 3 View-1 losers + top 3 quick wins, folded into Actions.

**Layer 3 — Brand vs. commercial query trends**
- `config/query_taxonomy.json`: ordered regex rules (Latin + Cyrillic + typos) with a labelled test fixture. Classes: `brand`, `commercial_service`, `commercial_geo`, `informational`, `third_party_navigational`, `unclassified`.
- Gate: `unclassified ≤ 15%` of clicks, else WARN.
- Per class: imp, clicks, CTR, pos, est. leads.
- Deterministic reading: brand ↓ + non-brand flat → offline demand / reputation (`brand_shift`); brand flat/↑ + non-brand ↓ → discovery loss (November's pattern).

**Layer 4 — AI search estimate and compensation (all `ESTIMATE`)**
- Pull changes (V13): AI referrals by `isoYearIsoWeek × sessionSource × landingPage` with sessions **and** FRL events (unique users), WA/TG/Webform separate. Add an `AI Assistant` channel to `classify_wf_channel` (same source regex as the GA4 filter).
- Three measures: (a) direct AI sessions, key events, leads; (b) **zero-click proxy** = CTR residual at constant position on `informational` minus on `commercial` queries (a widening gap = answers taken in the SERP); (c) **stripped-referrer upper bound** = Direct sessions landing on deep, non-home pages.
- Compensation: ratio = `Δ AI leads/wk ÷ |Δ organic leads/wk|`; page overlap = share of AI landing sessions on pages that lost organic clicks. "AI compensates" requires ratio `> 0` **and** overlap `≥ 30%`; weekly Spearman on first differences (`n ≥ 12`) is supporting evidence only.
- Candidate extra source: `genai_query_insights` (A7) once verified.

**Layer 5 — Organic CTR and conversion by lead type**
- Webform, WA, TG always separate, unique users (C6), cut by page group × language × device × country.
- Rates: CTR (GSC); Action = key-event users ÷ organic sessions; Capture = Monday Webforms ÷ GA4 submit users, tracked WA/TG ÷ GA4 click users.
- Binomial test per rate vs. baseline; RUM unfinished loads as moderator per page group.
- Untracked (no-PIN) WA/TG → separate *Unattributed messenger* line, never allocated to organic.
- WA lead country from phone prefix (A5) as a second country source.

---

## 7. Stress Tests (Acceptance)

### 7.1 One-time data freeze
For window `2026-07-01 → 2026-11-29`, pull once and store under `tests/fixtures/run_20261130/raw/` alongside the copied `runs/20261130T033508Z/raw/` (with `monday_api.json` replaced by the post-backfill pull in `runs/20261202T054030Z/raw/`, 160 `Backlog` items): `ga4_paid_campaign_country.json`, `gads_search_terms.json`, `respond_io.json` snapshot, `gsc_query_page_*.json`, `gsc_page_country_monthly.json`, `gsc_page_device_monthly.json`, extended AI referrals, `google_search_status.json`, the 3 Yandex exports. Fixture is read-only; tests never hit live APIs.

### 7.2 Test A — November replay must reproduce the investigation
`tests/fixtures/expected_findings_20261130.json` (built from `HANDOFF.md` §1) lists findings by `(kind, claim_type, channel)` with tolerance bands on numbers (handoff mixed windows; match identity, not exact values):

| Expected | Kind / tier |
|---|---|
| CRM sync gap: 173 missing (119 WA / 54 TG), no-PIN mechanism, annotated by `INC-2026-10-23` | `drop` / `FACT` |
| Google Organic `~-16.8/wk`; Wave 1 + Wave 2 timing; YMYL `~2×` harder; brand `+19%` | `drop` / `FACT` (timing, ratio); `gain` (brand) |
| Yandex `118620449` geo cliff (AZ `-97.6%`, IR `-99.0%`, KZ `-89.2%`, FR `-95.5%`); Nov 30 CSV = `EXPORT_ARTIFACT`; "inactive" and "tracking broken" in `disproved_hypotheses` | `drop` / `FACT` |
| Demand: sign test 48 down / 18 up, `p < 0.0003`; `work permit \| ru` masking `Georgia RU` | `drop` / `FACT` test, `ESTIMATE` share |
| Direct: conversion drop with flat direct visits (GA4 Direct sessions +2.8%, Direct webforms -28.3%); "downstream" not supported by first-touch attribution | `drop` / `HYPOTHESIS` |
| Keyed reconciliation 1–29 Nov: 307/313 matched, 6 unmatched (all without PIN) | `ruled_out` (sync gap closed after backfill) / `FACT` |
| `/services/bank-account-georgia/`: not a page bug; "bank of georgia" `~70%` of loss (via `gads_search_terms.json` + taxonomy `third_party_navigational`) | `drop` / `FACT` + negatives action |
| `work permit \| en`, `Georgia EN \| new` budget-capped; `work permit \| ru` rank/CVR-constrained (do not raise) | `opportunity` |
| Forms and CTAs working; Landing/Capture stable in the funnel | `ruled_out` |
| RU throttling, edge-cache misses | `risk` / `known_issue` |
| Cache flushes not a direct cause | `ruled_out` (D3) |

**Planned deviations (asserted):** (1) November core update attribution = `HYPOTHESIS` because W48 overlaps the December core update (from Nov 24); timing stays `FACT`. (2) Google Ads `+12–19%` vs. Aug appears as a `gain`. (3) Quick-win subtypes 2–3 suppressed (ongoing Ranking incident).

### 7.3 Test B — Growth window must not invent a drop
Replay `--end 2026-09-30` from the same fixture (A6; leads rose `180 → 196/wk`): zero `drop` findings at `HIGH`/`CRITICAL`, `≥ 1` `gain`, investigation window not opened, Brief led by gains.

---

## 8. Implementation Batches (`~/code/automations`, tests between batches, `check.sh` at the end)

| Batch | Scope | Acceptance gate |
|---|---|---|
| **1 — Data correctness** | §2.8 AU1–AU9, AU15; §2.1 pulls (status feed, campaign × country, `amount_micros`, `gads_search_terms.json`, remove bank file); §2.2 Yandex loader fix; remove V5 prose; §2.3 `incidents.json` + dual lens; §7.1 data freeze | Yandex fixture from the 3 real files: `118620449` **not** dark, Nov 1–12 conversions kept, `EXPORT_ARTIFACT` emitted; status feed offline fallback + ongoing incident with no `end`; non-muting after `resolved_date`; `known_issue` re-queues only on worsening |
| **2 — Probes** | §2.4 probes incl. `search_terms`, `contribution_tree` (symmetric), `daily_pattern`; §2.6 screens; §2.7 explained share + queue | Positive + falsification test per probe (single-CSV `0` conv not `FACT`; WA/TG separate; two-incident overlap → `HYPOTHESIS`; idle cap not a bleed; striking distance suppressed mid-rollout; weekday z-test) |
| **3 — Trend mode + organic funnel** | §5.6 AU10–AU11; §5 kinds, windows, run-over-run, `SIGNAL` + EWMA; §6 new GSC/AI pulls, `AI Assistant` channel, `topic_map.json`, `query_taxonomy.json` (+ labelled fixture), `page_groups.json`, LMDI bridge, Layers 1–5, four query views + calibration store | LMDI sums exactly on synthetic data; taxonomy fixture `≥ 95%` correct and `unclassified ≤ 15%` on fixture; noise bands match §5.4 on synthetic Poisson; query views exclude brand/navigational; demand triangulation rule unit-tested |
| **4 — Stage 2 + gate** | §4.4 AU12–AU14; `findings.json`, receipts, `render_map.json`, render changes (§4.1, §5.5), `run_audit.py --findings`, C11a–l, dual-hash stamp | Fail-closed negative test per C11 sub-rule |
| **5 — Workflow + acceptance** | `SKILL.md` (3 stages, trend mode, ladder, stop rule, Spec D) | **Test A** and **Test B** (§7) pass; frozen-run Brief `1 / 1` A4; `bash check.sh --scope lead-investigation` → `ALL GREEN`. W49 live run = smoke only, flagged as inside the December core update |
| **Later (separate spec)** | AU16 daily reconciliation check with an expected residual (~2% of contacts without PIN or key) instead of zero | — |

---

## 9. Decisions Log
- 2026-12-02 — D1–D4 confirmed (§0). Trend mode, organic funnel, four GSC query views and stress tests A/B approved.
- 2026-12-02 — 2 Dec audit merged: V14–V22, D5–D10, §2.8, §4.4, §5.6; Test A Direct row → `HYPOTHESIS`; §7.1 Monday fixture post-backfill.
- 2026-12-02 — Batch 1 code done, `check.sh --scope lead-investigation` ALL GREEN (41 tests incl. frozen-run replay `tests/fixtures/run_20261130/`, gzipped). Not verified live: GA4 campaign × country, Ads budget + search terms, GSC paging, PIN cache (connectors run only on the owner's machine); those pulls are still missing from the fixture.
- Open before Batch 3: verify A5 (Monday phone prefixes) and A7 (`genai_query_insights` output); verify A6 when building §7.3.
- 2026-12-02 — Batch 1 committed (`848e7ed`, `3959a06`) and live-verified (`runs/20261202T075900Z`): campaign × country, Ads budgets, search terms, PIN cache, GSC at 25k rows (complete, no split). Fixture gained `ga4_paid_campaign_country`, `gads_search_terms`, `gads_daily` with budgets. Open: §2.1.4 `limit 500` puts `google_ads` at `TRUNCATED` every month, so C10 still needs `--allow-partial`.
- 2026-12-02 — §2.1.4 amended (owner): search terms pulled whole (`limit 10,000`/month; 2026 months have 550–611 clicked terms) + per-month coverage (`gads_search_terms_coverage` in `metrics.json`). Top-500 covered only 83–93% of clicks and cost; every converting term was already inside it, so the cap cut only the zero-conversion tail, unevenly by month.

- 2026-12-02 — Batch 2 committed (`83c5aa3`, `c42bf4b`, `a9841d4`). Interpretations taken, owner to confirm: (1) §2.4 seo_inflection "stable ±10%" read as **no pre-existing trend** (mean of W-3..W-1 within ±10% of W-7..W-5): the per-week reading fails the real data on one up-spike (W45 `+15.9%`, drift `+1.2%`); (2) search_terms "other geos held CVR" = other campaigns on the same URL show **no significant fall** (one-sided binomial `p ≥ 0.05`, `≥ 50` sessions each month) — frozen bank case `25.4% → 18.9%`, `n = 95`, `p = 0.089`, so the `FACT` is borderline; (3) search_terms compares the headline base **and** the previous month (the bank case exists only Oct → Nov); (4) Monday rows carry no device/country, so the tree runs channel → campaign (paid) / language → landing page; `base n ≥ 20` kept literal, so a new slice growing from `< 20` never surfaces (Test B risk); (5) striking-distance CTR read from `data-engine/config/ctr-benchmark.json`, not a copy in `config/methods.json`; (6) SEO timing/attribution `impact_wk` = wave 2 − wave 1 (`-1.1/wk`), not the whole Organic row; (7) opportunity upsides are upper bounds (rising demand / capped winner assume all lost impression share recovered at current CVR; conversion leak uses GA4 WA + TG + webform events as a lead proxy). Findings live in `metrics.json` (`findings`, `opportunities`, `must_explain`) until Batch 4 splits `findings.json`.
- 2026-12-02 — Batch 3 committed & live-verified (`e8dd3a6`, `8c3cde2`, `8ca4e09`, `07c6ace`, `1fb1800`, `30994c9`). Owner confirmed split: verdict vs pinned Mar–Aug reference (`180.7/wk`), attribution & probes Aug → Nov (`all_normal_to_curr`). Verified A5 (794/799 WA numbers carry clean E.164 prefixes without `+`) and A7 (`genai_query_insights` returns heuristic query-shape buckets only, no real citation data — not wired into Layer 4). Live audit caught and fixed: `pull_all(only_missing=True)` file list; `ALL:all` LMDI always uses `gsc_daily` (`gsc_monthly`) so shifting `query × page` coverage (33.5% Aug vs 46.9% Nov) never creates a false Landing shift; query-view page lead rates use `max(GSC clicks, GA4 organic sessions)` capped at 0.50 and View 3 uses top-3 CTR.
- 2026-12-02 — Batch 4 committed (`e4be708`, `d9aa72c`, `3a2051d`): `findings.py` (Stage 1 pre-fill + Stage 2 receipts), AU12–AU14 (`--draft` isolated to `runs/<ts>/`, JSON-only dual-hash Spec D stamp, "Mis-tagged" replacing "Spoofed", run-id/hash footers), findings-driven renderer + `render_map.json` + Brief §5.5 layout, and C11a–l fail-closed gate (warns on `--draft`, fails non-zero on publish). Live replay `runs/20261202T115918Z` confirmed C11c must skip series-level statistical findings (`REF-*`, `TREND-*`, `DAILY-*`) that never claim a causal root; fixed in `3a2051d`.
- 2026-12-02 — Batch 5 committed (`d0c30d9`): v3 `SKILL.md`, `expected_findings_20261130.json`, `test_stress_acceptance.py` (Test A, Test B, frozen Brief `1 / 1` A4 strict Typst PDF). Stress tests caught and fixed: keyed-match CRM sync drop now requires `≥ 50%` channel key coverage (prevents Sep 0%-key Telegram false positive in Test B); `render_report.py` strict P1/P5/L2 readability compliance, C9 root-before-downstream ordering in Brief, and run-id + short `metrics_sha256` inside `header.footer` (AU14). `bash check.sh --scope lead-investigation` ALL GREEN across all 11 test suites. All 5 batches complete.
---

## Appendix A — v2 Mistake → Gate Traceability (from the deleted `SPECS.v2.md`)

Why each v2 gate exists; implementation lives in `scripts/metrics.py` and `scripts/audit_gate.py`.

| Session Failure | Root Mechanism | Permanent Deterministic Guard |
|---|---|---|
| Diluted `-34%` to `-17.5%` | Averaged already-falling `Oct` into `Sep` baseline | **Gate C1:** Fails if baseline averages any month down `>10%` MoM |
| Missed `173` missing WA/TG leads (Integrately empty-PIN bug) | Never reconciled Monday against Respond.io; bundled `WA + TG` so TG recovery hid WA cliff | **Spec A5 + B2 + Gate C3:** Pulls Respond.io API; computes WA and TG ratios **separately**; fails if `Respond.io > Monday` by `>15%` without flagging `CRM_SYNC_DROP` |
| Printed Webforms-only shares (`-38.3/wk`) as *"of total drop"* (`-66.6/wk`) | Swapped denominator between headline and channel list | **Gate C7:** Strict single-denominator rule — channel deltas must sum to `100.0% ± 0.5%` of the exact headline denominator |
| Claimed search demand was flat (`-1.0%` Aug→Nov) | Aggregate Ads total hid `+124%` `work permit` masking `-79%` `Georgia RU`; no GSC sign test | **Spec B3:** Per-campaign Ads eligible searches + weekly continuous-core series + unbiased exhaustive GSC partition & binomial sign test |
| Over-corrected to *"75% is demand"* | Looked only at 15 surviving stable-rank queries, ignoring rank-dropped & disappeared queries | **Spec B3:** Mandatory exhaustive 4-bucket GSC partition (`Improved / Stable / Dropped / Disappeared`) |
| Cited `-89%` from `n = 1` page (`9 → 1` clicks) | No minimum sample-size filter | **Gate C8:** Blocks any headline `%` from `<20` baseline clicks/leads or `<5` pages unless flagged `(small n)` |
| Treated raw GA4 `FRL_submit_popup` `-43.4%` as a form collapse | Ignored `eventCount ÷ totalUsers = 1.79` repeat events & `31d vs. 29d` calendar bias | **Gate C6:** Strict `/wk` normalisation on all monthly tables + `eventCount ÷ totalUsers > 1.35` repeat-event flag |
| Misread GA4 `google/cpc` EN CVR drop (`12.5% → 7.0%`) | `777` spoofed Thailand/Georgia `(not set)/(referral)` sessions (`€0` Ads spend) | **Spec B2 + Gate C5:** Reconciles GA4 `google/cpc` against Google Ads clicks/spend; strips `SPOOFED_CPC_JUNK` |
| Defaulted `116` RU Untracked WA/TG leads to `EN` | `_lang` only checked `Page URL` (blank on untracked items) | **Spec B1:** `_lang` falls back to Monday's `Language` column |
| Ranked `Direct & other` at #2 root cause | Direct GA4 sessions were flat (`-0.3%`); downstream catch-all bucket | **Spec B4 + Gate C9:** Auto-tags Direct as `DOWNSTREAM_EFFECT` when GA4 Direct sessions are within `±5%` |
