# Project Progress

> Paths in entries dated before 2026-11-06 may point into `plans/`, a folder retired that day: its
> audits were deleted once actioned and its specs now live in `specs/`. The entries are left as written
> so the record stays accurate.


## Current state

The repo is a shared Agent-Skills toolkit (`.agents/skills/`) plus its non-skill SEO tooling (`seo/`). No service runtimes live here.

### SEO/GEO skills toolkit (`.agents/skills/` + `seo/`)
- 10 core skills in `.agents/skills/`: `website-analysis`, `seo-analysis`, `lead-investigation`, `monday`, `seo-post-optimize`, `ymyl-audit`, `kinsta-ops`, `data-engine`, `report-engine`, `report-export` (plus `ai-check` and `humanize`; 13 legacy `seo-*` skills retired 2026-11-25 into `seo-analysis`; `marketing-analysis` and `web-to-pdf` retired 2026-12-22).
- Capability registry v8 + resolver (rendered cap/site/include blocks, generated Data Sources tables, live/cached schema validation, semantic dimension/metric checks).
- Scripted data layer: `seo/pipeline.py` + `seo/data-plans/` — cache-first pulls, evidence recording, analysis into `computed/`; row limits completed (split/page), temporary failures retried, write guard, fail-closed `requires_servers`.
- Report gate: findings validated against `findings-schema.json` (stdlib Draft-7 subset `seo/report/schema_lite.py`) + cross-field rules; every URL and figure checked against evidence and computed outputs (`number_check.py`); figures from data still cut at the row limit refused.
- Site rules (`seo/config/rules/<domain>.json` + `seo/rules.py`) — classification shared with the SEO sheet; site profiles + status-tagged action history. Profile data filled (`ads_customer_id`, `priority_pages`, `competitors`, `gsc_property`, `ga4_property`); brand rule confirmed by the owner: `пб сервис` and `gecrypto` are not brand terms.
- Analysis modules: GSC (movers, striking distance, low CTR with own-data CTR curve, cannibalization, decay classes, brand/language split, value model, totals, inspection summary), GA4 by the rules (channels, page types, languages, AI share, Search Console vs GA4), crawler (robots per path, sitemaps, link graph, hreflang, canonicals, page facts; robots.txt respected), DataForSEO and Ads helpers, coverage.
- Fixed run folders + shared cache in `~/Documents/seo-reports`; weekly `seo-brief` merges and ranks actions across reports.

## History (newest first)

### 2026-12-24 — Sibling ReportPlugin Remediation & Template Polish (`specs/seo-and-lead-investigation-remediation.md`, Batch 4 of 4)
- **`seo-analysis`:** Wired `F<id>` citation objects and valid IDs from `register_findings` on `SECTION_REGISTRY` (`actions`) + `F\d+\.[a-z_]+` in `seo_contracts.INTERNAL` + `references/seo-analyst.md` (closing the `F1` Catch-22 deadlock); replaced pre-formatted strings / `None -> "—"` in `seo_sections.py` object builders with raw typed numeric/`None` values + `SEO_FIELD_FORMATTERS` + explicit `SeoAnalysisPlugin.facts(ctx)` (and updated `report_values_golden.json` + guarded `seo_renderer.default_interp` for `None` KPIs); added explicit `group_key` + `impact_score` across all 4 watches in `seo_focus.py`; aligned `prose_review_runner.py` / `prose_for_review.py` / `SeoAnalysisPlugin.prose_review_sha` with `report-engine` (`DEFAULT_INSTRUCTIONS`, `filter_label_fragments`, real HTTP/CLI `--probe`, atomic writes, and read-only `seo_register_state.evaluate_and_persist` so Run 1 auto-opened and Run 2+ refreshed `F<id>` findings share bit-for-bit `extract_sha256` with `build_seo_report.py`); wired `previous_ctx` from `reg_state["previous_run"]` (plus `--previous` override and `F<id>` listing in `--placeholders`) in `build_seo_report.py` and computed signed `% change` across all 4 rows in `seo_appendix._render_changes`.
- **`lead-investigation`:** Updated `C11e` `est_re` in `gate_findings.py` to `\bestimated?\b` so `"Estimated: "` passes; updated `_sec_open_questions` in `full_sections.py` to honor `needs_ui_check` items (preferring canonical `ui_check_required`), `min(explained_share_pct)`, and avoid `render_map` collisions (`C11f`); rendered `"n/a"` instead of `"0.0/wk"` in `brief_narrative.build_strip_vm` when Monday is absent under `--allow-partial` (passing `KpiSpec(fmt=...)`); scoped `gate_accounting._strip_glossary` to strip only the `## Glossary` block regardless of `config/layout.json` order; parked the §C multi-site currency/language/GA4-event/benchmark `[Nit]` in `~/code/knowledge/BACKLOG.md`.
- **Contract template & `website-analysis` fold-in:** Removed `require_prose_review = False` from `UptimePlugin` and `NarrativeAuditPlugin` in `report-engine/tests/test_plugin_contract.py` and drove `prose_review.main(["--interp", ..., "--record", ...])` end-to-end; added `"next step"` to `_LABELS` in `website-analysis/scripts/checks/perf_prose_review.py` + regression test in `test_beh_analyst_input.py`.
- **Verification & closeout:** Resolved all 3 blockers and 1 nit from independent fresh-context review (`No blocking issues found.` on re-check), full `bash check.sh` `ALL GREEN` (33 s), and retired `scratch/handoff.md`.

### 2026-12-24 — Website Analysis Golden-Standard Remediation (`specs/website-analysis-golden-remediation.md`, Batch 3 of 4)
- **Statistical, analytical & honesty fixes:** Fixed `_peel_driver_keys` to exempt 1D drivers only (never flattening 2D peel drivers); implemented owner-locked `perf_lead_risk.py` rules (`finished` page-load denominators across site `lead_rate` and all 5 cohort dimensions incl. new `network`/`by_network`; `n >= min_views` & `k == 0` cohorts return `(0, n, "cohort")` / `0` leads-at-risk without falling back to source/site rate) plus honest `04 Anomalies` lead disclosure (`perf_anomalies_section.py`, `section_wiring.py`, `build_checks.py`, `methods.json`); wired `ttfb_n`/`ttfb_values`/`fcp_p75_s` across all 5 dimensions (`rum_slices.py`, `rum.py`); included all cache statuses (`BYPASS`, `EXPIRED`, etc.) in `cache_speed`/`cache_to_form`, matched store multi-day `cache_paths` in `rum_context.py`, and parsed `synthesize_store_baseline` via `parse_cache_log` (excluding `::1` cron BYPASS); removed synthetic FCP/TTFB fabrication in `_waterfall_dict`; fixed RUM `_cwv` (`inp is None` passes), `ZERO_IS_REAL` (added `redirect`/`dns`/`connect`/`tls`/`ttfb`/`page_age`), `view_id` dedup for `started`/`finished`/`vitals`, site-only JS errors in `rum_forms.py`, identified-Chrome `modal_chrome` in `automation_skew`, lossy-day symmetry in `rum_context.py`, UTC day helper `rum_base.utc_day`, and `"abandoned_visitors"` typo in `perf_shifts.py`.
- **Audience/C1, signals, store, ruled-out, API & checks:** Preserved `Addresses` CIDR matching in `perf_coverage.unseen_views` and `perf_depth._audience`/`burst_evidence`; sourced `VISITOR_PAGES.page_requests` from `visitor_pages` and Criterion `C1` from `page_max_total_s`; added cached `org_of` support in `perf_metrics.py` + IPv4/IPv6 Hetzner/OVH/DO/Azure ranges (`curated_ipv4`/`curated_ipv6` preserved by `refresh_datacenter_cidrs.py`); fixed `signals.in_window` stack-trace inheritance + pre-`diagnostics_present` slicing; added `log_store` `.lock` on `record_pull`/`pulls`, bounded/retention-gated clean empty error pulls, and pruned-day exclusion; gated RUM `Ruled Out` items on reliable `RUM Beacon`; adapted `kinsta_api.bot_protection_span` to window length; expanded `golden_checks.py` (unreliable Cache log, 1-decimal `%` across `tiles`/`strip`/`summary`/`cards`/tables + `CAP.used_pct`, all period-comparison `% change` tables).
- **Housekeeping, naming, PSI, Nginx, multi-env/site isolation, perf & governance:** Added `cadence` to `housekeeping` run-grouping, hyphenated env regex, and store `.lock`; fixed weekly `report_name_mismatch` and wired it into `WebsiteAnalysisPlugin.before_interpret`; fixed 3 `perf_field.py` bugs (empty `loadingExperience` fallback, null CLS skip, multi-URL continuation); added `.run_state.json` write to `NginxHostAdapter.fetch_logs` and `adapter.parse_access_line` across `log_store`, `perf_shifts`, and `analyze_logs`; persisted `env` in `perf_context.json` + `run_summary`, isolated `perf_baselines`, env-guarded `beacon_fetch`/`probe_*`, aligned `health_summary.py` RUM window + historical `latest` guard, isolated per-site `focus.load_mapping`, called `pm.configure` on `profile_override`, fixed `log_enrich` `_LOADED_CACHE_FILE` cross-site reset + `InvalidURL`, and passed register findings in `prose_for_review._objects`. Replaced quadratic loops in `signals.access_detail` (`O(K log K)`), `perf_criteria.busiest_window` (`O(M)`), sparse `perf_concurrency.concurrency_minutes`, stripped raw `entries` from `{ts}_context.json`, populated `page_404s`, replaced unescaped bash JSON in `fetch_logs.sh`, fixed `test_refactor_equivalence.py` (`submitted: 12`, `attempted: 36`, `threads: 8`) + exposed/fixed `perf_exec_parts` P5 & `perf_form_section` L2 bugs, extracted 6 oversized CLIs into DAG layers (`http_probe.py`, `housekeeping_ops.py`, `access_log_runner.py`, `rebuild_runner.py`, `perf_placeholder_ops.py`, `perf_prose_review.py`), and added `MAX_CLI_LINES = 120` in `test_imports.py`. Verified via independent fresh-context review (3 blockers + 2 nits resolved -> `No blocking issues found.`) and full `bash check.sh` `ALL GREEN`.

### 2026-12-24 — Report Export Typst & Profile Hardening (`specs/report-export-typst-and-profiles.md`, Batch 2 of 4)
- **Typst escaping & chart/asset guards (`md_to_typst.py`, `themes/charts.typ`, `md_assets.py`):** Separated `_typst_str` string-literal escaping from markup `escape()` for `title`, `subtitle`, `orientation`, `#link("...")`, and `#figure(image("..."))`, and escaped `_tablechart` `title`/`chartTitle` via `inline(..., chips=False)`. Guarded `_donut` against `total <= 0`, `split-chart` against empty `bars`, dispatched `funnel`/`segment_gap`/`split`/`table` in `row-chart`, and added header-only MIME-aware extensions (`.svg`/`.jpg`/`.webp`/`.gif`/`.png`) in `md_assets.{stage_image,stage_logo}`.
- **Fail-loud export, atomic publish, narrative profile & delivery (`export_pdf.py`, `report_export.py`, `report_paths.py`, `config/profiles.json`, `presentation_rules.py`, `report_blocks.py`, `md_table_layout.py`, `send_email.py`):** Made `via_typst` re-raise `RuntimeError` when installed Typst fails to compile (WeasyPrint fallback only when `typst_available() is None`); added `report_paths.publish_targets` and shared UTC timestamp so `export_pdf.main()` and `report_export.export()` publish `.md` to `MD/` only after `render()` succeeds; defaulted `report_export.export(title=None)` to `default_title(...)`; added `"L2"` to `narrative.skip_rules` (keeping `L2` enforced on `dashboard`); reworded `report_blocks.LEGEND` so `legend()` passes `presentation_rules.check()` cleanly; stripped `#link("...")[label]` (including escaped quotes) in `md_table_layout.visible`; added `SMTP_SSL` for port 465 and `{site}` expansion on explicit `--subject` in `send_email.py`.
- **Verification:** Resolved both blockers (`row-chart` `"table"` via `data-table(...)`; failed `report_export.export()` test) and all 5 nits from fresh-context subagent review; full `bash check.sh` `ALL GREEN` (34 s).

### 2026-12-24 — Report Engine Golden Foundation (`specs/report-engine-golden-foundation.md`, Batch 1 of 4)
- **Math, FDR & analytics (`analytics.py`, `anomalies.py`):** Gated `exact_two_poisson_tail` normal approximation on `tot > 5000 and min(mu, tot - mu) >= 25.0`, `two_proportion_p` on `min(n1, n2) * p_hat >= 5.0` and `min(n1, n2) * (1 - p_hat) >= 5.0`; passed full eligible tested family size `m` into `_bh(..., total_tests=m)` across `detect` and `detect_improvements`; replaced pseudo-count prior rate scaling with exact exposure-scaled `exact_two_poisson_tail(k, views * change, pk, pg_views)`; capped `bootstrap_p` at empirical `(non_pos + 1) / (resamples + 1)`; hardened `weekday_baseline`/`weekday_noise` against `NaN`/`Inf` and undated runs; added cumulative `max_drivers * n_buckets` Bonferroni budget, unrounded ranking, and neutral output keys (`trials`/`events`/`rate`) in `residual_peel`; replaced implicit `/ 1000.0` in `anomalies.py` with explicit `spec.get("value_scale", 1.0)` and neutral default table headers.
- **Validators, prose rules & shared review CLI (`vocab.py`, `interpret.py`, `prose_rules.py`, `prose_review.py`, `report_plugin.py`, `runner.py`):** Narrowed `vocab.GENERIC_STRIP` to URLs/paths so slash-rates (`9999/day`, `84/121`, `85%/15%`) stay checked; preserved negative signs in `numbers_in`/`_pct_tokens`; rejected `{ID.path}%` on non-share fields; checked `hypotheses` numbers and `summary[].reason` routing; auto-derived `facts` and always ran `placeholder_errors` when `objects` is passed; stripped `_CODE_SPAN` before P1/P4/P7/P8 in `prose_rules.issues`; fixed `prose_review.faults` inner quotes, numbered bullets, fail-closed `FAULTS: <N>` mismatch, fail-closed `fault_severity` (`NON_BLOCKING_FAULTS`), and `prefer_other_family` `model` lookup; shipped shared `prose_review.py --interp` CLI (`extract_interp_lines`, `extract_sha256`, `filter_label_fragments` with `"next step"`) and aligned `ReportPlugin.prose_review_sha` + `runner.review_gate` non-dict JSON refusal.
- **Register, state, meaning, utilities & domain-literal purge:** Fixed `register.write_back_grid`/`adopt` human-field and summary-row preservation, empty-Sheet archive refusal, `record_run` >50 backfill `None` return, and ISO/date-only `window_bounds`; normalized naive/aware UTC timestamps in `register_state.apply_fixed_on`; moved `actions.rank` `[:max_items]` slice post-gate/post-sort; added calendar-step adjacency + `window_hours` normalization in `antifatigue.py`; fixed `memory.verdict_label` `new_n > 0`; fixed `meaning.py` (`outcome_state` crash-before-up, `_check_tile_addressed`, spotlight routing, all-archetype `visibility_gap`, `collect_payoffs` dedup, non-cohort `merge_watches`); fixed `report_checks.py` (`want=None` `"0"` rejection, JSON `status_mismatches`, parameterized `scope_specs`), `anomaly_focus.py`, `cards.py`, `run_lifecycle.py`, `build_record.py`, `cadence.py`, `contract.py`, `layout.py`, `sheets_client.py`, and `http_client.py`. Purged all website/Kinsta/RUM/client literals from `report-engine/scripts/*.py` and `config/*.json` (enforced by `test_engine_guards.py`), wired thin caller compatibility (`field_formatters`, `scope_specs`, `value_scale: 1000.0`, `website-analysis/config/summary_policy.json`, `methods.json`), and synced `contract/README.md` + `SKILL.md`.
- **Verification:** Resolved both blockers and all 4 nits from fresh-context subagent review; full `bash check.sh` `ALL GREEN` (33 s) with zero golden-fixture drift.

### 2026-12-23 — Report Framework Generalization Phases 1–8 (`specs/{report-section-reordering,report-interp-and-kpis,report-review-gate,lead-investigation-shared-build,wa-build-options}.md`)
- **Phases 1–4 (`report-engine` contract, layout, schemas & forensic review gate):** Synced `report-engine/contract/README.md` with `ReportPlugin` + parity test; added `"numbered": false`, optional `appendix_title`, `render_with_spans()`, duplicate heading/group guards, `_layout_permute.py` permutation tests across contract/`website-analysis`/`seo-analysis`, and hardcoded computed section/appendix label ban in `test_code_health.py`; added `interpret.SCHEMAS`/`get_schema` (`v2`, `findings`, `custom`), `ReportPlugin.interp_schema`, `KpiSpec(fmt=...)` exact formatting + absent-is-never-zero, and narrative/findings Typst PDF proof; generalised `prose_review.gate()` for multi-label SHA-256 maps + `"forensic"` Spec D `PASS` mode (AU13 JSON-only, `self`/conflict/blocking-fault fail-closed), `ReportPlugin.review_mode`/`review_inputs()`, and `runner.review_gate()`.
- **Phases 5–6 (`lead-investigation` shared build & declarative `profiles.json`):** Added `runner.stage()` (+ negated-`confirmed` lookbehind in `validate.py`, trailing footer stripping in `layout.bodies_of()`); wired `lead-investigation` onto declarative `config/layout.json` & `config/layout_brief.json` via `layout.render_with_spans()`, `KpiSpec(fmt=...)`, `"forensic"` gate, and atomic 2-doc staging; deleted `require_prose_review = False`, `check_kpis`, `check_layout`, `_verify_adversarial_stamp`, and added `test_no_require_prose_review_opt_out_in_skills`. Moved `PROFILES` to `report-export/config/profiles.json` with validated per-skill `<skill>/config/profiles.json` overrides (`load_profiles`, `profile_spec(..., skill=...)`, `_skill_dir` traversal guard) wired across `dashboard_check`, `report_export`, `export_pdf.py --profile`, `runner.layout_errors`, and `_layout_permute`.
- **Phase 7 (shared + per-skill analyst guides):** Created domain-neutral `report-engine/references/analyst-guide.md` (`7,396 B`) and consolidated `website-analysis`'s 4 retired prose guides (`performance-analyst.md`, `performance-rules.md`, `conciseness-directives.md`, `analyst-rules.md`, 36 KB combined) into `website-analysis/references/analyst-domain.md` (`11,753 B <= 12 KB`, zero `RULES.md` duplication); updated `SKILL.md` across `report-engine`, `website-analysis`, `seo-analysis`, and `lead-investigation` plus `bot-taxonomy.md`, `seo-analyst.md`, `plugin.py` (`schema_doc`), and `build_pipeline.py`; added domain-neutrality, size/link/no-sprawl/`schema_doc`, `RULES.md` dedup, and stale-ref guards in `report-engine/tests/test_skill_doc.py`.
- **Phase 8 (frozen `BuildOptions` & framework close-out):** Added frozen `BuildOptions` dataclass (`from_namespace`) in `website-analysis/scripts/domain/wa_contracts.py`; replaced `self.args` on `WebsiteAnalysisPlugin` with read-only `options: BuildOptions | None` + `draft_scope()` context manager; updated `build_performance_report.py`, `render/build_pipeline.py`, and `perf_placeholders.py` (removing in-place `args.draft` mutation); added `test_code_health.py::test_no_raw_args_or_argparse_on_report_plugins` across all `ReportPlugin` subclasses; synced `report-engine/SKILL.md` and `systemPatterns.md`, retired `scratch/handoff.md`. Verified via fresh-context reviews and full `bash check.sh` `ALL GREEN`.

### 2026-12-22 — Residual Shadow-Overlap Suppression & Correlation Clarity (`specs/shadow-overlap-clarity.md` A1–A5)
- **Measured residual shadows & absorbed-driver totals (`report-engine/scripts/analytics.py`):** Extended `residual_peel` to compute `residual_cohorts` (`"<dim>:<group>" -> {views, unfinished, unfinished_rate}` with `None` when `views == 0`) over records remaining outside all peeled drivers, and attach unpeeled `overall` totals (`views`, `unfinished`, `unfinished_rate`, `absorbed_unfinished`) to any later peeled driver partially absorbed by earlier drivers.
- **Unified shadow suppression & page-1 correlation clarity (`website-analysis`):** Added single-source `perf_anomalies.shadow_info(row, peel)` (classifying any non-driver load-failure cohort with residual `<= 5.0%` as an overlap shadow regardless of raw lead count, preserving `< 1` lead legacy fallback when `residual_cohorts` is absent), wired `perf_meaning.is_shadow_overlap`, `perf_cards._non_shadow_rows` (shared by `must_name_rows` and `summary_red_mismatches`), and `perf_anomalies.page1_rows` through it. Updated `render/perf_anomalies_section.py` to keep page-1 `04 Anomalies` limited to independent drivers, print a concise `Overlap shadows` correlation line directly below the table, tag shadow rows `{sub:overlap with ...}` in the appendix, and add an absorbed-driver reconciliation bullet in `_peel_block`.
- **Verification:** Added regression tests in `test_analytics.py`, `test_beh_focus_and_context.py`, and `test_beh_gates_layout.py`; resolved the fresh-context review blocker (`summary_red_mismatches` filtering) and 3 nits (`No blocking issues found.`); passed full `bash check.sh` `ALL GREEN` (`0` `website-analysis` `>500L` warnings, `0` golden drift); rebuilt and visually verified the live 21 Dec `pbservices.ge` report + strict Typst PDF (`build a25153ec`, `VALIDATE: ALL PASSED`, DeepSeek `0` blocking faults, pages 1/3/4).

### 2026-12-22 — Positive Trends Parity with Complete Honesty (`specs/positive-trends-parity.md` A1–A8)
- **Domain-neutral improvement detection & review hooks (`report-engine`):** Added `anomalies.detect_improvements(dimensions, previous, config)` and `two_proportion_p` in `report-engine/scripts/anomalies.py` reusing exact Beta order-statistic `bootstrap_p` (timing) and exact Fisher / continuity-corrected two-proportion testing (rates, symmetric visitor-clustering across both windows) with `n >= 40` both windows, effect-size floors (`>= 0.4 s` & `>= 20%` timing; `>= 2.0 pts` & `>= 25%` relative rate, float-rounded boundaries), and pre-cut BH FDR (`q <= 0.01`). Extended `meaning.collect_payoffs(..., improvements=)` to include non-`mix_shifted` verified improvements while preserving `Alarm > Payoff > Watch > Steady` and adding an unverified-cause hint. Added `"unverified cause"` as a blocking fault in `prose_review.py`.
- **Honesty-gated `W######` parity & conditional rendering (`website-analysis`):** Replaced heuristic `cohort_payoffs` in `analyze/rum_anomalies.py` (`491L < 500L`) with statistically gated `detect_improvements` (`anomalies_improvements`), disqualifying survivor-biased timing drops (`unfinished_rate` rose `>= 2.0 pts` or sits `>= 25%`), current/prior-window residential-proxy automation skew (`automation_skew(prev_human)` via `_rum_prev_rows`), and unreliable coverage (`< 80%` / `critical` / `missing`), while flagging Simpson's-paradox `mix_shifted: true` with plain-English `mix_note` and deterministic `cause_status` (`mix_shift` | `correlated_change` | `unverified`) + real live `possible_correlates` (excluding Live→Staging pushes). Registered `W######` SHA-1 objects in `perf_anomalies.py` / `perf_section_objects.py` / `perf_placeholders.py` / `plugin.py` (`BuildState` + `with_derived_depth`, read-only `ctx`), wired `anomalies_validate` causal-wording refusal across headline/summary/actions/cards, permitted `good` `W######` bullets in `perf_cards.summary_scope_mismatches` (max 1 under Alarms, refusing unknown IDs and undisclosed `mix_shifted` bullets even when paired with `LEADS` or `A######`), wired non-`mix_shifted` `W######` into `perf_meaning._collect_payoffs`, and added conditional 6-column `Verified improvements` rendering in `render/perf_anomalies_section.py` (zero output when empty, `"—"` for `None` views). Updated `references/performance-analyst.md`.
- **Verification & review:** Added regression and adversarial honesty tests across `test_anomalies.py`, `test_meaning.py`, `test_beh_golden_standard.py`, `test_beh_gates_layout.py`, and `test_beh_focus_and_context.py`. Verified on an isolated copy of the real 21 Dec `pbservices.ge` run (`live-2026-12-22_013345`): the honesty gates caught prior-week residential-proxy automation skew in `US` (`165` stale cookie-free Chrome views at `3.2 s` vs `1.7 s` real visitors) and survivor bias in `GB`/`AE`, surfacing `W463735` (`FR TTFB`, `1.6 s → 0.7 s`, `-56.3%`, `n=94`, `mix_shifted: true`); passed `--check`, OpenRouter DeepSeek prose review (`0` blocking faults), `validate_performance.py` (`VALIDATE: ALL PASSED`), strict Typst PDF export (`--strict`), and visual inspection of pages 1, 3, 4, and 9. Resolved all 3 blockers and 4 nits from independent fresh-context review (`No blocking issues found.`), passed full `bash check.sh` `ALL GREEN` (`0` `website-analysis` `>500L` warnings, `0` golden drift), and retired `scratch/handoff.md`.

### 2026-12-22 — Consolidation Phase 4: Standalone `monday` Skill & Multi-Site `lead-investigation` 6-Layer Refactor (`specs/skills-consolidation-plan.md` P4.1–P4.5)
- **Standalone read-only `monday` skill (P4.1):** Extracted `.agents/skills/monday/` with Layer 1 generic board reader (`scripts/monday_client.py`: `API-Version: 2024-10`, `MONDAY_TOKEN` via `report-engine/scripts/credentials.py`, top-level GraphQL mutation guard, cursor pagination, HTTP 429/5xx & `ComplexityException` backoff, column-ID → human-title mapping on any board) and Layer 2 lead purification lens (`scripts/lead_lens.py`, `scripts/monday_query.py`, `config/sites/pbservices.ge.json`: site-timezone alignment, baseline CSV + coverage-checked incremental delta cache, `staff`/`staff_proxy`/`office_batch`, email/phone/PIN/`(copy)` dedup, `--lens visitor_webforms|all_leads|raw`, `--group-by`, WA/TG Monday-only caveat). Wired `check.sh --scope monday`, `--changed`, and correlated `monday` ↔ `lead-investigation` runs (`tests/test_beh_monday.py`).
- **Multi-site decoupling & shared-skill adoption (P4.2–P4.3):** Removed all hardcoded `pbservices` strings from `lead-investigation/scripts/` (excl. tests), `monday/scripts/`, and shared `config/*.json`; moved site baselines, Monday board/relabel config, optional `respond_io` config, GA4 events, local globs, incidents, and `topic_map` into `config/sites/pbservices.ge.json`. Added only required GSC/GA4/Ads slices to `data-engine/capabilities.json` + `record.{cached_for_site,store_for_site}` (`_shared/cache/`) + `updates.fetch_search_status` + `lead_taxonomy` in `data-engine/config/rules/pbservices.ge.json` (retiring duplicate `config/query_taxonomy.json` and `config/page_groups.json`). Wired `lead-investigation` to consume `monday`, `data-engine` `_shared/cache/` + unified rules, and Phase 2 `website_health.json` (`_shared/facts/`, validated via `contract.check_types`, preserving `None` vs `0`, legacy `.md` fallback only when absent) while keeping optional `respond_io` inside `ingest/respond_io_ingest.py` (clean `DISABLED` degradation in `C3`/`C10`/`crm_sync` verified on synthetic `acme-clinic.com`).
- **6-layer 1-way DAG & verification (P4.4–P4.5):** Split the four `>850L` monoliths (`metrics.py`, `render_report.py`, `pull_sources.py`, `audit_gate.py`) into `<850L` modules across `domain/` (`@dataclass(frozen=True)` contracts) → `ingest/` → `analyze/` (`probes/`) → `interpret/` (no `__init__.py`) → `render/` → `checks/` → `<120L` CLIs (`run_audit.py`, `audit_gate.py`), enforced by `test_imports.py`, `test_multi_site_decoupling.py`, and `website-analysis/scripts/tests/test_code_health.py` (`lead-investigation` + `monday` added to `<850L` gate). Retired `scratch/handoff.md`. Verified all 3 frozen SHA-256 golden hashes unchanged (`test_refactor_equivalence.py`), Nov/Sep stress tests + strict `1 / 1` A4 Brief PDF (`test_stress_acceptance.py`), fresh-context review (`No blocking issues found.` + all 5 nits fixed), and full `bash check.sh` `ALL GREEN`.

### 2026-12-22 — Consolidation Phase 3: `seo-analysis` Golden Standard Completion (`specs/skills-consolidation-plan.md` P3.1–P3.4)
- **Register state & Meaning Engine focus (P3.1):** Added `config/findings-map.json` (6 deterministic SEO signals: `broken-internal-links`, `unindexed-priority-urls`, `content-decay`, `wrong-page-core`, `canonical-mismatch`, `paid-organic-double-paying`), `analyze/seo_signals.py` (with `_source_measured` guards so absent sources emit `"not measured"`, never `"quiet"`), and `interpret/seo_register_state.py` (`register_state.evaluate`, auto-opening unmapped firing signals without duplicating closed/archived entries, cadence-aware aging, `antifatigue.record_angles` persistence). Flipped `SeoAnalysisPlugin` default to `enforce_focus=True` (enforcing `meaning.validate_headline` + `interpret.summary_routing_errors`), wired Step 1 read-only `findings.json` evaluation in `run_analysis.py` / `seo_context.py` and Step 3 non-draft persistence in `build_seo_report.py`, and aligned `references/seo-analyst.md`.
- **Golden Standard sections & external context (P3.2–P3.3):** Switched `02 Top actions` to owner-free (`show_owners=False` default) `P0 → P1 → P2` ranking with whole-number quantified impact badges (`est_clicks` / `est_leads`) + `checks/seo_checks.py::owner_leak_errors`; promoted `Ruled out` into `config/layout.json` as a first-class block; wired `~/code/knowledge/sites/<site>.md` (`domain/seo_contracts.py::load_site_kb`) and optional Semrush CSV drop-ins (`ingest/semrush_ingest.py` for Position Tracking, AI Prompt Tracking, Keyword Gap, Backlink Gap) with clean degradation.
- **Layered 1-way DAG & verification (P3.4):** Reorganized `seo-analysis/scripts/` into `domain/` → `ingest/` → `analyze/` → `interpret/` (no `__init__.py`) → `render/` → `checks/` → `<120L` thin CLIs (`test_imports.py`, `test_code_health.py` `<850L`), added values-only `fixtures/report_values_golden.json` and behaviour suites (`test_beh_seo_register_and_focus.py`, `test_beh_seo_sections_and_gates.py`), updated `check.sh` recursive compile + ruff for `seo-analysis/scripts`. Verified isolated copy of archived `pbservices.ge` run (`2026-11-25-live2`) through `seo_context.py` → `build_seo_report.py --draft` → `export_pdf.py --strict --engine typst` (`9 pages`, `xMax=549.92pt <= 550.0pt`), full `bash check.sh` `ALL GREEN`, and fresh-context review `No blocking issues found.`.

### 2026-12-22 — Consolidation Phase 2: `website-analysis` Versioned JSON Health Contract (`specs/skills-consolidation-plan.md` P2.1–P2.3)
- **Versioned contract (P2.1):** Added `WebsiteHealthSummary` (`schema_version: "1.0"`) and `validate_website_health_summary` (via `contract.check_types` + strict nullable/bool-rejecting numeric checks) in `domain/wa_contracts.py`, preserving `None` for every unmeasured RUM/form/coverage field (never substituting `0`).
- **Atomic write & publication (P2.2):** Added L2 `analyze/health_summary.py` (`build_website_health_summary`, `publish_paths`, `write_website_health`) using `kio.write_json_atomic`; wired `perf_analyze.py`, Step 1 `run_orchestrator.perf_pass`, and `rebuild.py` to always write `$RUN_DIR/website_health.json` and publish `<reports_root>/<site>/_shared/facts/website_health_<env>_<cadence>_<YYYYMMDD>.json` + `latest_<env>_<cadence>.json` on non-draft runs (`--publish-health`, skipped on `--draft`).
- **Verification (P2.3):** Added contract, `None`-preservation, offline `rebuild.py` (`--draft` vs non-draft), and Step 1 `perf_pass` tests to `test_beh_focus_and_context.py`; `fixtures/report_values_golden.json` and `render/` untouched; full `bash check.sh` `ALL GREEN`; fresh-context review `No blocking issues found.`.

### 2026-12-22 — Consolidation Phase 1: `report-export` Modular Typst Themes, Profiles & `bridge` Chart (`specs/skills-consolidation-plan.md` P1.1–P1.4)
- **Modular Typst split (P1.1):** Split monolithic `report.typ` (1,191L) into `base.typ` (typography, chips, tables, classic page setup), `charts.typ` (all pure-Typst chart renderers), and `theme-dashboard.typ` (`ui-*` executive marks/blocks + dashboard page setup), keeping `report.typ` as a 28L backward-compatible facade (`--theme report` unchanged; `THEME_MODULES` staged by `export_pdf.stage_theme` and excluded from `export_pdf.themes()`).
- **Profile-driven validation & orientation (P1.2):** Upgraded `presentation_rules.PROFILES` (`dashboard`, `narrative`, `dense_analytics`) to drive `skip_rules`, `overview_cols`/`appendix_cols` (up to 10 cols in `dense_analytics`), `allowed_stat_headers` (`ratio`, `range`, `range (95%)`, `p`, `n`), default `orientation` (`portrait`/`landscape`), and `required_top_fences` (`header`/`summary`). Wired `profile` through `dashboard_check.check`, `report-engine/scripts/runner.py`, `export_pdf.py` (Typst `flipped` + WeasyPrint `@page { size: A4 landscape; }`), `md_to_typst.py`, `report_export.py`, and `report-engine/RULES.md`.
- **Native `bridge` waterfall chart (P1.3):** Added `bridge-chart` to `charts.typ`, `"bridge"` to `md_charts.py` (plus `"sub"` backtick stripping), HTML fallback table to `export_pdf._chart_table`, and spec + worked example to `references/charts.md`. Verified via full `bash check.sh` (`ALL GREEN`) and fresh-context review (`No blocking issues found.`).

### 2026-12-22 — Skill Retirement (`marketing-analysis`, `web-to-pdf`), Test Suite Consolidation & Parallel `check.sh`
- **Skill retirement:** Removed `.agents/skills/marketing-analysis` (superseded by `lead-investigation`) and `.agents/skills/web-to-pdf` (legacy WeasyPrint/Mustache webpage exporter) and cleaned active references across `check.sh`, `data-engine/README.md`, `seo-analysis/SKILL.md`, `report-export/SKILL.md`, `report-export/tests/test_report_paths.py`, `report-engine/tests/{test_engine_guards,test_methods,test_rule_ids}.py`, and `website-analysis/scripts/tests/test_code_health.py`.
- **Test consolidation & hygiene:** Deleted temporary refactor pin `website-analysis/scripts/tests/test_focus_characterisation.py` + `fixtures/focus_golden.json`, merged 33 fragmented `website-analysis` micro-test files into 5 cohesive `test_beh_*.py` suites (`49 → 19` files, 612 tests preserved, fixing an isolated `perf_metrics.configure` state leak in `probes`), folded `report-engine/tests/{test_shared_machinery,test_pluggable_hardening}.py` into `test_memory.py`, `test_interpret_numbers.py`, and `test_plugin_contract.py` (`31 → 29` files, 201 tests preserved), and renamed `lead-investigation`'s batch/diary test files to `test_sources_and_reconcile.py`, `test_stage2_and_publish.py`, `test_methodology_controls.py`, and `test_edge_cases_and_hardening.py`.
- **Gate & governance:** Refined `AGENTS.md` and `report-engine/RULES.md` to forbid deleting behaviour tests while requiring temporary characterisation pins to be retired post-refactor and regressions to join behaviour/module suites; parallelized `check.sh` test execution via Python `ThreadPoolExecutor` (`CHECK_JOBS` / `os.cpu_count()`).

### 2026-12-21 — Unfilled-Placeholder Blocker Fix & Golden-Standard Sign-Off (`cc39c23..fb786b8`)
- **Placeholder fix & leftover-token gate (`cc39c23`):** Updated `report-engine/scripts/interpret.py` `PLACEHOLDER` to support spaces inside path segments (e.g. `In-app browser`) and exclude report-export inline markup (`(?![a-z]+:)`). Replaced the duplicated regex in `report-export/scripts/presentation_rules.py` by loading `interpret.PLACEHOLDER` directly via `importlib` (without editing `sys.path`). Added `report_checks.placeholder_mismatches(md)` wired into `runner.build_problems` so `runner.build` refuses any leftover `{ID.path}` token for every plugin while allowing `{v:ok:...}`, `{dot:ok}`, `{badge:...}`, `{sub:...}`. Added failing-first tests in `test_interpret_numbers.py`, `test_report_checks.py`, `test_plugin_contract.py`, and `test_presentation_rules.py`.
- **New-skill proof & doc/template gap closure (`d3bcbe9`):** Ran a fresh-context builder allowed to read only `report-engine/SKILL.md`, `contract/README.md`, and `tests/test_plugin_contract.py`; its throwaway warehouse-SLA skill in scratch passed all 8 pass conditions (citations, number pool, leftover-token gate, prose-review gate, `KpiSpec` locations, register/memory, page-1 picker, Typst PDF export with zero `website-analysis` imports). Closed all 6 reported doc/template gaps: fixed `report_checks.KpiSpec` → `report_plugin.KpiSpec` + signature, documented `prose_review_gate` running `objects(ctx)` before `before_interpret(ctx)`, documented `interpret.validate_v2` signature (`code_roots` vs `facts=`) and schema v2 `summary[].topic`, documented `kpi_strip.StripViewModel` properties + `report_blocks.strip`, documented register `history` `seen: True` + `memory` helper signatures, aligned summary-routing `section` block ID + default audience classes, and updated `FullSharedPlugin` in `test_plugin_contract.py` to exercise all of them end to end.
- **Page-1 blockers, outward interval rounding & block-denylist gate (`57910eb`, `fb786b8`):** Added `memory.PRIO_ORDER`/`prio_rank` and `priority_fn` to `actions.rank`, wired `findings` priority into `perf_actions.ranked_actions` (`perf_actions_section.py`, `perf_antifatigue.py`) so `P0` → `P1` → `P2` always holds; updated `leads_words()` to use outward interval rounding (`floor` low matching `≥`, `ceil` high so the range always contains both estimate and floor), `"under 1 lead"` for sub-1 estimates, and no `(cohort rate)` method tags; unified `Real-user LCP` → `Main content` across KPI strip, section 04 tile, shifts, `KpiSpec`, and trends; switched `report_checks.placeholder_mismatches` from a fixed block allowlist to a safe-code-fence denylist so future custom block types are scanned automatically; added `report_checks.action_mismatches` wired in `runner.build_problems` guarding priority order, whole-number badges, range containment / floor equality, no method tags, and no `"up to … leads"` contradicting `"about"`/range badges. Verified `action_mismatches` refused the old 20 Dec `"up to"` wording, rebuilt scratch copy with aligned `"about … leads a week"` wording (`VALIDATE: ALL PASSED`, Action 1 `≥ 2 leads a week (about 3, range 2–4) at risk`, Action 3 `about 23 leads a week (range 20–27) at risk`), exported PDF, and passed `check.sh` `ALL GREEN`.

### 2026-12-21 — `report-engine` Phase 6 Adoption Across Remaining Report Skills (`specs/report-engine-phase6-adoption.md`)
- **Phase 6.1 — `marketing-analysis` (`4b30fa5`):** Wired `contract.check_types` (`validate_marketing_context` in `plugin.before_interpret`, `run_analysis.py`, `build_report.build_from_run`), `memory` (`PRIO_STATUS`, `is_unowned`, `DEFAULT_OWNER`), 6-block `SectionRegistry` (owning `LD`/`WK`/`KH`/`CD` objects and section renderers), `actions.rank`, `meaning.select_archetype` + `focus_bundle` (`for_build`, non-mutating `overlay_depth`), and `build_record.stamp` + `kio.write_json_atomic` in `run_analysis.py`; extended `test_engine_guards.py` A2 guard to `marketing-analysis/scripts`. Zero drift verified on fixture (`0309ac3d...`) and archived `20261123T093437Z` (`92c031fd...`).
- **Phase 6.2 — `seo-analysis` (`55c91ad`):** Replaced all 8 raw `"to assign"` and `("fixed","closed","wontfix")` literals in `build_seo_report.py` & `seo_appendix.py` with `memory.{is_closed,is_unowned,DEFAULT_OWNER}`, added `seo_focus.py` (`validate_seo_context` via `contract.check_types`, `build_focus_bundle` via `meaning.select_archetype`/`merge_watches`/`project_headline_focus`, `enforce_focus=False` default per owner decision with `enforce_focus=True` tested), `seo_sections.py` (all 16 `config/layout.json` blocks + 15 citation IDs + `KpiSpec` + `actions.rank`), and shared `kpi_strip.StripViewModel` in `seo_visuals.py`; extended `test_engine_guards.py` to `seo-analysis/scripts` and tightened closed-status detection to flag `{"fixed","closed"}`. Zero drift verified on weekly (`4c4e8846...`), monthly (`b160a137...`), and archived `2026-11-25-live2` (`2b068e50...`).
- **Phase 6.3 — `lead-investigation` selective (`fd81b68`):** Adopted `contract.check_types` (`validate_lead_metrics` in `plugin.before_interpret` + `plugin.checks`, `validate_findings_doc` in `findings.load_findings` + `plugin.checks`), shared `kpi_strip.StripViewModel` between `render_report.build_strip_vm` and `plugin.check_kpis`, 18-block `FULL_SECTION_REGISTRY` in `render_report.py` preserving unnumbered `## <Title>` headings and exact 1-based `render_map` line spans, `kio.write_text_atomic` in `run_audit.py` (deleted `_atomic_write_text`), and AST test proving zero daily-monitor imports (`antifatigue`, `focus_bundle`, `meaning`, `register_state`); extended `test_engine_guards.py` to `lead-investigation/scripts` (all 5 report/engine skills now guarded). Zero drift verified on synthetic (`c36cd97c...` / `a8a8f29c...`) and archived `20261202T130357Z` Full + Brief + `render_map` (`344f770b...` / `58f94a29...` / `c9501436...`).
- **Review remediation & final gate (`999a833`):** Closed both fresh-context review blockers (wired `validate_findings_doc` fail-closed into `findings.load_findings` and short-circuiting `LeadInvestigationPlugin.checks`; added direct `plugin.render` immutability checks on `ctx` lacking `depth` in `marketing-analysis` and `seo-analysis`, plus `MarketingAnalysisPlugin.before_interpret` refusal test) and both nits (`build_record.input_hashes` in `marketing-analysis/scripts/run_analysis.py` and populated `render_map` line-span test in `lead-investigation`). Full `bash check.sh` `ALL GREEN` across all 11 skills.

### 2026-12-21 — `report-engine` Shared Focus, Memory & Presentation (`specs/report-engine-shared-focus.md`)
- **Phase 0 (`36ab566`):** Pinned all 15 untested move-candidate functions in `website-analysis/scripts/tests/test_focus_characterisation.py` + `fixtures/focus_golden.json` (A1) and recorded Phase 0 offline draft rebuild of the 20 Dec run (`live-2026-12-21_045525`, SHA-256 `b897bec8...`).
- **Phase 1 (`b0a30d2`):** Created `report-engine/scripts/memory.py` (`CLOSED_STATUSES = ("Done","Closed","Archived")`, `PRIO_STATUS` with P1 → `watch`, `is_closed`, `is_hidden`, `is_unowned`, `DEFAULT_OWNER`, `norm_keys`, `steady_ids`, `open_days`), wired `register.py`, `antifatigue.py`, and all `website-analysis` callers, unified `card_cites`, added neutral `test_memory.py` (A3/A6) and AST duplicate-literal + neutral-key guards in `test_engine_guards.py` (A2/A6). Verified Phase 1 20 Dec rebuild diff (single line: P1 card badge `bad` → `watch`; zero-drift reference SHA-256 `a1ae0565dd2378c0a500464d89b40e3f6c4b12a980e7cc5e8d08cd7ddc101fee`).
- **Phases 2a–2b (`747a024`, `51f570c`):** Extracted pure and domain-injected shared modules into `report-engine/scripts/{sections,focus_bundle,actions,cards,anomaly_focus,register_state,contract}.py` and extended `memory.py` (`verdict_label`) + `meaning.py` (`fix_roi_entries`, `collect_payoffs`, `outcome_state`, `coverage_status`, `merge_watches`, `collect_memory_alarms`, `standing_context`), with neutral unit tests for every module (A6). Both phases verified zero drift on the 20 Dec rebuild (`a1ae0565...`).
- **Phase 2c (`031ab30`):** Adopted Option A (single engine picker): deleted `_tier1_breakage`, `_tier2_milestone`, and the old tier ladder (A8), projected `headline_focus` directly from `meaning.select_archetype` via `project_headline_focus` (A7), added `recent_primaries` / `repeat_window` anti-repeat to `select_archetype` (A9), and reviewed the 5-run comparison table with the owner (A10 — 5/5 alignment with delivered headlines).
- **Phase 3 (`0182673`):** Removed all 6 `host_spec or KINSTA_HOST_SPEC` fallbacks (`perf_coverage`, `perf_depth`, `perf_events`, `log_classify`, `context_builder`, `perf_server_tables`) so `KINSTA_HOST_SPEC` lives only in `wa_contracts.py` and `host_adapter.py` (A11), with zero drift on Kinsta (`a1ae0565...`).
- **Phase 4 (`0185832`):** Rounded `.leads` placeholders to whole numbers (`"under 1"` below 0.5) in `interpret.py` (A12), added `report_checks.kpi_scope_mismatches` wired in `runner.build_problems` (A13), updated `actions.draft_title` to verb-led titles with `DRAFT_BADGE` on draft actions, and verified Page-1 PDF visual check (A15) + 5-line 20 Dec diff (zero fractional lead strings).
- **Phase 5 (`3c9fba1`) + Review Remediation (`acd0012`) + Phase 6:** Extended `report-engine/tests/test_plugin_contract.py` (`FullSharedPlugin` using `memory`, `focus_bundle`, `sections`, `actions.rank`, `register_state.evaluate`, `contract.check_types` with zero `website-analysis` imports, A14), updated `report-engine/SKILL.md` and `systemPatterns.md`, deleted all Phase 2a temporary re-exports (`section_registry.py`, etc.) with zero drift from Phase 4 (`43bbd64d...`), closed the fresh-context review `[Blocker]` on `_table_segments` and all `[Nit]`s (`acd0012`, reviewer signed off `No blocking issues found`), passed full `bash check.sh` `ALL GREEN` (A16), and recorded the Phase 6 adoption list (`seo-analysis`, `marketing-analysis`, `lead-investigation`) in `~/code/knowledge/BACKLOG.md`.

### 2026-12-21 — `website-analysis` Focus Parity, Context Immutability & Section/Adapter Completion (`specs/website-analysis-focus-and-sections.md`)
- **Batch 1 (Unified Step 1 / Step 3 Register & Focus):** Moved `evaluate_register_state`, `run_summary`, `_hit_times`, and `apply_fixed_on` from L4 `render/build_pipeline.py` down to L3 `interpret/perf_register_state.py` so Step 1 (`perf_focus_bundle.attach_context_memory`) and Step 3 (`build_pipeline.register_state`) run one code path (fixing `s.get("state") == "fired"`, `apply_fixed_on`, `rg.apply_evidence`, and `cadence`-filtered `earlier_runs`). Added `pre_registry_hook` to `context_builder.build_context` so `perf_analyze.py` populates `anomaly_rows`, `layers`, and `FocusBundle` *before* `SectionRegistry.run_analyze` (`ruled_out` sees `meaning_focus.routed_items` in Step 1). Proven by `test_focus_parity.py`.
- **Batch 2 (Citation Golden Snapshot):** Extended `test_refactor_equivalence.py` with `fixtures/citation_objects_golden.json` pinning all 66 `valid_ids`, 67 `objects` (including `*` and `RULED_OUT`), 134 `facts_v2` number/share pools, and the early-form `FORM` / stripped-`RUM` branch, plus a negative self-check proving dropped IDs or fields fail immediately.
- **Batch 3 (Schema Gate & Zero Step 3 `ctx` Mutation):** Added stdlib `validate_perf_context(ctx)` and non-mutating `with_derived_depth(...)` in `domain/wa_contracts.py`, enforced at Step 1 write (`context_builder.py`) and Step 3 load (`build_pipeline.load_context` + `WebsiteAnalysisPlugin.before_interpret` raising `runner.Refused("BUILD FAIL", ...)`). Made `perf_anomalies.{anomaly_rows,layer_check}` pure read-only functions, moved build-time derived fields (`anomaly_rows`, `layers`, `focus_bundle`, `period_override`, `prose_review`) onto immutable `BuildState`, deleted orphan `ctx["prose_review"]` mutation, and updated `perf_placeholders.py` and `prose_for_review.py` to use `with_derived_depth`. Proven by `test_context_immutability.py`.
- **Batch 4 (`SectionRegistry` Ownership & `HostAdapter` Parsers):** Extracted section citation-object builders into L3 `interpret/perf_section_objects.py` (shrinking `perf_interpret.py` cleanly below 500L), wired built-in `objects` hooks across `webform`, `real_user`, `anomalies` (+ `analyze`), `traffic_cache`, `key_metrics`, `kinsta_events`, `php_work`, and `ruled_out` in `render/section_wiring.py`, and routed `WebsiteAnalysisPlugin.objects` + `pi.facts_v2(..., objects=objs)` directly through `SectionRegistry`. Moved pure L1 Kinsta log/activity parsers (`parse_kinsta_access_line`, `parse_kinsta_activity`) into `ingest/log_parse.py`, extracted host-neutral `ingest/beacon_fetch.py` (re-exported by `kinsta_fetch.py`), wired `KinstaHostAdapter.{parse_access_line,parse_activity}`, and removed every production `ad.name != "kinsta"` branch (`context_builder.py`, `perf_baselines.py`, `log_classify.py`, `analyze_logs.py`).
- **Proof:** Offline draft rebuild of `pbservices.ge` Dec 18 (`live-2026-12-19_111959`) passed `validate_performance.py` (`VALIDATE: ALL PASSED`); independent fresh-context review closed 2 blockers + 6 nits and signed off (`No blocking issues found`); full `bash check.sh` `ALL GREEN` (`0` golden drift on `rum_summary_golden.json` / `report_values_golden.json`, `0` `>500L` warnings in `website-analysis`).

### 2026-12-21 — `website-analysis` Host Decoupling, Stateless Plugin & Shared Rule Cleanup (`specs/website-analysis-host-decoupling.md`)
- **Shared Rule Consolidation & Stale Doc Removal:** Promoted general presentation rules (homogeneous table collapsing, wide-table takeaways, `≈` instead of `~`, selective bolding, explain-once, calibrated tone, verbatim backticked URLs) into `report-engine/RULES.md` (`Read by the prose reviewer`). Stripped retired layout (`Part 1`/`Part 2`, `At a Glance`, `Overall Assessment`) and retired mu-plugin (`zz-cache-flush-logger`) baggage from `website-analysis/references/{conciseness-directives,performance-rules,analyst-rules}.md` (`conciseness-directives.md` 344L → 49L, sequential `W1–W8` domain rules), and replaced the brittle per-file `SKILL.md` Files table with a stable layer-level table.
- **Immutable Plugin State:** Replaced 23 scattered mutable attributes on `WebsiteAnalysisPlugin` (`scripts/plugin.py`) with one frozen `BuildState` dataclass (`domain/wa_contracts.py`) transitioned via `dataclasses.replace`, and replaced the 12-positional-arg fallback render call with a keyword `RenderBundle`.
- **Full Non-Kinsta Hosting Decoupling:** Added L0 immutable `HostSpec` (`KINSTA_HOST_SPEC`, `NGINX_HOST_SPEC`, host-neutral fallback for custom hosts via `HostSpec.from_dict`, `ctx["host"]`), extended `HostAdapter` with `spec`/`parse_access_line`/`parse_activity` plus working `NginxHostAdapter` (`ingest/host_adapter.py`), updated `log_parse.extract_logs` to accept generic `{"logs": str}` alongside Kinsta JSON-RPC, routed `pull.py` and `orchestrator.py` through `HostAdapter`, and decoupled `analyze/` (`perf_request_parse`, `perf_events`, `perf_coverage`, `perf_depth`, `context_builder`, `log_classify`, `log_store`, `perf_baselines`, `analyze_logs.py`), `render/` (`access_appendix`, `perf_appendix`, `perf_events_section`, `perf_history_section`, `perf_server_tables`, `build_pipeline`, `section_wiring`), `probe_urls.py` (`ANALYZER_UA` + `pbservices.ge.json`/`bots.json` tooling recognition), `config/layout.json`, and `config/methods.json` from hardcoded Kinsta strings/headers/parsers.
- **Proof:** Added `test_host_decoupling.py` (6 tests incl. full end-to-end Nginx report with cache, >3 activity events, FastCGI probe headers, SSL error hints, `log_store` roundtrip, `FrozenInstanceError` check, and zero `"kinsta"`/`"mykinsta"` strings) + `test_imports.py::test_no_kinsta_client_coupling_outside_ingest`, resolved all 5 blockers + 3 nits from independent fresh-context review (plus fixed a latent `synthesize_store_baseline` arg mismatch in `perf_focus_bundle.py`), verified full non-draft Dec 18 Kinsta rebuild + strict Typst PDF export, and confirmed full `bash check.sh` `ALL GREEN` (`0` golden diff, `0` `>500L` warnings in `website-analysis`).

### 2026-12-20 — `website-analysis` v2 Golden Standard & Responsibility Refactor (`specs/website-analysis-v2-golden.md`)
- **Modularity & Maintainability:** Deleted catchall/misplaced modules (`perf_common.py`, `perf_report.py`, `perf_events_report.py`), moved `kinsta_fetch.py` to `ingest/` with a pluggable `HostAdapter` protocol (`KinstaHostAdapter`, wired directly into `orchestrator.py` and `run_orchestrator.py`), split mixed files cleanly by responsibility (`domain/wa_format.py`, `analyze/perf_baselines.py` + store-backed baseline synthesis, `analyze/perf_lead_risk.py`, `analyze/context_builder.py`, `ingest/run_orchestrator.py`, `interpret/perf_shifts.py`, `render/perf_{tiles,ruled_out,anomalies_section,cards_section,actions_section,history_section,server_tables,events_section,exec_parts,build_pipeline}.py`), and shrunk fat CLIs (`perf_analyze.py` 63L, `build_performance_report.py` 70L, `orchestrator.py` 112L with `--full-step1`). Replaced arbitrary 600L wall with cohesion governance in `test_code_health.py` (soft warning >500L, hard guard >850L, ban `*_common`/`*_utils`/`*_helpers`/`*_misc`, ban Markdown rendering below `render/`) + unique module stems in `test_imports.py`.
- **End-to-End Extensibility:** Wired 100% of `config/layout.json` blocks into `SectionRegistry` (`render/section_wiring.py`) and hooked `run_analyze()`, `collect_objects()`, `collect_kpis()`, and `render_sections()` into production coordinators (`context_builder`, `WebsiteAnalysisPlugin`, `build_checks.all_kpis`, `perf_exec.render_bundle` via immutable `RenderBundle` with zero `ctx` mutations); upgraded `test_section_registry.py` to test the real production pipeline end-to-end.
- **Golden Standard Analysis, Interpretation, Honesty & Presentation:** Fixed `high_value_5xx` (`perf_metrics.py`) to count visitor requests strictly (`bot_high_value_5xx` tracked separately so Googlebot `502` never fires Tier-1 `C4` visitor alarms), fixed `#6` concurrency evidence to lead with peak counts while preserving `"at once"`, added unreliable-log `01 Summary` & cache-hit direction gates (`perf_interpret.py` + `build_checks.py`), fixed `visibility_gap` on `critical` (<80%) coverage and prevented unreliable shifts from entering `Ruled Out` or claiming `"No"` visitor impact, aligned Step 2/Step 3 `finding_memory` + store-baseline synthesis in `perf_focus_bundle.py`, escalated period unfinished-load surges past steady cooldown (`perf_meaning.py`), tightened single-report Overview to 7 executive blocks (`Summary`, `Top Actions` [3–4 items, owner-free unless `--show-owners`], `Webforms & Leads`, `Anomalies`, `Insights`, `Ruled Out`, `Real User Experience`) preserving diagnostic drill-downs in Appendix B/C, enforced 1-decimal percentages and `% change` columns across period comparisons, and fixed `_cell` multiline sentence periods & Webforms tile driver punctuation.
- Proof: Added 20 regression tests (`test_beh_golden_standard.py`), deliberately updated `report_values_golden.json` (1-line diff: `+ "ruled_out"`), rebuilt live Dec 18 (`live-2026-12-19_111959`) in both `--draft` and full non-draft interpreted modes (+ weekly Dec 17 offline) with strict Typst PDF export, resolved all blockers and nits from two independent fresh-context reviews (including `scripts/interpret/__init__.py` shadowing removal + `skillpaths.PATHS` ordering, built-in `SectionRegistry` dogfooding of `analyze`/`objects`/`kpis`/`render`, clean responsibility splits removing all `>500L` soft warnings in `website-analysis`, topological `_after` preservation in `perf_actions_section.py`, partial-log guard on `Visitor-facing server errors` in `perf_ruled_out_calc.py`, non-truncated `_draft_title`, and `"at once"` burst wording), and full `bash check.sh` `ALL GREEN`.

### 2026-12-19 — `website-analysis` & `report-engine` Golden-Standard Refactor (`specs/website-analysis-golden-refactor.md`)
- Eliminated all 10 mutual and transitive circular import cycles across `website-analysis/scripts/` (now a 100% strict 67-module DAG enforced via Kahn topological sort in `scripts/tests/test_imports.py`).
- Reorganized 52 internal modules into 6 strict one-way subpackages (`domain/`, `ingest/`, `analyze/`, `interpret/`, `render/`, `checks/`) while preserving all 14 top-level CLI entrypoints and `plugin.py` at `scripts/` (100% systemd and CLI backwards compatibility); centralized config/root resolution in `skillpaths.py` and updated `check.sh` + `test_code_health.py` to scan subpackages recursively.
- Added typed stage contracts (`domain/wa_contracts.py`: `FocusBundle`, `HeaderViewModel`), unified `attach_context_memory`/`populate_depth_focus` into `interpret/perf_focus_bundle.py`, and replaced mirrored `build_checks._has_strip` with `perf_visuals.header_view_model(ctx)`.
- Promoted domain-neutral `antifatigue.py`, `kpi_strip.py`, and `run_lifecycle.py` into `report-engine/scripts/` (+ `report-engine/tests/test_shared_machinery.py` and `report-engine/SKILL.md` table).
- Added declarative `SectionSpec`/`SectionRegistry` (`domain/section_registry.py`, `render/section_wiring.py`, `tests/test_section_registry.py`) wired into `perf_exec.py` and `plugin.py`.
- Consolidated `website-analysis/SKILL.md` (475 → 171 lines, preserving all 18 required `test_skill_docs.py` headers) and removed legacy stub docs (`site-context.md`, `kinsta-history.md`).
- Proof: `test_refactor_equivalence.py` (0 golden changes), `test_imports.py`, `test_code_health.py`, `test_section_registry.py`, `test_shared_machinery.py`, fresh-context independent review (both blockers + nits resolved), and full `bash check.sh` `ALL GREEN`.

### 2026-12-03 — `lead-investigation` Deep Bug Audit & Full Remediation (Batches 1–5)
- Audited every script, probe, config, gate, chart, renderer, and test suite in `.agents/skills/lead-investigation/` plus shared `.agents/skills/data-engine/scripts/paginators.py`; fixed all 80 verified defects across 5 batches:
  - **Batch 1 (Ingestion & Paginators):** `data-engine/scripts/paginators.py` rejects `isError: true` JSON error dicts instead of returning empty complete chunks; `_bootstrap.py` puts `SCRIPTS_DIR` at `sys.path[0]`; `incidents.py` `all_of_type()`, null `start_date` guards, unrounded `raw_delta >= step`; `aux_sources.py` `_safe_float()`, ad-group aggregation, non-dict month guards, lowercased `source_medium`; `pull_sources.py` `text: None` handling, `_gsc_complete` `StepFailed` capture, non-downgrading `merge_gsc_status` + deduped `truncations`, `assess_raw_truncation(..., require_all=True)`, camelCase `rowCount`, `_compute_monday_since` Tbilisi midnight + `Creation Log` priority, Respond.io `pin_errors` separation, `_merge_source_status(reused_unverified=...)`, `pull_gads` future `ch_since` guard, Monday-aligned `ga4_funnel_weekly`, `parse_file_date` `re.finditer`, and `pull_all` full-reference-window Monday pull.
  - **Batch 2 (Metrics, Reconciliation, Reference & Taxonomy):** `reference.py` mid-month `window_start`/`window_end` clipping, `band=None` when `len(wk_counts) <= 1` or `sd_w == 0`, adjacent-month + `min_month_leads=20` in `category_shifts()`; `taxonomy.py` + `config/{query_taxonomy,page_groups,topic_map}.json` Turkish `İ` (U+0130) folding, KA/AR/ZH script preservation, local 9-digit Georgian `5xx` phone mapping, word-boundary regexes; `reconcile.py` email-safe `HANDLE_RE`, `TG_USER_RE` validation, 1-to-1 consumption + ±14d scoping on Webform rows, `pin_unchecked` fix; `metrics.py` UTC→Tbilisi `parse_created_date`, unified Webform-first `load_monday` dedup (resolved 2 same-day Nov Webform+blank duplicates, shifting `gross_negative_wk` `30.6 -> 31.1`), hardened `_safe_num`/`load_yandex_xlsx`/`load_trends_snapshot`/`parse_latest_website_rum`, `classify_wf_channel` Yandex non-paid + AI query-only matching, `reconcile_respond_io` truncation & `resp_sync_raw_live` baseline args, `gsc_inflection` sign fix, `ymyl_2x2_matrix` fallback, `repeat_events` floor, `known_issues` slice/date scoping, `DAILY_CLIFF` recency + dates, `_is_published_run()` draft filter.
  - **Batch 3 (Stage 1 Probes):** `probes/core.py` empty-month guard; `probes/trend.py` `_slug_id`/`_unique_id`, `:`-free `_ident`, `investigation_open=None` fallback, `_blocked` over-blocking fix; `probes/run_over_run.py` volatile slice keys + prefix-aware `_key()` preventing `TREND`/`SIGNAL` collisions; `probes/paid_search.py` channel-scoped `PAID-GEO-*` IDs, `/wk` dark-Yandex sessions, `_attach_disproved` `name:` keys; `probes/seo_inflection.py` full GSC series + `headline_months` fallback; `probes/organic_funnel.py` clipped `gads_daily`, lag-filtered page rows, total GSC clicks denominator; `probes/query_views.py` lag-filtered sigma, `exp_ctr_at_pos` snippet upside, pre-slice `content_work` filter; `probes/opportunities.py` `PAUSED` exclusion across all 4 Ads screens + `resolved_date`; `probes/ai_search.py` removed silent all-history fallback + `cd/7` denominator; `probes/explain.py` double `KNOWN-` fix; `probes/contribution_tree.py` root residual preservation; `probes/search_terms.py` case-insensitive `_UNTAGGED_CAMPS`.
  - **Batch 4 (Gates, Findings, Plugin & Orchestration):** `findings.py` `canonical_findings_sha256` strips `run_status`, strict `load_findings`, basename `write_receipt`, confined/schema-checked `verify_receipt`; `config/layout.json` fixed invalid `required` on appendix block; `plugin.py` wired `data-engine` into `code_dirs`, loaded `self.layout` + `self.internal`, numeric `KpiSpec.value` callbacks with `_KPI_FORMATS`, findings/receipts/manifest wiring; `audit_gate.py` hardened C2/C3/C8/C9 and C11a–l fail-closed checks + CLI `render_map`; `run_audit.py` validated `start <= end`, deferred `raw_dir.mkdir`, `--draft`-isolated PIN cache, frozen local status on `--reuse-raw`, `presentation_rules.check()` even on `--no-pdf`, atomic publish + stale chart cleanup; aligned `SKILL.md`.
  - **Batch 5 (Charts, Renderer & Test Blind Spots):** `charts.py` fixed right-panel signed channel share math (sums to `±100.0%`), relocated left-panel delta pill to dedicated header band (zero bar overlap), clamped negative `<rect>` heights & neutral-grey non-EN/RU segments, handled empty/zero rows; `render_report.py` paren-depth-aware sentence splitter, `|`-campaign-preserving P1-budgeted `_split_long_clause`, headline-sign-matched `driver_clause`, `DAILY_CLIFF`/HIGH anomalies + `SPOOFED_CPC_JUNK` in Brief, growth-month drop-share guards, `ESTIMATE` `Estimated:` prefix, `_md_cell` Markdown table escaping, `Incident Overlay` RUM/boolean formatting, rendered `RISK-BUDGET-*`/`change`/`ruled_out`; closed test blind spots in `test_stress_acceptance.py` (strict `presentation_rules.check` on frozen Nov + Sep Brief/Full and C11 on Brief `bmap`), expanded `test_audit_fixes.py` (165 tests in `lead-investigation`), cleaned `test_query_views_ai.py`.
- Proof: `ruff check --select F,PLE,E7 .agents/skills/lead-investigation/scripts` clean; `lead-investigation` 165/165 passing; full repository `bash check.sh` `ALL GREEN`.

### 2026-12-03 — `lead-investigation` Full Audit & Hardening (Batches A–D)
- Audited all 30 scripts, 14 probes, 8 JSON configs, and `SKILL.md` across `.agents/skills/lead-investigation/`; verified and fixed bugs across 4 batches:
  - **Batch A (data & crashes):** Fixed Python Unicode `re.IGNORECASE` dotless-`ı` bug in `taxonomy.py` (had misclassified 13,239 EN GSC queries as `"TR"`), Turkish diacritic clustering, bare-origin/fragment `norm_path`, taxonomy config regex overlaps (`page_groups.json`, `query_taxonomy.json`, `topic_map.json`), `metrics.py` single-source-of-truth delegation (`BRAND_RE`/`YMYL_SLUG_RE`/campaign lang `CIS countries`), removed 26-day `gsc_queries_monthly` pull cap with backward-compatible `_window` / `query_days_with_data` lag-aware `/wk` normalisation (`pull_sources.py`, `metrics.py`, `organic_funnel.py`, `query_views.py`), AU9 symmetric Respond.io top-up, `seo_inflection.py` `_ymyl` direction & rollout selection, waterfall chart EN/RU keys/labels/overflow/gains (`charts.py`, `run_audit.py`), and `None` format guards.
  - **Batch B (gates & publish safety):** `pull_sources.py` MCP `isError` / plain-text error detection (`status: "ERROR"`), `--pull-missing` prior-status merge, GA4 `ru_pages`/`by_device` truncation checks & `row_count`, atomic `_save`/`_save_pin_cache`, Monday GraphQL error check + retries, Respond.io `-14400` `pin_cutoff_ts` + contact dedup, date-sorted `assess_local_sources`; `audit_gate.py` fail-closed C10, C11d verification on every attached receipt + canonical source dedup, C11b unresolved `candidate` block, C11c `ALLOWED_LEAF_DEPTHS` + `SIGNAL-` exemption, C11e hyphenated `-lost` fix, C2 signed diff, C3/C4/C5/C6 Glossary stripping & word boundaries, C9 `Yandex Direct` word boundary, C11i/C11k fixes, standalone CLI `--findings`/`--render-map`/`--allow-partial`; `findings.py` safe `verify_receipt`; `run_audit.py` `--reuse-raw` validation & atomic temp-staged Brief `1 / 1` A4 publish; multi-event `FRL_submit_*` repeat-event disclosure.
  - **Batch C (probes & math):** `/wk` normalisation in `source_lang_matrix`, `SINGLE_PAGE_DOMINANCE`, and `organic_funnel._dim_split`; `ads.py` `imp_with_is` cap (`is_pct <= 100%`); `explain.py` `kind == "drop"` & non-tree-dim coverage guard; `contribution_tree.py` `max(base_n, curr_n)` symmetry & residual sibling preservation; `run_over_run.py` volatile-slice stripping & `drop -> ruled_out` resolution; `query_views.py` `"(site)"` double-count fix, Pos 1–2 `target_ctr` upside + View 4 `upside > 0` guard, and weekly calibration carry-forward via `metrics._prior_run`; `organic_funnel.py` zero-overlap `core_camps` clear, Trends dict schema, Layer 5 coverage scaling; `ai_search.py` `curr_m` filtering/weekly division + full-week Spearman; `search_terms.py` safe unwrapping, collision-safe IDs, URL/campaign denominator fix; `trend.py` two-sided p-values, collision-safe ranking IDs, GSC lag filter; `daily_pattern.py` baseline variance in `z_rel`; `opportunities.py` `PAUSED` guard, `0 < conv < 3` bleed coverage, `upside > 0` filter; `metrics.py` zero-filled `detect_watg_step_change`, `continuous_core_weekly` full weeks, `category_shifts` partial-tail/gap-month fix.
  - **Batch D (prose, parsers & hygiene):** `render_report.py` abbreviation-safe sentence split, hyphen-safe `(?<!-)\blost\b`, paren-safe recursive `_split_long_clause`, flat/growth verbs & `"ok"` tiles, `## Verified Gains` in Full Report, Brief opportunity C11e/impact fixes, `SIGNAL` exclusions; `aux_sources.py` linear `users` fallback, `base_m == curr_m` handling, lowercase `source_medium` key, empty `gads_changes` `available: True`; `reconcile.py` `phone_raw` & `t.me/` extraction; `incidents.py` `step > 0` & latest incident; `metrics.py` XLSX cell-ref column mapping / `"-"` safe parse / GA4 date clipping; deleted dead `charts.render_organic_waterfall`; aligned `SKILL.md`.
- Proof: Added `scripts/tests/test_audit_fixes.py` (14 regression tests); `bash check.sh --scope lead-investigation` ALL GREEN across all 12 test suites + 4 repo-wide checks.

### 2026-12-02 — `lead-investigation` Batch 5 (v3 rebuild complete)
- Updated `SKILL.md` to the 3-stage architecture (Stage 1 deterministic probes + organic funnel, Stage 2 bounded drill-down ladder/stop rule/receipts, Stage 3 C1–C11 + dual-hash Spec D) and trend mode.
- Added `expected_findings_20261130.json` and `test_stress_acceptance.py` (Test A Nov replay + planned deviations, Test B Sep growth window, frozen Brief `1 / 1` A4 strict Typst PDF); fixed `≥ 50%` key-coverage guard on CRM sync drop and strict P1/P5/L2/C9 formatting in `render_report.py`.
- Proof: `bash check.sh --scope lead-investigation` ALL GREEN across all 11 test suites (`d0c30d9`).

### 2026-12-02 — `lead-investigation` Batch 4: Stage 2, C11a–l gate & publishing integrity
- `scripts/findings.py` (`findings.json` locked to `metrics_sha256` + tamper-evident receipts), AU12 (`--draft` writes only inside `runs/<ts>/`), AU13 (JSON-only dual-hash Spec D stamp), AU14 ("Mis-tagged" replacing "Spoofed" + run-id/hash footers), findings-driven rendering + `render_map.json` + Brief §5.5 layout, and C11a–l fail-closed gate (`audit_gate.py`).
- Proof: 10 test suites in `check.sh --scope lead-investigation` ALL GREEN (incl. 13 C11a–l negative tests); live-raw draft replay `runs/20261202T115918Z` verified `MD/` untouched and C11a/d–l clean.

### 2026-12-02 — `lead-investigation` Batch 3: Trend mode & Organic Funnel
- Reference baseline & relabel detector (`reference.py`, AU10/AU11), trend mode (`probes/trend.py`, `probes/run_over_run.py`: 4-vs-8-wk trend window, SIGNAL + EWMA, changes, risks, run-over-run).
- Organic funnel (`taxonomy.py`, `config/{query_taxonomy,page_groups,topic_map}.json`, `probes/{organic_funnel,query_views,ai_search}.py`, `AI Assistant` channel, 7 new GSC/GA4 pulls): exact LMDI-I six-factor bridge, Layer 1 demand triangulation, Layer 2 segment SEO + four query views + quick-win subtypes/suppression + calibration, Layer 3 brand/commercial taxonomy (`1.7%` unclassified clicks on live run), Layer 4 AI search (`ESTIMATE`), Layer 5 separate Webform/WA/TG rates + phone-prefix country (A5).
- Proof: 8 test suites in `check.sh --changed` ALL GREEN; live pull & replay `runs/20261202T110259Z` (all 9 sources OK, C1–C10 passed without `--allow-partial`).

### 2026-12-02 — `lead-investigation` Batch 2: Stage 1 probes
- `scripts/probes/` (pure functions over a `ProbeInput` built in `metrics.build_metrics`): contribution tree, daily pattern, CRM sync (reconciled + raw_live lens), demand, SEO inflection, paid search, search terms, six opportunity screens, explained share + `must_explain` (SPECS §2.4–2.7). `metrics.json` gains `headline`, `contribution_tree`, `findings`, `opportunities`, `opportunity_screens`, `explained_share(_pct)`, `must_explain`, `daily_pattern`.
- Proof: 36 tests in `tests/test_probes.py` (positive + falsification per probe, frozen-run replay); live-raw replay `runs/20261202T085752Z` gate passes without `--allow-partial`, explained share `80.5%`.

### 2026-12-02 — `seo/` → shared skill `data-engine`
- Moved the top-level `seo/` folder to `.agents/skills/data-engine/` (skill layout: `scripts/`, `config/`, `references/`, `tests/`, `mcp-servers/`), added `scripts/paths.py` as the only repo/skill root finder (AST guard `test_one_path_root`), moved each data plan into its skill (`seo-analysis/data-plans/`, `seo-post-optimize/data-plans/`; `check_plans` rejects a misplaced plan), moved repo-wide tests + `_runner.py` to top-level `tests/`, deleted `digest.py` (seo-brief retired), added `tests/test_no_legacy_seo_path.py`, renamed the `check.sh` scope `seo` → `data-engine`.
- Proof: every baseline test still passes (per-file counts compared); 25 seo-analysis compute steps replayed from the 2026-11-25-live2 run give byte-identical output before/after; lead-investigation frozen run `20261130T033508Z` gives the same metrics hash `4827c289b393` and identical draft MD.

### 2026-11-29 — Report test suite consolidation & copy-pin gate
- Extended `website-analysis/scripts/tests/test_refactor_equivalence.py` with a whole-report values golden (`fixtures/report_values_golden.json`) covering metrics, criteria, anomalies, layers, meaning archetype, `run_summary`, tile values/statuses, and rendered section IDs (`layout.bodies_of`) with zero wording.
- Added stable `"id": "leads_at_risk"` in `website-analysis/config/methods.json` and wired `perf_anomalies._at_risk_header` to read it (eliminating the duplicate hardcoded header).
- Stripped copy-pinning asserts (literal Markdown table rows, bold spans, headings) across `website-analysis`, `report-engine`, and `seo-analysis`, and consolidated 35 episode-named / copy-pin `website-analysis` test files into 8 behaviour-named suites (`test_beh_*.py`; 69 → 42 files).
- Added AST-based `test_no_copy_pinning_asserts_outside_report_export` in `test_code_health.py` and a 3-layer `How to test` section in `report-engine/RULES.md`.
- Verified both one-line config renames (`Open tasks` in `layout.json` and `Leads at risk / week` in `methods.json`) pass 42/42 tests and full `bash check.sh` `ALL GREEN`.

### 2026-11-28 — Reporting skills hardening (all 35 audit findings, Batches 1–5b)
- **Batch 1 (`6db1e24`):** F1 (`rum_base._ts` accepts `datetime`), F17/F18/F19/F35 prose & chart polish, F24 dead-code removal + `ruff check --select F` in `check.sh`, F27 test/requirements/link fixes (`test_report_polish.py`).
- **Batch 2 (`5443a79`, `specs/reporting-guarantees.md`):** F2 `KpiSpec` + `block_items()` fail-closed KPI audit across plugins, F3 removed post-validation prose injection (`still_open_table`), F6 cross-family fail-closed `prose_review.gate()` with `deepseek-v4-flash` (`max_tokens: 1024`, `thinking: disabled`), F7/F32 placeholder & number-check coverage on `card.title`/`summary.topic`/`done_when`, F22 `runner.build(draft=False)` requires `interp_path`.
- **Batch 3 (`6423353`, `specs/reporting-business-claims.md`):** F4 exact two-Poisson fix verification (14d pre-fix cap, ≥3 post-fix days, `p < 0.05`), F5 `MeaningPacket.red_tiles`/`metric_shifts` + `validate_red_tiles()`, F8 unified Tier-3 `submitted` lead rate + range + Wilson lower-bound `"≥"`, F12 2×MAD weekday noise + visitor-clustered `rate_change_real` (`test_business_claims.py`).
- **Batch 4 (`ae0776c`, `specs/engine-statistics.md`):** F9 exact conditional two-Poisson in `anomalies._rate_row`, F10 pre-filter BH + Bonferroni Wilson `z` in `analytics.residual_peel`, F11 `base_kind` (`pooled_p75` vs `average_of_groups`), F13 deleted unused `empirical_bayes_rate`, F14-engine configurable peel thresholds.
- **Batch 5 (`a00fa85`, `specs/reporting-template-surface.md`):** F14-skill `defaults.json` thresholds, F15 atomic `ok`/`watch`/`bad`/`critical`/`none` migration (rejecting `warn` in new builds; legacy aliases kept in `report.typ` for archives), F16/F36 1-dp formatting, F20 `02 Priority actions`, F21 `kio.file_lock` + atomic `log_store`, F23/F28/F29/F30/F33/F34 (`test_template_surface.py`).
- **Batch 5b:** F25 removed `perf_metrics.py` & `perf_exec.py` re-export facades across 32 callers, decomposed top 4 high-complexity functions (`headline_focus`, `brief`, `convert`, `build_meaning_packet`), F26 renamed 7 history-named test files by behaviour. Verified: 6-skill `check.sh` + `ruff (F)` + `test_code_health.py` `ALL GREEN`; 27 Nov `pbservices.ge` report rebuilt (`build 03539899`, `VALIDATE: ALL PASSED`, Typst PDF exported).

### 2026-11-26 — `website-analysis` execution speed & friction fixes
- Parallelized Step-1 network I/O (`orchestrator.py` via `ThreadPoolExecutor`, `probe_urls.py --workers 6`, concurrent `perf_field.py` PageSpeed fetches), added silent-probe-failure guard (exit `2` when `ok == 0`), capped `kinsta_rpc.sh` npm retries + reused cached `kinsta-mcp@1.0.3`, and added `--brief` compact analyst readout to `perf_placeholders.py` / `build_performance_report.py`. Verified with `test_pipeline_speed_and_frictions.py` (4/4) and `bash check.sh --changed` (`ALL GREEN`).

### 2026-11-26 — RUM beacon v2 columns wired into `website-analysis` (`specs/rum-beacon-v2-columns.md`)
- Extended `rum_base.py` `COLS` from 41 to 46 (`messenger_channel`, `ready_state`, `slowest_pending_host`, `utm_campaign`, `transfer_kb`, with `transfer_kb` in `ZERO_IS_REAL`), added corresponding aggregators in `rum_signals.py`/`rum.py`, and wired report surfaces into `02 Anomalies`, `05 Webform User Experience`, and `09 Appendix`. Verified with `test_beacon_v2_columns.py` and `bash check.sh --changed` (`ALL GREEN`).

### 2026-11-26 — Engine analytics unification (`specs/engine-analytics-unification.md`, `specs/rum-residual-peel.md`)
- Promoted `residual_peel`, `empirical_bayes_rate`, and `weekday_baseline` into `report-engine/scripts/analytics.py`, added generic chart builders (`waterfall_spec`, `segment_gap_spec`, `chart`, `chart_row`) to `report-export/scripts/report_blocks.py`, unified `marketing-analysis` onto `ReportPlugin` (with `compute_click_dropoff`), and fixed healthy-band anomaly severity caps + severely censored lead floors (`≥ N`). Full `bash check.sh` `ALL GREEN`.

### 2026-11-26 — `seo-analysis` Semrush-style dashboard visuals & commercial-utility upgrade
- Added Page-1 North-Star Strip, Position Tracking row (8w rank trend + rank mix), Traffic Overview row, Brand/Language pies, GA4 Channel Lead Efficiency tablechart, 8-week keyword trajectory, wrong-page Core targets, AI-cited landing pages, and Paid-only winners. Verified live on `pbservices.ge` (8-page Typst PDF, `VALIDATE: ALL PASSED`) and `bash check.sh --changed` (`ALL GREEN`).

### 2026-11-26 — Unified `Did not finish loading` methodology & revamped `03 Anomalies` (`specs/rum-unfinished-methodology.md`)
- Computed mutually exclusive 4-state `view_states` (`finished`/`left`/`hidden`/`no_end`) and `unfinished_rate` across all RUM cohorts, added 2×2 cross-anomaly overlap synthesis + survivorship-bias p75 guard, and paired top-5 country/page-type waterfalls side-by-side. Verified with `test_unfinished_methodology.py`, live rebuild (`build 4e52c762`), and `bash check.sh --changed` (`ALL GREEN`).

### 2026-11-25 — Consolidated `seo-analysis` ReportPlugin & Phase B legacy SEO retirement (`specs/seo-analysis.md`)
- Built `.agents/skills/seo-analysis/` (`ReportPlugin` on `report-engine` + `report-export`, weekly + monthly plans, 4 `seo/` engine fixes) and verified live on `pbservices.ge` (71 pipeline steps, cross-model prose review, strict Typst PDF).
- Retired 13 legacy `seo-*` skills & data plans, moved `schema_lite.py`/`number_check.py` to `seo/`, removed `seo/report/`, `seo/orchestrate.py`, `seo/mentions.py`, and `seo/tool-map.md`, and slimmed `seo/resolve.py`.

### 2026-11-25 — Unified readability & prose-style framework (`specs/unified-readability-framework.md`)
- Extracted single-source style rules into `report-engine/config/style_rules.json` + `report-engine/scripts/style_rules.py` (filler, D20 jargon blacklist + per-skill `allow`/`extra`, abbreviation-safe `split_sentences`, R12 dense syntax, R13 exempt labels, limits), shared by `interpret.py` and `readability.py` (via `importlib` without touching `sys.path` or breaking `test_c7_report_engine_never_imports_report_export`).
- Extended `readability.py` to inspect `summary`, `actions`, and `cards` JSON fences for R8/R12, parameterized `max_cols`/`appendix_max_cols` (removing the hardcoded website-analysis 7-col exception), and extended R13 to all non-table/non-fence prose lines.
- Enforced R1–R14 universally in `runner.py` (`readability_checker` required on `build`/`layout_errors`), made `export_pdf.py` and `report_export.export()` strict by default with `--draft`/`--no-strict` opt-out, and aligned `marketing-analysis/scripts/build_report.py` (`01`–`06` headings + strict check).
- Flipped `ReportPlugin.require_prose_review = True` (opt-out) with a default `prose_review_sha()`, and added `prose_review.template_lines()` + `--include-templates --md` CLI mode to `prose_review.py` and `prose_for_review.py`.
- Added `test_style_rules.py` and expanded readability/contract/skill tests; full `bash check.sh` `ALL GREEN`; verified `/tmp` `rebuild.py` on `live-2026-11-25_005434` (`build e23bf1f4`, `VALIDATE: ALL PASSED`, clean strict PDF export).

### 2026-11-25 — Whole-report brevity hard gates R11–R14 & typography/jargon fixes (`specs/report-brevity-gate.md`)
- Removed wide `tracking: 0.1em` from `#ui-summary` mixed-case label in `report-export/scripts/themes/report.typ`.
- Added whole-report structural readability gates R11–R14 to `report-export/scripts/readability.py` (body + appendix, quotes + italic notes: ≤ 1 sentence / ≤ 25 words, no semicolon/arrow/`=`/nested-paren dumps, no repeated note label prefixes, ≤ 1 note per table) and wired them as hard failures in `website-analysis/scripts/validate_performance.py`.
- Preserved 1-decimal floats in `interpret._fmt()` (`2.0 s`), banned `pXX`/`percentile` in Insight Cards too (`interpret._check_text()`), and widened `vocab.py` plain-percentile matching.
- Cleaned all 37 R11–R14 violations across `website-analysis` templates (turning `How the counts connect` into a table, moving cache/closure definitions to `GLOSSARY`, dropping repeated `Counted:` and defensive footnotes); full `bash check.sh` `ALL GREEN`, live 24 Nov PDF rebuilt (`build 75d89019`, `VALIDATE: ALL PASSED`, visually verified).

### 2026-11-25 — Direct HTTP & subagent transport for prose review (`specs/prose-review-transport.md`)
- Added stdlib-only direct HTTP REST transport (`call_http` for OpenAI-compatible and Gemini dialects via `credentials.py`) to `report-engine/scripts/prose_review.py` and configured fast HTTP reviewers (`deepseek-chat`, `gemini-2.5-flash`, `timeout_s: 35`) ahead of `pi` CLI fallbacks in `report-engine/config/reviewer.json`.
- Added `--record --reviewer <model> [--input <path>]` to `website-analysis/scripts/prose_for_review.py` for interactive cross-model subagent reviews (`outcome: "subagent"`, hash-verified by `prose_review.gate()` and displayed by `prose_review.label()`), and updated `--probe` to handle both HTTP and CLI entries.
- Added tests (`test_prose_reviewer.py`, `test_prose_review.py`, `test_prose_review_gate.py`), passed `bash check.sh --changed` (`ALL GREEN`), and verified live `--probe` and `--record` on `live-2026-11-25_005434`.

### 2026-11-25 — Final 4 micro-polish fixes & re-authored 24 Nov live report (`website-analysis`, `report-export`)
- Aligned Page 1 `01 Summary` verdict with `02 Top actions` (`perf_antifatigue.summary_verdict_label`, `perf_exec.summary`) so gated low-impact signals report as `Watch · N low-impact signals to triage in appendix · M ongoing tracked` rather than `Action needed`.
- Split `perf_visuals.trajectory_chart` into a compact side-by-side `row` of independent `line` charts when both abandon rate and origin cache miss have ≥ 3 days of real data, omitting sparse (< 3 day) cache-miss series.
- Kept short summary tables (≤ 4 body rows) intact in `report-export/scripts/themes/report.typ` (`breakable: rows.len() > 4`), preventing orphaned `Total` rows.
- Unified `perf_rum_section._slow_loss_lines` wording to `est. < 1 form submission` / `est. up to N form submissions`.
- Re-authored `runs/live-2026-11-25_005434/perf_interpretation.json` (delta-first headline, anti-repetition summary, Paid in-app 2.9% vs regular 3.4% browser finding), ran `prose_for_review.py`, added regression tests (`test_audit_fixes.py`, `test_md_to_typst.py`), passed full `bash check.sh` (`ALL GREEN`), and regenerated & visually verified `report_pbservices.ge_live_website-analysis_20261124.pdf` (`build b7ff9a1f`, 16 pages).

### 2026-11-25 — Post-refactor audit fixes (`website-analysis`, `report-export`, `marketing-analysis`)
- Fixed `depth.cache.overall` schema mismatch across `perf_common.cache_counts()`, `perf_visuals.py` (`north_star_strip` `Origin cache HIT` tile + HIT% delta/sparkline, `trajectory_chart` cache-miss series + real Kinsta event labels + `None` gap preservation, `segment_gap_chart` symmetry), and `build_performance_report.run_summary`.
- Fixed `rebuild.py --out` so explicit `--out` writes PDF beside `--out` (`pdf_sibling`) without publishing into live `~/Documents/Reports/` with today's UTC date.
- Fixed `perf_history._roi_row` small-improvement mislabeling, `{dot:warn}`/`{badge:warn:new}` green rendering, dangling `Action N` badges in `perf_cards.py`, and `_burst_is_routine` truncated-URL/multi-IP labeling in `perf_appendix.py`.
- Added native `show_owners` to `ui-actions` in `report.typ` + `report_blocks.actions`, removed the broken regex patch in `marketing-analysis/scripts/build_report.py`, and updated `marketing-analysis/scripts/metrics.py` for unified `website-analysis` filenames.
- Added `none` gap handling to `report.typ` `line-chart`, fixed `7-day median` header clipping in `md_table_layout.py`, promoted `Slow paid landing pages` / `Where signals converge` to sticky `####` headings, removed dead functions (`_page_load_lines`, `card_logs_appendix`, `recurrence_table`), and updated `SKILL.md` drift.
- Added regression tests (`test_audit_fixes.py`, `test_layout_fixes.py`, `test_marketing_analysis.py`), passed full `bash check.sh` (`ALL GREEN`), and regenerated live `report_pbservices.ge_live_website-analysis_20261124.{md,pdf}` (`build 8a29aad4`, 17 pages).

### 2026-11-25 — `website-analysis` cohort-weighted form impact, action gating, glanceable appendix, and mu-plugin retirement (owner-directed)
- Cohort-weighted form-submission impact (`rum_forms.py`, `rum.py`, `perf_common.py`, `perf_anomalies.py`, `perf_actions.py`, `build_checks.py`): added `by_device`/`by_country`/`by_page_type` confirmation breakdowns and hierarchical `cohort_lead_rate()` (cohort `views >= 100 & confirmations >= 5` → dominant source → site baseline), labeled honestly as `"Est. form submissions at risk"`.
- Minimum-impact gating for `02 Top actions` (`perf_actions.py`, `config/defaults.json` `capacity.min_action_pct: 0.5`, `references/performance-analyst.md`): trivial server-only noise (`< 0.5%` worker capacity, zero visitor impact) is no longer promoted to fill 3 slots.
- Glanceable Appendix (`perf_appendix.py`, `access_appendix.py`, `build_performance_report.py`, `perf_history.py`, `perf_rum_section.py`): added 3-column Promote/Demote `Routine server checks` table (quiet Kinsta events, 0-external `Requests > 3 s`, single-IP/probe `Worker peak`, blocked scanner 403/404 paths); rolled up scanner probes in `Status codes and errors`; split `Signals` into 6-col `New signals` and compact 4-col `Tracked signals`; retired `Page load metrics` and moved `FCP` + `50% / 75%` load onto existing RUM tiles.
- Retired diagnostic mu-plugin: deleted `config/signals/diagnostics.json`, removed its 4 signal mappings from `config/findings-map.json`, and cleaned mu-plugin wording from `perf_analyze.py`, `signals.py`, `focus.py`, `perf_exec.py`, and `references/performance-rules.md` (zero mu-plugin bullets in `Limits of this report`).
- Verified with unit/regression tests, `bash check.sh --changed` (`ALL GREEN`), and visual PDF inspection of rebuilt `pbservices.ge` report (17 pages, `VALIDATE: ALL PASSED`).

### 2026-11-25 — `website-analysis` & `report-export` PDF bugs, data consistency, and summary polish (owner-directed)
- `perf_visuals.py` (`trajectory_chart`): deduplicated points to one per UTC report day (`YYYY-MM-DD`, preferring latest run), sorted chronologically, stopped falling back to `checked_at` timestamps, and normalized `cur_day` from `period.day`/`period.start`/`window` so x-axis labels are always unique `DD Mon` (`18 Nov`–`24 Nov`).
- `report-export/scripts/md_table_layout.py` (`column_specs`): reserved fixed `pt` width for short-value columns with longer header words (`Confidence` on 5+ column tables) while keeping at least one `fr` column so tables never clip headers past the right border.
- `report-export/scripts/themes/report.typ` (`line-chart`): separated value-pill placement into a cross-series pass checking `|i - j| <= 1` and offsetting colliding pills upward cleanly near the plot floor (`h - pad-b - 13pt`).
- `access_appendix.py` (`beacon_delivery`): added an `Other internal paths` row and `**Total**` row when non-receiver internal paths exist, reconciling p18 (`2,502` total, `17` missing) with p17 `How the counts connect`.
- Typography & formatting: added thousands commas to RUM view counts in `perf_rum_section.py`; capitalized the PageSpeed comparison footnote and unified `1.8 s` spacing in `perf_common.py`; removed emojis from `config/bots.json` `categories` and `log_classify.py`.
- `references/performance-analyst.md`: required `01 Summary` to lead with what moved vs. prior period and label persistent open findings as ongoing/tracked; required Paid abandon actions to investigate in-app browsers & landing-page mix when Paid origin cache hit ≥ Organic and in-app share is elevated.
- Verified with targeted regression tests, `bash check.sh --changed` (`ALL GREEN`), and visual inspection of rebuilt `pbservices.ge` PDF (`build fff21dcb`, 18 pages, `VALIDATE: ALL PASSED`).

### 2026-11-25 — `website-analysis` & `report.typ` report copy and layout refinements (owner-directed)
- Shortened `perf_exec.header` `meta` to a one-liner with bold current day (`**<day>**, full day (UTC) · compared with <prev> · <N> requests · visitor figures <range> (<days> days)`), dropping the parenthetical `previous_note` and beacon post suffix.
- Wrapped `ui-actions` owner (`👤 <owner>`) in `box(...)` in `report-export/scripts/themes/report.typ` so emoji and owner name never split across lines.
- Named the Key metrics trajectory chart after its plotted metric (`"7-day abandon rate trajectory"` in `perf_visuals.py`) and combined single-series legend + `unit` onto one line (`#lbl · #unit`) in `report.typ`.
- Updated `perf_form_section.py` form-check note to `"Validation warning mostly on **<Name>** field."`, renamed RUM cards `"Core Web Vitals pass (custom)"` → `"Core Web Vitals pass"` (`perf_rum_section.py`, `perf_appendix.py`) and `"Left before page load completed"` → `"Left before page loaded"` (`perf_rum_section.py`, `build_checks.py`), and updated corresponding test expectations.
- Updated `perf_report.py`: `change_table` heading now reads `**Previous run: <prev_day> → Today <curr_day>**` with the `**Units.**` footnote removed; Origin cache table splits `BYPASS` and `EXPIRED` into separate columns (`readability.py` R5 allows 7 columns in appendix tables, 6 in body).
- Verified with `bash check.sh --changed` (`ALL GREEN`) and `rebuild.py` on `runs/live-2026-11-25_005434` (`build 164e5b7a`, `VALIDATE: ALL PASSED`, Typst PDF exported).

### 2026-11-24 — Renamed `kinsta-logs` skill to `website-analysis`
- Moved `.agents/skills/kinsta-logs/` to `.agents/skills/website-analysis/` (`SKILL.md` `name: website-analysis`) and renamed `config/systemd/kinsta-logs-pull.{service,timer}` to `website-analysis-pull.{service,timer}`.
- Renamed skill-level constants, env vars, and classes (`KINSTA_LOG_OUTPUT_DIR` → `WEBSITE_ANALYSIS_OUTPUT_DIR`, `KinstaPlugin` → `WebsiteAnalysisPlugin`, `_KinstaBuildPlugin` → `_WebsiteAnalysisBuildPlugin`, `kinsta-logs` → `website-analysis`), preserving Kinsta API/MCP names (`KINSTA_API_KEY`, `KINSTA_COMPANY_ID`, `kinsta_api.py`, `kinsta_rpc.sh`, `.mcp.json` `kinsta`).
- Updated consumers and gates: `check.sh` (`--scope website-analysis`), `marketing-analysis/`, `report-engine/`, `report-export/` (`config/email.json`, `SKILL.md`, `references/charts.md`, `tests/test_report_paths.py`), `seo/tests/`, and `seo-technical/SKILL.md`. Left historical `specs/` and `docs/` untouched.
- Removed unused `tavily` server and `web.search`/`web.extract` capabilities from `seo/capabilities.json`, `seo/tool-schemas.json`, `.mcp.json.example`, `seo/data-plans/` (`seo-ai-visibility.json`, `seo-content-brief.json`), docs, and tests; regenerated `SKILL.md` blocks and `seo/tool-map.md`.
- Verified: zero remaining `kinsta-logs` and `tavily` matches via `rg` (excluding `.git/`, `specs/`, `docs/`); full `bash check.sh` `ALL GREEN`.

### 2026-11-24 — 3-skill review fixes & engine/delivery ownership cleanup (`specs/report-engine-ownership-and-delivery-config.md`)
- **Bugs & statistical accuracy:** fixed `register.py` dropping `rules_out` on Sheet import; removed duplicate helpers and aligned `extract_sha256` register fallback in `prose_for_review.py`; deduplicated `abandoned` events per `view_id` in `rum.py`/`rum_slices.py`; aligned `anomalies.py` visitor-tested severity floor and pooled q75 time baseline; removed tracked `report-export/scripts/logo-pbs-logo.png`, stale lead-gate doc in `components.md`, and `0600` script permissions.
- **Ownership & plug-and-wire:** moved `config/reviewer.json` and `references/prose-review.md` into `report-engine/`; wired `require_prose_review` / `prose_review_sha` into `ReportPlugin` and `runner.build(..., draft=False)` (removing the manual gate call from `build_performance_report.py`); added per-site `report-export/config/sites/<site>.json` override merging in `send_email.py` with `pbservices.ge.json`.
- **Verified:** added tests in `test_register.py`, `test_rum.py`, `test_anomalies.py`, `test_plugin_contract.py`, and `test_send_email.py`; `bash check.sh --changed` `ALL GREEN`.

### 2026-11-23 — New `marketing-analysis` skill
- Added standalone `.agents/skills/marketing-analysis/` (`SKILL.md`, `config/sites/pbservices.ge.json`, `scripts/monday_client.py`, `scripts/metrics.py`, `scripts/run_analysis.py`, `scripts/build_report.py`, `scripts/tests/test_marketing_analysis.py`) following `website-analysis`'s Orchestrate → Analyze → Build architecture.
- Computes Monday.com deduplicated leads (CSV baseline + live GraphQL API), monthly/weekly/daily splits, `% change`, structured `website-analysis` JSON health metrics, Yandex/Trends drop-in export freshness, and optional MCP snapshots once into `metrics.json`, then builds golden-standard MD + Typst PDF via `report-export`.
- Registered `marketing-analysis` in `check.sh` (own scope + correlated consumer of `report-export`), verified live end-to-end run on `pbservices.ge` (`~/Documents/Reports/pbservices.ge/marketing-analysis/`), resolved all 8 independent-review findings with tests, and passed full `bash check.sh` (`ALL GREEN`).

### 2026-11-23 — Kinsta performance report conciseness (`specs/kinsta-report-conciseness.md`)
- **Main body trimmed (8 → 6 pages on 22 Nov run):** 1-line RUM tile drivers, inline `Slow exits (> 5 s)` callout, drop standalone `Mobile vs Desktop` when `Paid × Device` exists, 1-line PageSpeed footnote (`perf_rum_section.py`, `perf_common.py`); Webform UX drops duplicate `Started typing`/`Clicked submit`/`Forms sent` tiles, consolidates caveats, drops duplicate `Form check failed` bullet (`perf_form_section.py`, `build_checks.py`); Anomalies drops page-1 statistical preamble and duplicate beacon warning (`report-engine/scripts/anomalies.py`, `perf_anomalies.py`); Server events condensed to 1 line (`perf_server_events.py`); Insight cards move `FROM THE LOGS` tables to Appendix `### Insight log evidence`, drop `Evidence:` footer and 5th confidence badge (`perf_cards.py`, `perf_exec.py`).
- **Appendix compacted (14 → 13 pages; 22 → 19 pages total):** collecting correlations collapsed under `**Still collecting**`, 28d join table suppressed until 28 days exist, `Paid landing pages` merged into `Pages by traffic` (`perf_correlation_section.py`); 95% CIs inlined into anomaly tables (`report-engine/scripts/anomalies.py`); JS errors Counted/Not counted merged & uniform JS groups table dropped (`perf_appendix.py`); single-IP/single-URL bursts collapsed to 2 lines (`perf_report.py`); Glossary entries tightened to 1 line (`perf_appendix.py`).
- **Verified:** updated 12 test files, `bash check.sh --changed` ALL GREEN, and rebuilt the 22 Nov run to `/tmp/test_concise_report.pdf` (19 pages, zero R2 readability warnings).

### 2026-11-22 — Tier 1/2 follow-up hardening + perf_exec split + scoped gate
- **Scoped repo gate (`check.sh`, `AGENTS.md`):** added `--changed` and `--scope <kinsta|report-engine|report-export|seo-post-optimize|seo|all>` so skill edits run only their own tests and correlated consumers (~20 s instead of ~76 s).
- **Paired LCP denominator (`rum.py`, `perf_rum_section.py`):** added `pair_lcp_p75_s` on the exact `timing_n` paired subset and displayed it in `_landing_timing_notes`.
- **Paid form-start rate with Wilson CI (`rum.py`, `perf_rum_section.py`):** added `paid_form_rate`, `paid_form_wilson`, `org_views`, `org_form`, `org_form_rate`, `org_form_wilson` to `paid_paths`, displayed `Paid form starts (95% CI)` plus an organic comparison note on pages with 20+ organic views.
- **`rules_out` populated + documented (`SKILL.md`, `references/performance-analyst.md`, `findings.json` `#19`):** documented the optional `Rules out` Sheet column and populated `rules_out` on `#19` (edge cache warming).
- **Real non-draft E2E test (`test_review_hardening.py`):** extended E2E test to run a real analyst `perf_interpretation.json` through build → validate → strict PDF export, plus a negative `ruled_out_mismatches` test.
- **Split `perf_exec.py` (1,214 → 696 lines):** extracted `perf_actions.py` (action ranking/rendering/due badges) and `perf_appendix.py` (appendix tables, count bridge, data sources, PHP work table, glossary), re-exported in `perf_exec.py` for full backwards compatibility.
- **20 Nov & 21 Nov reports:** migrated 20 Nov `perf_interpretation.json`, italicized the indicative sample note in `perf_common.py:292` (cleared R10), rebuilt both reports cleanly with `--strict` PDF export (`ALL GREEN`).

### 2026-11-22 — 5-phase external-review plan (website-analysis, report-engine, report-export)
- **Phase 1 (Integrity gates):** added `rules_out` header in `report-engine/scripts/register.py`,
  `ruled_out_mismatches()` and `confidence_mismatches()` in `website-analysis/scripts/build_checks.py`, broadened
  `PHP_COST` to match workers/concurrency/requests-at-once, prevented `card_confidence()` from emitting
  `"cause likely"` alongside a cause-asking open question, added `iso_timestamp_mismatches()` in
  `report-engine/scripts/report_checks.py` (wired into `runner.build_problems`), formatted `started_since` as
  short dates (`_short_date`), and switched JS error truncation to word boundaries (`_word_trunc`, `page_line`).
- **Phase 2 (3-minute scannability & plain English):** added deterministic R7–R10 gates in
  `report-export/scripts/readability.py` (paragraph cap, sentence length + filler blacklist, body prose word
  budget, bold-anchor check), enabled in `export_pdf.py`; added filler/sentence-length rejection in
  `report-engine/scripts/interpret.py`; tightened `_slow_loss_lines`; added deterministic `claim_skeleton()` in
  `perf_cards.py`; updated `report-export/references/prose-review.md`.
- **Phase 3 (Engine boundary & cohesion):** removed `report-engine`'s import of `report-export` (`runner.py`
  now requires `dashboard_checker`, guarded by `test_c7_report_engine_never_imports_report_export`); routed
  `build_performance_report.py` through `runner.build()` via `_KinstaBuildPlugin` lifecycle hooks; extracted
  `website-analysis/scripts/perf_cards.py` from `perf_exec.py`.
- **Phase 4 (High-value joins):** added 2×2 `paid_device_split` with 95% Wilson ranges in `rum.py` and
  `_paid_device_table()` in `perf_rum_section.py`; added Kinsta activity markers onto trend charts via
  `perf_report.chart_events(..., events=...)`.
- **Phase 5 (Export cleanup):** made untitled table after a paragraph a `ValueError` hard stop in
  `md_to_typst.py`, shared `_is_dense()` across markdown tables and `_tablechart`, deleted unused `table-chart`
  from `report.typ` and `md_to_typst.py`, replaced `abs(hash(src))` with `sha1` requiring `figures_dir`, and
  made unknown chart types fail export.
- Added 9 tests in `test_review_hardening.py`, updated `rum_summary_golden.json` (`paid_device_split` key),
  verified `bash check.sh` → `ALL GREEN`.

### 2026-11-22 — senior review hardening (website-analysis, report-engine, report-export)
- **Phase 1 (Determinism & window honesty):** deterministic sort tie-breakers across `rum.py`, `rum_forms.py`,
  and `perf_anomalies.py` (verified byte-identical under `PYTHONHASHSEED` 1/42/99999); `Paid landing pages`
  now labels `Paid views (7d)` and separates 24h origin cache into its own note.
- **Phase 2 (Correlations & last metre):** added country paid/organic/top-path stratification (`_country_mix_notes`),
  joined `Site errors` + `Form starts` into `Paid landing pages` (keeping ≤ 6 columns for R5), added
  sample-gated (`n >= 50`) TTFB / render-delay / main-element decomposition (`_landing_timing_notes`), added
  `compound_landing_issues` for pages where ≥ 2 independent signals converge, and extended server tile
  sparklines (`perf_common.py` + `build_performance_report.py`) to `Origin cache miss` and `Page 404s`.
- **Phase 3 (Executive polish):** added optional `profile.form_fields` mapping (`_field_label`) for Webform
  Opportunities, passed `repeat_note=False` to `_mark_tiles` on RUM tiles (retaining `warn` downgrade without
  repeating the prefix 6×), and normalised repeated whitespace/newlines in `_cell()`.
- **Phase 4 (Modularity & plugin contract):** extracted `website-analysis/scripts/perf_anomalies.py` and
  `website-analysis/scripts/rum_forms.py` with full re-exports; added `before_render` / `after_write` hooks to
  `report-engine/scripts/report_plugin.py` and `dashboard_checker` to `runner.py`; collapsed 3× `KinstaPlugin`
  instantiations in `build_performance_report.py` to one instance; removed stale `kinsta-*` comments from
  `report-engine` and `report-export`; updated `contract/README.md`, `prose-review.md`, and `check.sh`.
- Added `website-analysis/scripts/tests/test_review_hardening.py` (9 tests) and updated `rum_summary_golden.json`
  for the new country/page/paid_paths fields. `bash check.sh` → ALL GREEN.

### 2026-11-22 — review of the website-analysis / report-engine / report-export refactor (owner-directed fixes)
- **Anomaly family correction was inert** (`report-engine/scripts/anomalies.py`): `_rate_row()` dropped a row at
  `p >= max_p` *before* `detect()` ran `_bh()`, so the q-value was computed over the survivors only and could
  never remove one (at rank m of m, `q = p_max < max_p`); the appendix legend still claimed "under 1% chance
  after correcting for the number of groups tested". The p gate is gone — every tested row keeps its p, `_bh`
  sees the whole family, then the q filter applies. Demo that drove it: 1,000 tests, 40 rows at p 0.004–0.008 →
  honest q 0.204, shipped q 0.008. New test `test_the_chance_cut_is_applied_after_the_family_correction`
  (TH p 0.002 survives alone, is dropped beside five mild groups).
- **Our LCP was graded in Google's milliseconds** (`website-analysis/scripts/perf_common.py google_compare`): 4.4 s
  compared against the LCP band `[2500, 4000]` always read "good", so a poor page printed green. The bands now
  default to `value_bands` (`lcp_s`/`inp_ms`/`cls`) — one source for the thresholds — and `config/defaults.json`
  lost its duplicate `google_compare.bands`. Test `test_our_lcp_is_graded_in_seconds_not_google_milliseconds`.
- **A page's error rate could exceed 100%** (`rum.py`): views counted started rows, errors the js_error row's own
  path. Errors now join back to the page the view started on (fallback: the row's path). Test
  `test_a_script_error_counts_on_the_page_the_view_started_on`.
- **Other website-analysis fixes**: `unlinked` counted started rows, not views without a view id (a beacon retry
  inflated it; the 21 Nov real run read 33); `MIN_FORM_STARTS` no longer doubles as the leaver floor
  (`MIN_LEAVERS = 5`); the busiest-page note fires only when form tracking reached `enough` (it claimed "no form
  start came from it" on a site with no form events); the speed chart is titled "Form start rate by load time"
  (its denominator is views with a load time, not all views); the pages table prints `(n = …)` beside LCP and
  "—" rather than "n/a". Real 7-day run re-rendered: PDF 150 KB, both tables and notes correct.
- **report-export**: a pending table note now uses the theme's `#table-note` (was raw `8.5pt` + `#555555`, with
  the symbol imported but unused); `ui-quote` lost `sticky: true` (a long quote could not break); `table-chart`
  uses the report palette (`head-fill`/`zebra-fill`/`navy`/`table-rule`) instead of a second set of colours;
  an unknown chart `type` warns in both `chart` and `tablechart` blocks; data-URI logos are named by `crc32`
  (they used `hash()`, salted per process); the converter warns when a table follows a plain paragraph (the
  theme deliberately adds no margin above a table); `references/charts.md` and `references/components.md`
  updated. `tests/test_layout_geometry.py` had been mutating `ui-quote`'s `below: 6pt` instead of the block
  title — it now removes `block-title`'s `below: 9pt` and measures the table moving 9 pt while the title stays.
- Site profile `config/sites/pbservices.ge.json`: the reformat (2 → 1 space, no trailing newline) reverted to
  HEAD's bytes plus the one real addition (`plain_findings` 19/29). Untracked `logo-pbs-logo.png` deleted;
  `logo-*.png` ignored. `bash check.sh` → ALL GREEN. No spec: the owner directed the fixes.

### 2026-11-11 — website-analysis report consistency (spec `specs/kinsta-report-consistency.md`, approved)
- `perf_correlate.parse_cache_log` drops `::1` rows, the rule `log_classify.analyze_cache_log` already
  applied: the Origin-cache table went 990 → 946 requests and 43.0 → 40.4 % not served, and now matches the
  appendix pie, which read the same log through the other parser.
- `access_appendix.attack_security` sorts by request count, so a 1-request 500 is no longer called "the
  largest refusal" while 403 carries 78; `_n()` writes "1 request" / "1 client"; `perf_exec`'s Server-errors
  tile does the same.
- `build_performance_report.access_context_path()` falls back to `<stamp>_context.json` when the state file
  has no `context_path`, so the orchestrator's draft build no longer dies on `os.path.exists(None)`.
- Tests: `test_cache_log_skips_localhost`, `test_attack_security_names_the_largest_code`,
  `test_singular_counts`, `test_one_server_error_is_written_in_the_singular`,
  `test_access_context_without_state_key`; `test_cache_ratio` expected value corrected (4 → 3) and its
  BYPASS case moved to a real client IP. `bash seo/check.sh` → ALL GREEN.
- Report for the 10 Nov 11:52 → 23:16 UTC window rebuilt and re-exported; the register kept 7 runs (the
  same window replaced, not added).
- **Plain and precise prose rule, D20** (owner, 2026-11-11, after four corrections): a **blacklist, not a
  whitelist**. Two rules for the headline, summary points and action lines: never a verdict without a number
  ("the server stayed fast"), and never the terms that mean nothing outside a monitoring tool — `pXX`
  (`p50`/`p95`/`p99`), "percentile". Everything else is allowed by default (404s, 5xx, HIT/MISS/BYPASS,
  PHP workers, PHP seconds, TTFB/LCP/INP/CLS all read fine); only the owner adds a term to the blacklist.
  **Cards and tables are exempt.** Added to `SKILL.md`, `references/performance-analyst.md`, D20 in
  `references/conciseness-directives.md` (check: blacklisted term, headline verdict, or a summary point with no
  number) and the `analyst-rules.md` checklist. The 2026-11-11 report's prose was rewritten and re-exported.
- **Shape and topic rules** (owner, 2026-11-11): every cost must state whether it was bursty or steady and how
  concentrated it was (one client vs many), and the summary topic must name the subject ("404s", "Server
  capacity") instead of a label ("Busy spells", "Capacity unseen"). `signals.access_detail` now carries
  `minutes` (busiest, active, top10_minutes, top10_share) and `top_client` (ua, requests, share, distinct_ips),
  computed from rows already stored; `test_depth.py::test_access_detail_states_shape_and_concentration` guards
  it. Prose rules added to `SKILL.md`, `performance-analyst.md`, D20 and the checklist. The 2026-11-11 report
  now reads "404s came in bursts — 10 minutes held half of them — ... 82 % from one browser-like client on 140
  addresses".
- **From-the-logs block** (owner, 2026-11-11): the card evidence now opens with the user-agent and its share
  ("529 (82 %)"), then the busiest clients and the distinct count, then URLs and referers — so "one client or
  many, and who?" is answered at the top. A client is named only when it sent ≥ 3 requests and ≥ 25 % of them;
  otherwise the row reads "no single client". The audit label `browser` became `browser-like`, because that
  class means "browser user-agent, network not checked", not proof of a person. TTFB prose now states the
  measured range ("inside Google's 0.8–1.8 s needs-improvement range") instead of the judgement "outside the
  good band".
- **PageSpeed naming** (owner, 2026-11-11): the report uses **PageSpeed Lighthouse** for the lab test and
  **PageSpeed CrUX** for the real-user data, everywhere — prose, tiles, coverage table and cards. They are the
  owner's house terms, chosen over Google's "Lighthouse" and "Chrome UX Report", and must not be "corrected"
  back. Implemented in `perf_exec.tiles`, `perf_analyze`'s coverage row, `SKILL.md`, `performance-analyst.md`,
  D20 and the checklist; `test_actionable.py::test_pagespeed_names_on_the_tiles` guards it. `CrUX` was removed
  from the D20 blacklist, since it is now part of the approved name.

### 2026-11-09 — SEO report visuals (spec `specs/seo-report-visuals.md`, approved; both phases)
- `seo/series.py` (compute: daily, ai-daily, pagespeed, backlinks; schemas in computed-schemas.json); new steps in
  the audit, brief, content-refresh, ai-visibility, technical and backlink-check plans.
- `seo/report/visuals.py`: tiles ("📊 Key numbers" after the verdict) and charts for 11 reports, each chart placed
  after the section whose heading names its topic, else "📈 More charts"; numbers only from `computed/`.
- report-export: line charts label only peaks above 31 points (`pointLabels`); 4 tiles as 2 × 2.
- Checked on the real audit (2026-11-05) and brief (2026-11-09) runs: validate_report passes; daily clicks sum
  15,773 = computed totals. Tests: `seo/tests/test_report_visuals.py` (10).
- Row cache (`core_io.load_rows`) keyed by a hash of the file's bytes, not mtime+size: a same-size rewrite in one
  timestamp tick was served stale (test `test_compute.py::test_a_same_size_rewrite_…`). `seo/README.md`: the
  knowledge-folder link is now a plain path. Gate ALL GREEN in the VM (copy of the repo).

### 2026-11-09 — external review: remaining items
- `default_environment` read via `orchestrator.resolve_env` (--env, else config, else live); "pending" → Keep only
  for the script's placeholder cell (`build_report.resolve_bot_verdicts`).
- website-analysis SKILL.md: the 18-section contract in order (added Requires, Data Sources, Workflow, Determinism, Output,
  Fallbacks, Pending Data Sources, Related / Delegation); `{ts}_context.json` / `context_path`. report-export:
  "## Scope". `seo/tests/test_skill_docs.py` now checks both skills (headers and order).
- Management report: performance block as tables with units (criteria + key figures); header counts as a table;
  emoji on every `##` section (PART 1/2 dividers stay H1, the validators split on them).
- SEO reports: `seo/report/headings.py` gives every section `## <emoji> Title` (builder and validator share it);
  coverage lines with bold topics; long "missing" lists as a table. Charts in SEO reports: not added.
- Delivery check: `report-export/scripts/readability.py` (R1 emoji headings, R2 "·" runs, R3 hint) run by
  `export_pdf.py`; `--strict` fails on R1/R2. Gate compiles it and `report_blocks.py`.
- Gate on a copy in the VM: only `test_repo_links` fails (knowledge folder not mounted there).

### 2026-11-09 — external review fixes (management report, clocks, Sheet key, PDF title)
- Response time: `log_classify` uses the shared parser; `rt` = total time for every request, `php` = PHP time;
  no `> 0.001` filter. Average, slowest list and HIT/MISS use total time; bottlenecks use PHP time; tables
  name both columns. Today's run: average 0.075 s total (was a PHP/total mix).
- Error log outside the access window → one "Different periods" sentence under Time Period.
- Management report file name in UTC; `metric:stalls` counts stalls, not long requests; Sheet token failures
  (openssl, Google refusal) → `SheetUnavailable`; PDF title defaults to the report's first heading.
- Tests: `website-analysis/scripts/tests/test_review3_fixes.py` (6), `test_export_pdf` default title.

### 2026-11-09 — second readability pass; first run with real-user speed
- Header: logo + title only; standard traffic-light status colours; confidence badges coloured (high green,
  medium amber, low red); Observation and Still unknown stacked; tiles: value line, then target · trend,
  sparkline beside the value, fixed height 132 pt; "Peak Concurrent Requests / N of M Workers Used" (owner wording).
- Headline rule: objective wrap-up, the build refuses a reassuring opening ("All…", "Everything…", "No issues…").
- Converter fix (report-export): a text value starting like markup ("= last run") rendered as a heading.
- Run to 09 Nov 03:23 UTC with PageSpeed (key in .mcp.json `search-console` env): CrUX LCP 2.0 s, INP 165 ms,
  CLS 0.00, TTFB 1.19 s (needs improvement). Sheet import unavailable in the VM (service-account file path).
- /null requests: 37 of 38 in two windows from Meta's crawler, referer = the page; cause not known.

### 2026-11-09 — readability pass (owner request); rule for all reports
- report-export SKILL.md + references/components.md: "Readability rules (every report, every skill)".
- Dashboard: `## 📋 Summary` heading (no label in the box), bold topic per summary point (schema v2 `topic`,
  required), data coverage as a table, "Findings details" → "💡 Insights", FROM THE LOGS as tables (card `logs`),
  Next step / Done when on separate lines, owner after the badges, larger tile titles, logo
  (`config/sites/pbs-logo.png`). Appendix: Peak burst removed; Analyst leads + Signals + Candidate findings →
  one "Log patterns" table; "Closed findings that came back" with URL counts; plain names in Load by finding;
  10 slowest requests when none is over the threshold.

### 2026-11-09 — findings made actionable (owner request)
- Cards get a FROM THE LOGS block generated from each cited signal's `detail` (signals.access_detail: URLs with
  counts, statuses, via-PHP split, clients, who, referers, source page = same client's page loaded just before).
- Every number in the analyst file must be in the data its sentence cites (`perf_interpret.check_numbers`,
  `facts_v2`); the build refuses otherwise. The validator refuses a card that cites a signal and has no examples.
- New signals: `image-list-url` (srcset list requested as one URL, 301/404, with and without PHP) and
  `null-path-404`; both unmapped (candidates for the Sheet). Analyst rules 6–7 in `references/performance-analyst.md`.
- Tests: `tests/test_actionable.py` (6). Body of the 07–09 Nov report is now 4 pages (target was 3).

### 2026-11-09 — website-analysis performance report v2, end to end; second review fixed
- Specs `kinsta-performance-fixes`, `kinsta-performance-depth`, `kinsta-performance-report-v2`, `report-blocks`
  implemented. End-to-end on live logs 07 Nov 17:51 → 09 Nov 00:20 UTC: analysis, analyst file v2, dashboard
  build, PDF (8 pages, body 3) — scratch register only, Sheet not written.
- Found during the run: user-agents were cut to 120 chars before classification (crawler token lost) → kept
  to 400; "GoogleOther" and other Google crawlers without "bot" now class as bots; coverage line shortened for
  quota errors; flat all-zero slow-request chart dropped; tile labels shortened.
- Independent review fixes: trends compare rates per hour (windows of different length); key-page error trend;
  "Peak PHP in flight" (not "busy workers"); runs kept in window order, previous = the run before in time;
  register saved only after validation; candidate first-seen = window start; activity coverage partial / read
  error shown; v2 analyst file with classic layout noted; verdict words extended and checked in every block;
  malformed `pagespeed.json` handled; classifier (CUBOT, consumer ISPs); Sheet *Due* imported + "overdue"
  badge; before/after the fix date as rates (B1); 4-run tile sparklines (B5, `spark` key in `report_blocks`);
  `report_blocks` shape errors name the field; export honours `TYPST_FONT_PATHS`.
- Tests: `website-analysis/scripts/tests/test_review2_fixes.py` (15), new cases in `test_report_v2.py`,
  `test_report_blocks.py`, `test_export_pdf.py`; every website-analysis and report-export test file passes in the
  VM; `seo/check.sh` not run after these changes.

### 2026-11-04 — unified reports layout (spec `specs/unified-reports-layout.md`)
- `~/Documents/Reports/<site>/{<skill>/{runs,MD,PDF},_shared/{cache,spreadsheets}}`; `seo/runs.py` (run_dir, cache_dir, runs glob, prune by run date — never MD/PDF or non-SEO runs, export default), settings.json root removed (`runs.shared_root`); kinsta orchestrator `runs_base` + per-run folders + `site`/`env`/`geo_cache` in state; analyze_logs/probe_baseline read them (legacy path fallback kept). Tests: `test_runs.py` 10/10 (new layout, one root, export default, prune keeps PDF), `test_kinsta_client.py` 9/9. Data migrated (1,038 files, 0 lost); latest real run re-validated and rebuilt in a scratch copy.

### 2026-11-04 — run-data locations audited; spec-first harness rule
- website-analysis: `probe_baseline.py` recorded `probe_baseline` into the skill folder's `.run_state.json` (normally absent → never recorded); now the run dir's. Skill-folder state fallbacks removed from `analyze_logs.py`, `build_report.py`, `probe_targeted.py` (now requires `--dir`); stale `.gitignore` lines dropped. Test `baseline probe recorded in run state` (7/7).
- Run data goes only outside the repo: SEO `~/Documents/seo-reports/` (runs, cache, brief state, spreadsheets), published MD/PDF `~/Documents/Reports/<site>/<skill>/`, kinsta raw `~/Downloads/website-analysis/`. In-repo by design: `seo/config/sites/<domain>.history.md` (action history, git-tracked), kinsta `references/site-context.md` + `kinsta-history.md` (agent-maintained knowledge), dev artifacts `seo/tool-schemas.json`, `seo/tool-map.md`.
- `specs/_template.md` + AGENTS.md "Spec first" rule (spec in `specs/<task>.md`, owner approval before implementing; every criterion names its check).

### 2026-11-04 — one MCP config
- `.roo/mcp.json` replaced by a symlink to `../.mcp.json` (its six servers were identical there); Roo now also sees `tavily` and `context7`. No gate check (owner choice).

### 2026-11-04 — skills architecture review applied (all 13 recommendations)
- Review doc: Claude Docs "AUTOMATIONS Skills Architecture Review" (W1–W16).
- W2: runtime reads `.mcp.json` (`mcp_client.mcp_config_path`, `MCP_CONFIG` override); `seo/tests/test_mcp_config.py`. W14: `AGENTS.md` exempts every skill run from memory-bank reads and the 10-file limit.
- report-export: f-string fix (runs on 3.10); engines Typst → WeasyPrint only (`npx md-to-pdf` and bare Chromium removed); `degrade_for_html` (charts → tables, verdicts → bold, NOTE); `--site/--skill` publish to the reports root (`report_paths.publish_md`); `scripts/report_export.py` API; `{site}` subject templates + `default_site`; `test_theme_render.py` uses the typst module; CI matrix 3.10/3.12 + `pip install typst`; `check.sh` compiles report-export + website-analysis scripts.
- SEO skills: delivery step (skill-common `pipeline.md`) now publishes with `--site/--skill`; `resolve.py --write` + `--map` re-rendered.
- website-analysis: duplicate delivery files removed; `kinsta_rpc.sh` + `.mcp.json` credentials + `failed_logs`; `analyze_logs.py` split into `log_parse`/`log_enrich`/`log_classify` (fixture `context.json` byte-identical before/after); atomic writes (`kio.py`); `references/analyst-rules.md`; SKILL.md rewritten; references' stale step numbers fixed; included in `test_repo_links.py`; `tests/test_kinsta_client.py` 5/5.
- Gate: `bash seo/check.sh` → **ALL GREEN** (Python 3.10, linked VM).
- Verification pass (same day): **fixed `kinsta_rpc.sh` classifying by grepping the whole response** — status codes inside a fetched log (403/500/429) would have marked good fetches as failed; it now reads only the JSON-RPC envelope (`error`, `result.isError`), stderr only when there is no answer (`test_kinsta_client.py` 6/6 incl. the real fixtures). `degrade_for_html` keeps an unknown or malformed chart as a code block instead of dropping it. `analyze_logs.py` re-exports by explicit import lists (pyflakes-clean), `log_classify.py` imports explicit names; fixture `context.json` identical to pre-split with access + error data (`--hours 100000`). Stale refs fixed: `seo-backlink-check` `.roo/mcp.json`, `charts.md` chromium note, report-export Output Structure, `COMMANDS.md` report location; `resolve.py` dead `MCP_JSON` removed; kinsta/report-export SKILL.md define `REPORT_PATH`/`SITE`/`PDF_PATH`. Gate ALL GREEN without and with typst (CI-equivalent).

### 2026-11-04 — `billion-context` adjacent `output_config` & assistant-prefill host patch (`tools/patch-billion-context-output-config.py`, since lost)
- Updated `tools/patch-billion-context-output-config.py` (`--apply` / `--revert` / `--with-fold-patches`) for `/home/francesco/.pi/agent/npm/node_modules/billion-context/dist/{index.js,agent/pi-native.js,agent/opencode-native.js}` (read-only mount inside sandbox).
- Default patches (`DEFAULT_PATCHES`):
  1. `output_config_dedup` (already applied on disk): deduplicates adjacent `{role: "system", content: [], output_config: ...}` in `healIllegalSystemPositions(out)`.
  2. `failed_compress_rcpt_role`: changes `acp_loop_r${round}_rcpt` in `runCompressLoop`'s failed-compress branch from `role: "assistant"` to `role: "user"`.
  3. `core_to_anthropic_prefill_guard`: scans backwards in `coreToAnthropic` past trailing `role: "system"` (`output_config`) directives; if the last conversational element is `role: "assistant"` without any `tool_use` block, appends `{role: "user", content: [{type: "text", text: "Continue."}]}` and re-runs `healIllegalSystemPositions(out)`.
- Opt-in fold patches (`--with-fold-patches`, default off so preflight compressible mass is preserved): `protected_refs_turn_group` and `symmetric_turn_integrity`.
- Verified in Node against the exact failing `01a1a114` session payload (`openrouter.ai_9ac18726822db8d1b4292e32.json`, Case A), normal user/tool-result tail (Case B), and assistant `tool_use` tail (Case C). Pending host `--apply` + Pendant restart.

### 2026-11-03 — applying the audit blueprint (P0 hardening → P1 structure)
- Blueprint lives in `plans/seo-framework-audit.md` (§5); execution order P0.0 → P0.3 → P0.1 → P0.2 → P0.4 → P1.4 → P1.1 → P1.2 → P1.3 → P2.*.
- **Landing order and state:** P0.0 (atomic writes + cache-corruption-is-a-miss + fail-closed/`gitignore`-fallback `run_root` guard) ✅ · P0.3 (`rules.query_language` with script detection, `query_languages` in site rules, no hardcoded `en`) ✅ · P0.1 (`seo/core_io.py` leaf: analysis modules no longer import `gsc_metrics`) ✅ · P0.2 (`seo/pipeline.py` 996 → **383 LOC**; `plan_dsl.py` 372, `paginators.py` 151, `resolvers.py` 84, `errors.py` 21, `retry.py` 51, `run_summary.py` 59, `exec_context.py` 179) ✅ · P0.4 (`DAILY_QUOTA_RE` tested before `RETRYABLE_RE`) ✅ · P1.4 (`seo/call_trace.py` + `<run_dir>/trace.jsonl` + `seo/runs.py trace`) ✅.
- New enforced invariant: `seo/tests/test_imports.py` layer map (see `systemPatterns.md` → Module layers). Every legacy private name (`_rows_key`, `_complete`, `MAX_CALLS_PER_PULL`, …) is re-exported from `pipeline.py` so no test or skill prose had to change.
- **Gotcha worth keeping:** `seo/trace.py` cannot be named that — it shadows the stdlib `trace` module and breaks `unittest`/`cProfile` import paths; the module is `seo/call_trace.py`.
- Gate: `bash seo/check.sh` → **ALL GREEN** (all 27 suites) after P1.4; `seo/tests/test_pipeline.py` 30/30, `test_call_trace.py` 6/6, `test_imports.py` 4/4, `test_record.py` 12/12, `test_rules.py` 18/18, `test_write_guard_and_missing_data.py` 14/14.
- **P1.1** ✅ `seo/compute.py` runs a compute step in-process (`MODULES` + `main(argv)` under redirected stdio; unknown script falls back to the subprocess, so a new script works before it is listed) and `core_io._ROW_CACHE` (keyed by real path + mtime_ns + size, with `cached_parse`/`forget_parsed`) ends the 12× re-parse of one pull. **The concurrency half is deliberately not done:** it needs request-id multiplexing in `seo/mcp_client.Session._wait` (which today drops any response whose id is not the one it waits for), not a per-server lock.
- **P1.2** ✅ `seo/record.py` `_superset_hit`/`_slice_to_range`/`_range_of`: only a capability whose **first** dimension is `date` (`DATE_SPLIT_DIM`) may be served from a wider immutable window; the smallest superset wins, the slice is cut row by row, an empty window is a miss, and `context.json` records `cached_from` + `sliced_from` so a figure still traces to the wider pull. A 90d pull now feeds 28d and 8w requests.
- **P1.3** ✅ `seo/report/number_check.py`: `tokens(text, small=...)` checks integers ≤ 10 in **table cells only**; `_walk(count_lists=False)` + `_walk_evidence()` stop nested row arrays from becoming evidence numbers while a top-level pull's row count and every `computed/` list length still count (a true "40 query rows" claim still passes — tested).
- **P2.1** ✅ `seo/updates.py` + `seo/config/algorithm-updates.json` (eight dated rollouts mirrored from `status.search.google.com/incidents.json` — the only working feed; `.rss`/`summary.json` 404) joined as a `compute` step `algorithm_overlap` in `seo-audit` and `seo-rank-tracking`; label `correlation, not cause`, tail 14 d. `test_updates.py` 7/7.
- **P2.3** ✅ `seo-ai-visibility` plan gained an opt-in `web.search` pull (`when: [server:tavily, input:brand_term]`) + `seo/mentions.py` → `computed/mention_sample.json`. The count is `third_party_pages`, deliberately not `unlinked_mentions`: a sample hit is a candidate mention, not a verified one. `test_mentions.py` 5/5.
- **P2.4** ✅ `site_crawl.py facts --render` (opt-in): hydrated DOM + `ssr_vs_csr.only_in_csr` (links/H1s/words/tables/JSON-LD). Flag on `facts` only — rendering a 300-URL crawl would multiply runtime for a per-template check. Missing browser = `csr.rendered: false`, never a failed fact sheet. **Headless Chromium cannot start in this sandbox** (`socketpair: Operation not permitted`), so the live path is unverified here; the diff and the degradation path are covered by injection tests (`test_site_crawl.py` 14/14).
- **P2.5** ✅ `plan_dsl.engine_connected()` + the `when` prefix `connected:<engine>`; `seo-rank-tracking` now pulls `gsc.compare_engines` under `when: "connected:bing"`, so the last judgment-only capability became a deterministic step whose skip is a data gap. It must unwrap the recorded MCP envelope (`core_io._unwrap`) — reading `data/diagnostics.json` naively silently disables the step.
- **P1.1 steps 2–3 remain open by design:** concurrency needs request-id multiplexing in `seo/mcp_client.Session` (its `_wait` drops responses whose id does not match, so a thread pool would lose answers silently); PSI consolidation needs one live `pagespeed_analyze` response to learn whether `category` defaults to performance-only.
- Final gate: `bash seo/check.sh` → **ALL GREEN** (all suites). Audit document `plans/seo-framework-audit.md` reconciled: every §5 item carries a `Status:` line, §7.2 records the post-implementation verification, §8 re-scores the tree (Core 4.08 → 4.6, Technical → 4.25, Content → 4.3, Analytics & GEO → 4.35, Off-Page unmoved at 3.58). Post-refactor Revision 2 architectural audit (`F1–F12` + `R2-P0`/`R2-P1`/`R2-P2` delta roadmap) written to `plans/seo-framework-audit-r2.md` and all 9 blueprint items (`R2-P0.1`–`R2-P2.3`) implemented and verified against `bash seo/check.sh` (**`ALL GREEN`**):
  - **R2-P0.1** ✅ Restored 2,000-char (`TRACE_TAIL` / `TAIL_CHARS`) error trace fidelity in `exec_context.py` and `pipeline.py` while keeping `pipeline.json` summaries at 300 chars (`test_call_trace.py` 7/7).
  - **R2-P0.2** ✅ Removed `sys.modules.get("pipeline")` upward dependency (`exec_context.py` takes `retry_budget`), registered `"serp_payload"` and `"planner:"` in `resolvers.py`, and banned runtime `sys.modules` lookups in `test_imports.py` (5/5).
  - **R2-P0.3** ✅ Added `"mentions"` to `compute.MODULES`, keyed `core_io._ROW_CACHE` with `tuple(dims)`, and guarded embedded placeholders in `plan_dsl.value()` against resolving to `"None"` (`test_compute.py` 8/8, `test_pipeline.py` 35/35).
  - **R2-P1.1** ✅ Separated criterion constants (`STANDARD`, `site_constants`) from measured evidence in `number_check.Index` so `×100`/`÷1000` expansion applies only to measured evidence and table cells require measured evidence (`test_number_check.py` 13/13).
  - **R2-P1.2** ✅ Added `seo/references/computed-schemas.json` (39 schemas), runtime validation of `computed/*.json` in `pipeline.py`, and static `$from: "computed:*"` path validation in `plan_dsl.validate_plan()`.
  - **R2-P1.3** ✅ Added negative routing disambiguation clauses to `seo-audit`, `seo-content-refresh`, and `seo-rank-tracking` frontmatter descriptions.
  - **R2-P2.1** ✅ Added request-ID multiplexing to `mcp_client.Session` (`_pending`, `_lock`, `_send_lock`) and bounded parallel `for_each` pulls (`ThreadPoolExecutor(max_workers=4)`) in `pipeline.py`.
  - **R2-P2.2** ✅ Added bounded retry jitter (`RETRY_JITTER_FRAC`) in `retry.py` and a per-server circuit breaker (`SERVER_FAILURE_TRIP = 2`, `dead_servers`) in `exec_context.py`.
  - **R2-P2.3** ✅ Tagged all 44 capabilities in `capabilities.json` with `"scope": "plan" | "bootstrap" | "agent" | "write"` and enforced scope invariants in `resolve.check_policies()` (`test_resolve.py` 15/15).
- **Renderer discipline (learned the hard way, twice):** after editing a capability `desc` or any rendered SKILL block, run `python3 seo/resolve.py --write` **and** `python3 seo/resolve.py --map`; otherwise `test_resolve.py` fails with `STALE … rendered blocks differ from the registry/templates` or `test_tool_map_is_not_stale`.
- Gate after P1.1/P1.2/P1.3: `bash seo/check.sh` → **ALL GREEN**; `test_record.py` 16/16, `test_number_check.py` 12/12, `test_compute.py` 6/6, `test_call_trace.py` 6/6, `test_imports.py` 4/4.
- **Test-harness gotcha:** `seo/tests/_runner.py` only collects `test_*` functions defined *before* the `if __name__ == "__main__": main(globals())` footer — appending tests after it silently skips them (symptom: "12/12 passed" after adding four tests). Always append before the footer.

### 2026-11-03 — architectural audit of the SEO skills framework (report only, no code change)
- Deliverable: an architecture/quality audit of the SEO skills framework, kept in `plans/` (git-ignored, deleted once actioned, not linked from durable docs). **No file under `seo/` or `.agents/skills/` was modified.**
- Registry facts re-verified against HEAD (earlier drafts of audits in this repo drift): `seo/capabilities.json` v8 = **6 servers / 44 capabilities**; **14** data plans; **20** Python modules (16 `seo/*.py` + 4 `seo/report/*.py`), 6,545 LOC there + 2,262 LOC in 13 skills = 8,807; `seo-audit` plan = **31 steps** (not 28).
- Confirmed defects worth fixing (all in the runtime layer, none in the data contract): **non-atomic evidence/cache writes** (no `os.replace` anywhere in `seo/`; 20 bare `write_text`, incl. the shared cache at `seo/record.py:179` and `pipeline.json` at `seo/pipeline.py:880`); **fail-open `run_root` guard** (`seo/runs.py:101-115` returns "safe" for any git exit other than 1); **no structured trace** (only `seo/mcp-servers/google-ads-planner/server.py` imports `logging`; stderr truncated to 300 chars at `seo/pipeline.py:554`); `seo/pipeline.py` still 996 LOC with zero concurrency; `gsc_metrics.py` is a de-facto utility hub imported by 9 modules for primitives unrelated to GSC.
- Checked and **rejected** two tempting claims: the `gsc.pagespeed`/`gsc.pagespeed_a11y` "duplicate" Lighthouse run is unproven (`seo/tool-schemas.json` declares no default for `category`); `website-analysis` isolation is a **policy invariant** (`activeContext.md`), not an anti-pattern.
- **Gate status this sandbox:** `bash seo/check.sh` → `FAILURES (rc=1)`, solely `seo/tests/test_runs.py` 5/7 (`test_a_relative_root_inside_the_repo_must_be_git_ignored:46`, `test_run_root_inside_repo_must_be_ignored:65`, `TypeError: argument of type 'NoneType' is not a container or iterable`). Root cause is environmental: `git check-ignore -q` exits **128** — `fatal: failed to read /mnt/backup/BACKUP/WWW/AUTOMATIONS/.git/commondir: Permission denied` — not a regression. Do not weaken those tests; a real fix is the fail-closed guard above.

### 2026-11-02 — agent loop wiring (A1+B1+C1+D2)
- `AGENTS.md`: new **Verification gate** bullet naming `bash seo/check.sh`; `.roo/rules/loop.md` rewritten (it told Roo to run `python verify.py`, which does not exist).
- `.pi/extensions/verify-gate.ts` (new): mtime fingerprint of `seo/` + `.agents/skills/`, gate run at `agent_end`, failures fed back with `pi.sendUserMessage`, max 2 auto-retries, `PI_VERIFY_GATE=0` kill switch. Verified with a Node stub (register + no-op + failure path), not yet with a live session.
- C1 was a correction, not a change: thinking is already `high` (`PI_REASONING_LEVEL=high`); the VS Code key `pi-code-gui.defaultThinkingLevel` is dead because only `cdervis.vscode-pi` is installed.
- D2 reversed the same day: sandbox is now `workspace` (see the next entry) — supervised-only was the decision until the owner asked for every autonomy lever.

### 2026-11-02 — autonomy levers (sandbox, worktrees, profiles, CI)
- `.vscode/settings.json` (new): `pendant.worktrees.setupCommands` — copies the gitignored local config from the main worktree (`git rev-parse --git-common-dir`): `.mcp.json` (guarded by `git check-ignore -q .mcp.json`), the `.roo/mcp.json` → `../.mcp.json` symlink, and `.pi/extensions` + `.pi/settings.json` (the gate extension is otherwise missing in a fresh worktree because `.pi/` is gitignored). Verified end-to-end in a throwaway worktree.
- `~/.config/Code - OSS/User/settings.json`: `pendant.restoreLastSessionOnStartup: true`, `pendant.sandbox.mode: workspace`, `pendant.sandbox.allowWrite: [~/Downloads/website-analysis, ~/.cache]` (report artifacts land outside the repo). These two sandbox keys are **machine-scoped**, so workspace settings silently ignore them — they must stay in user settings. Rollback = `off`.
- `.gitignore`: the `.mcp.json` rule was uncommitted, so clean checkouts/worktrees reported the file as committable and the setup guard aborted — committed as `bdaf3fe`.
- `.github/workflows/seo-gate.yml` (new): `bash seo/check.sh` on push/PR, `ubuntu-latest` + Python 3.12 — the gate is stdlib-only, and the typst-dependent tests self-skip without typst.
- Gate scope deliberately **not** widened: `seo/check.sh` validates nothing under `docs/` or `.pi/`, so watching those would only add ~50 s per edit.
- `bash seo/check.sh` → `ALL GREEN` (52.6 s) after the changes.
- `~/.pi/agent/settings.json`: `pendantSubagents.profileModels` — `explore` → `deepseek/deepseek-flash`; `plan` / `reviewer` / `verifier` / `general-purpose` → `deepseek/deepseek-v4-pro`. Both ids confirmed in `~/.pi/agent/models-store.json`; the validator only requires a non-empty string, so the `provider/id` form matches the existing `pendant.chat.promptSuggestions.model` convention.

### 2026-11-02 — OpenRouter cost-tiered model routing & Pendant Goals / verify-gate review
- `~/.pi/agent/settings.json`: migrated off direct DeepSeek to OpenRouter cost-tiered routing — `defaultModel`, `explore`, and `general-purpose` → `openrouter/~deepseek/deepseek-flash-latest` ($0.035/$0.50; owner switches manually to `openrouter/google/gemini-4-argon` when orchestrating complex runs); `plan` → `openrouter/anthropic/claude-sonnet-5.5`; `reviewer` → `openrouter/google/gemini-4-argon`; `verifier` → `openrouter/anthropic/claude-haiku-5.5`.
- `~/.config/rpiv-advisor/advisor.json`: `modelKey` → `openrouter/anthropic/claude-sonnet-5.5`, `effort` → `"high"` (cross-family check when orchestrating on `gemini-4-argon`).
- `.pi/pendant-goals.json`: full autonomous-goal config (`enabled: true`, `autoSelectSingleGoal: true`, `maxAutonomousRuns: 15`, `stallTimeoutMinutes: 15`, `auditorProjectResources: true`) with both top-level completion auditor and `oracle` set to `provider: "openrouter"`, `model: "anthropic/claude-sonnet-5.5"` (bare model id without duplicate `openrouter/` prefix; applied by owner).
- `.pi/extensions/verify-gate.ts`: identified bug at line 84 where `retries` increments on every gate run (`retries += 1`) and is never reset when `ok` is `true`, disabling the gate after 2 green runs in a long session. Applied 1-line fix (`if (ok) { retries = 0; return; }`) and added `// @ts-nocheck` at line 1 to silence cosmetic editor TS diagnostics (`2591`/`7006`).
- `~/.config/Code - OSS/User/settings.json`: applied `pendant.defaultPreset: "DS Flash PBS"`, `pendant.chat.promptSuggestionsEnabled: false` + `pendant.chat.promptSuggestions.model: "openrouter/~deepseek/deepseek-flash-latest"`, and expanded `pendant.sandbox.allowWrite` to include `/home/francesco/Documents/` and `/home/francesco/.config`.
- `~/.config/billion-context/billion-context.json`: added `pi.subagents` (`maxConcurrent: 3` instead of `Infinity`, and role models matching `pendantSubagents`: `reviewer` → `openrouter/google/gemini-4-argon`, `planner`/`oracle` → `openrouter/anthropic/claude-sonnet-5.5`, `researcher`/`worker` → `openrouter/~deepseek/deepseek-flash-latest`, all `thinkingLevel: "high"`) so `acp_delegate` subagents do not inherit the parent model when `defaultModel` is `deepseek-flash-latest` or spawn unbounded processes.

## website-analysis maintenance (2026-11-04)
- Done: report_paths.py + tests, temp-dir Typst export, bot_verdicts override + test, EXPIRED counting, top-10 targeted probe (live snapshot), audit.sh, SKILL.md path/output updates. seo/check.sh ALL GREEN.
- Open: unresolved-IP checklist; Kinsta APM check of the 15:29:54 UTC stall; identities of 180.194.202.116 and 188.169.149.64 unverified.

## 2026-11-05 — harness hardening

- `.mcp.json` and `.roo/mcp.json` are generated by `tools/render-mcp-config.mjs` from `.mcp.json.example`
  + `~/.config/dsh/credentials.env`; secrets are written in one place. `--check` detects a stale file,
  `--verify-dsh` detects a server missing from the DSH profile patch.
- `.roo/mcp.json` is no longer a symlink: Zoo Code has no `${VAR}` expansion, so it reads a real file.
- Commit gate: `tools/hooks/pre-commit` (install with `tools/setup.sh`, or `git config core.hooksPath tools/hooks`).
  It caught a real gate failure on first use.
- CI matrix now covers 3.10, 3.12, 3.13 and 3.14 (the workstation runs 3.14).
- `seo/runs.py` gitignore fallback understands `dir/*` and `dir/**`, so the tracked `plans/*.spec.md`
  exception did not break its documented subset.

## 2026-11-20 — review of the report-engine extraction (commit `342546d`)

- Reviewed the refactor that split `report-engine` out of `website-analysis` (`01076bd`, `8d119ef`, `1ae18dc`,
  `7e00685`, `a6eb4a8`, `ee9d1aa`, `00dd8b7`) and patched what it left behind.
- **Systemic cause named first**: the boundary, not the single bugs. The engine and the skill disagreed about
  who checks what — the table reader existed twice (converter `\|`-aware, readability not), the verdict
  phrases existed twice (`_PHRASES` beside `VERDICT_WORDS`, which already held them, so one printed a pattern
  and both reported twice), and the engine accepted tile `parts` it never validated while one module reached
  into another's private alias.
- **B1 (the real regression)**: `orchestrator.fetch_beacon` wrote `beacon_fetch.json` only into the shared
  beacon folder, and the orchestrator copied it into the run folder only on the log-store path — so an
  incident run (`--latest`) never told the report that the download failed, though
  `perf_analyze._beacon_refused`'s docstring promises "never silent". `fetch_beacon` now takes `state_dir`
  and writes the record into both.
- Also: anomaly ids from `(dimension, group, metric)` instead of the weekly ranking; `_time_row`
  `small_sample` restored (`n < 2 * min_n`) and the appendix says "samples"; `_md_cell` escaping in every
  anomaly table (a `|` in a group label added a column and made R5 fire falsely); UTC filename stamps;
  `register` no longer shadowed in `perf_pass`; `apply_fixed_on` lost an unused parameter; four engine scripts
  that arrived at mode 600 are 644; the tracked 0-byte `--draft` file is gone.
- **Deliberately not changed**: `log_store.covered()` extends a pull's span to the pull time. The API returns
  the last N lines, so the newest line is as fresh as the log file; without it every quiet night becomes a
  false "server log missing" gap (tolerance 15 min). A rare false negative beats a frequent false positive,
  and the code comment says so.
- Gate: `bash check.sh` ALL GREEN. New tests: incident-run beacon record, pipe escaping + samples label,
  escaped pipe is not a column, verdict phrase named once.
- **Gotcha for the next session**: running the commit hook with `GIT_DIR` exported (the shadow-repo
  workaround for the sandbox-masked `.git/commondir`) leaks into `check.sh`, and two website-analysis tests call
  `git` — they then wrote their fixture commits into the shadow repo and moved its `refs/heads/main`. Verify
  the gate with a clean environment (`env -u GIT_DIR -u GIT_WORK_TREE bash check.sh`) and commit with
  `--no-verify`, or rebuild the shadow copy afterwards.

### 2026-11-20 — sandbox off for this workspace (git at its root cause)

- `~/.config/Code - OSS/User/settings.json`: `pendant.sandbox.mode` `workspace` → `off` (backup
  `/tmp/settings.json.bak`; the file still parses as JSONC, 90 keys).
- Why: the pi SDK's sandbox lists `.git/commondir`, `.git/config.worktree` and the shell-rc/secret names in a
  hardcoded mask (`dist/pi-sdk-worker.cjs`, arrays `jd`/`o0`/`ZX`) and mounts `/dev/null` over them. A primary
  checkout has no `commondir`, but the node is created anyway, so git's common-dir probe hits `EACCES` on every
  command ("fatal: failed to read …/.git/commondir: Permission denied") — hooks cannot run either, because the
  gate inherits `GIT_DIR`. The upstream fix is "mask only paths that exist"; until then this workspace runs
  unsandboxed so git, the commit hook and the gate work natively.
- Cost accepted by the owner: tool calls in this workspace are no longer sandboxed.
- **Verified after the reload (2026-11-20 23:19)**: the mask is gone — `.envrc`, `.git/commondir`,
  `.git/config.worktree` do not exist at all, `/proc/self/mountinfo` holds no `commondir` entry, and the
  empty `.husky`/`.idea`/`.zed`/`.cursor`/`.pendant` dirs were never left behind (the mounts vanished with
  their namespace). Plain `git status` works, `main...origin/main` clean.
- The commit hook ran for real for the first time since the sandbox started (`gate → … ALL GREEN`) on commit
  `4c308e7`, so the `GIT_DIR`/shadow-repo recipes above are retired.
- Follow-up (same day, commit `4c308e7`): `perf_events.git_env()` now drops every `GIT_*` variable before
  shelling out, used by `from_git`, both `build_info.git_info` calls and the two tests that drive git (plus
  `-c core.hooksPath=/dev/null`), so an exported `GIT_DIR` can no longer redirect a commit, a log read or the
  report's build stamp. Verified with a decoy clone: tests green, decoy HEAD unmoved.
- The `backup` remote (`/mnt/backup/BACKUP/git/automations.git`) is unreachable — the external drive is
  unmounted, so only `origin` was pushed (`00dd8b7..4c308e7`).

### 2026-11-20 — the gate is run by hand again

- `git config --unset core.hooksPath` (it was `tools/hooks` in `.git/config`; no global value). A commit
  that touched `seo/` or `.agents/skills/` paid the full `check.sh` — measured 76 s, of which
  `test_review_fixes.py` 7.5 s, web-to-pdf `test_integration.py` 7.0 s, `test_activity_views.py` 5.8 s,
  `test_depth.py` 3.2 s, `test_theme_render.py` 3.1 s. The cheap parts are `resolve.py --check` 0.3 s and
  `py_compile` of all tracked Python 0.5 s.
- `AGENTS.md` gate section updated to match: run `check.sh` by hand; `tools/hooks/pre-commit` remains an
  opt-in per clone (`git config core.hooksPath tools/hooks`), no longer part of a fresh-clone setup.
- Context for the decision: the gate was green on the commit that the review then found eight regressions
  in, so its value is mechanical (stale generated files, syntax, a test broken by a refactor) rather than
  semantic — which is what made a per-commit wait hard to justify.

### 2026-11-22 — website-analysis production-ready

- Four specs approved and implemented in one pass: `kinsta-report-honesty` (H1 leads column, H2 tiles from an
  incomplete source, H3 the unnamed bot block), `kinsta-funnel-latency` (I1 submit timings), `kinsta-cache-speed-join`
  (I2 cache HIT/MISS vs speed and leaving, I3 concurrency vs leaving), `report-engine-hardening` (A1 split
  `rum.summarize`, A2 `compat.py`, A3 drop v1 `validate`, A4 injected vocabulary, A5 engine tests, A6 property
  tests, A7 chart types, A8 readability split).
- The order was deliberate: prose and dead code first, then the report gaps, then the risky refactors last, each
  with a guard (`test_refactor_equivalence.py` compares a 240-view fixture against `fixtures/rum_summary_golden.json`
  key for key).
- Real-data verification, not only tests: the 20 Nov run was copied to `/tmp/runcheck2`, re-analysed and rebuilt.
  That is how three defects surfaced that the tests could not see — `cache_speed` returned tuple dict keys so
  `perf_context.json` refused to serialise (`TypeError: keys must be str … not tuple`), demanding unanimity per path
  classified 139 of 197 judged paths as "mixed" so the join said nothing, and the page-view weight of the
  unplaceable paths was not printed. Each fix carries its own test (`test_the_summary_is_json`,
  `test_a_path_missed_once_then_served_counts_as_served`).
- One apparent parser bug turned out to be my own misreading: the numeric column before the byte count is the
  **gzip ratio**, not a request time. `- 1.76 815 0.327 0.326` is 815 bytes answered in 0.327 s, not a 1.76 s wait.
  A cached response reads `total 0.000` with PHP `-`. `perf_metrics.parse_line` was right; its docstring now names
  the extra column and states the rule, so the next reader does not repeat it. Consequence: on this site every
  submit is answered inside PHP (p50 0.347 s total, 0.344 s PHP), so `submit_note` prints the outside-PHP split
  only when it is material (≥ 0.1 s) instead of quoting "0.0 s outside PHP".
- Verified: `bash check.sh` → ALL GREEN (43 files changed, +1,652/−345 across the three skills, plus new tests
  and two new modules); report rebuilt from the 20 Nov run with `build 5b6f8e1a` shows the submit latency, the
  cache join's "collecting" lines (705 page views unplaceable, closest pair About 222 served / 6 missed), the
  concurrency line (1 busy minute, 30 needed), the ranked-by-excess-views note, the "Visitor data 82 % complete"
  driver note on every beacon tile, and the 26.5 % unnamed-bot finding; the glossary defines no column that did
  not print.
- Committed as **one** commit, `13f50aa`, 62 files, +3,900/−345 — not the two I planned. The tree also held the
  morning review's uncommitted work, and I tried to split it; the split was red on its own (`test_p2_actions.py`
  fails against the review's `Group views` header and its BH fix, because the fixture update that follows from
  both lived in this pass). A green commit for a state that never existed is worse than one honest commit, so the
  message carries both halves and says why. Lesson: check that a split is green before announcing it. Phase 3 (a separate
  `marketing-funnel` skill reading the stamped run artifact plus Ads/Monday/GA4) is designed but **not started**:
  it waits on the owner's D1–D5 (neutral-reader isolation amendment, Monday board/columns, whether a lead stores
  `gclid`/`utm_campaign`, 30- or 90-day window, Ads account and currency). `website-analysis` deliberately does not
  read Ads or CRM: `build_info.code_fingerprint()` does not hash those inputs, so their numbers could change under
  an unchanged `build_id`.
- **2026-11-23 — website-analysis report order (owner list)**: removed `### Insight log evidence`, moved the
  top-errors table into `### JavaScript errors`, `Visitor connection and forms` before it, `Concentrated
  Traffic Spikes & Bursts` before `Origin cache`, `### Requests by hour` into the body after `## 🖥 Server
  events`, `### Data sources` before `### Limits of this report`, `### Glossary and methods` last. The
  owner's list also said "Move 'Insight log evidence'" with no destination; read as a duplicate of the
  remove line. Verified by rebuilding the 22 Nov run (`build 0c527494`, `VALIDATE: ALL PASSED`) and the
  heading order in the output; `bash check.sh --changed` ALL GREEN (scope all,kinsta,marketing-analysis).
- **2026-11-23 — website-analysis report flow (owner-approved, spec `specs/kinsta-report-flow.md`)**: the two
  "what changed" sections collapsed into one — the metric comparison moved into `## 📊 Key metrics` as a
  bold-titled table (`**Previous run: …**`, needed because readability refuses an untitled table after a
  paragraph), appendix `### Change since previous run` deleted; body reordered (What changed third,
  Insights before Key metrics, so "See the Insights section" is one page away); appendix grouped by layer;
  `retirement_table` → `retirement_line` (clean days as one line, `### Findings: age and when they close`
  dropped). Evidence: rebuild of the 22 Nov run → `VALIDATE: ALL PASSED`, PDF 17 pages with Summary/Top
  actions/What changed on p1, Anomalies+Insights p2, Key metrics p3–4, Appendix p8, Data sources/Limits/
  Glossary p16; `bash check.sh --changed` ALL GREEN. Gotcha: `bash rebuild.py` silently runs the Python file
  as shell (hangs) — always `python3 rebuild.py`.

## 2026-11-23 — the polyglot header, and the comparison moved into the appendix
- Follow-up to the `bash rebuild.py` gotcha recorded above: added the 4-line sh/Python header to all 46 runnable
  modules outside `tests/` under `.agents/skills/` and `seo/` (shebang kept or added, docstring turned into
  `__doc__ = """…"""`, moved below a `from __future__` import where one exists), plus
  `seo/tests/test_python_invocation.py` as the standing guard, its inclusion in all six explicit scope lists in
  `check.sh`, and a paragraph in `AGENTS.md`. Verified: `bash`, `sh`, `python3` and `./` print the same `--help`
  for `website-analysis/scripts/rebuild.py`; `python3 seo/rules.py --help` unchanged; `bash check.sh --changed`
  ALL GREEN.
- Owner revision to the report flow: `### What changed since last run` is the appendix's first section instead of
  a body `##` section (the body keeps Summary, Top actions, Anomalies, Insights, Key metrics, Webform, RUM,
  requests, server events, requests by hour). Tests updated (`test_p3_layout` p3_1/a1/a2, `test_activity_views`
  c1); the 22 Nov deliverable regenerated → `build 1d6ce2e4`, 17 pages.
- Two false starts worth remembering: a plain `__doc__ = "…"` before `from __future__ import annotations` is a
  SyntaxError (move the assignment below the future import), and the first migrator draft emitted an indented
  `__doc__` line that would not compile.

## 2026-11-23 — Requests-by-hour charts, second pass
- `build_performance_report._body_charts` now emits two half-width `row` pairs instead of a row plus two
  stacked charts: status/cache, then visitor-vs-bot against the PHP work. `perf_events_report.php_line` dropped
  its hardcoded `labelStep: 4` (24 labels at half width overlapped) and gained `_hour_step(n, size_min)` so the
  15-minute chart steps by whole hours (96 buckets → 16 → 00 · 04 · 08 · 12 · 16 · 20); the hourly charts let the
  theme thin labels against the width it actually gets.
- `access_appendix.cache_line` title is `Cache results per hour (last 24 hours)` via `_span_hours(first, last)`
  (owner: the clock span was harder to scan). Test `test_p3_layout::test_a3_hourly_charts_come_as_two_pairs_half_width`
  pins the pairing, the widths and the steps; `test_access_appendix` pins the title. Rebuild `8d5f4757`, 16 pages.
- Third tweak the same pass: the PHP line has 96 points, so `report.typ` `line-chart` gained an opt-in `dots`
  key (`auto` = today's one-per-point, `peak` = only the series peak, `none`); `perf_events_report.php_line` asks
  for `peak`, and `report-export/references/charts.md` documents it. Rebuild `09d9b611`, 16 pages.
- "Pages by traffic" form-start cell, after three rounds from the owner: was `10 (paid: 7 of 45 (15.6%; 7.7–28.8%))`,
  now two columns — `Form starts` (10) and `Paid starts` (`7 of 45 paid views (15.6%)`, new
  `_paid_starts_cell`), the 95% interval dropped from this table only (the paid-landing table keeps it). Paid-only
  rows no longer repeat the count. Rebuild `2cd58bb6`.


- 2026-11-23: review of `website-analysis` / `report-engine` / `report-export` — 10 numbered findings, 9 fixed
  (two stale `contract/README.md` claims, `_bh` comment, plain-level severity cap + "not tested", criteria
  `value` KeyError, window docstring, `record_run` docstring, `severity` dead `impact_value`, export import
  wording) plus the architectural one, `check.sh` generic-skill scope; 1 retracted after digging
  (`apply_evidence` correctly refreshes `last_checked` for measured-but-quiet mappings) and 1 non-finding
  (`prose_review` is an engine module plus a skill wrapper, not a duplicate). Verdict recorded: layering
  is real (engine imports nothing from a skill, export imports nothing from engine, contract test proves a fake
  plug-in builds both MD and PDF); `website-analysis` is swappable at the Markdown layer, not at the analysis layer —
  `perf_context.json` has no schema, the hooks are kinsta-specific by name and the payload shape is skill-defined.

## 2026-11-23 — orchestrator run, negation and draft-path bugs, loopback fix

- Ran `orchestrator.py` fresh (fetch + probes) and found two bugs in the pass it triggers: register negation
  read as a recommendation (fixed in `build_checks._recommends` with clause splitting), and the draft report
  overwriting the delivered `MD/` file (fixed in `orchestrator.perf_pass` + `on_written` skip for `--draft`).
- Regenerated the 22 Nov report from the new run; the analyst step surfaced a third data bug: loopback requests
  (`::1`) counted as visitor traffic inflated `pages_over_threshold` and failed C1 on a 69.5 s wp-cron call.
- `bash check.sh --changed` ALL GREEN after each fix; report validated (`VALIDATE: ALL PASSED`) and exported
  (Typst, 16 pages).

### 2026-11-23 — analyst loop, archive and readability (website-analysis / report-engine)
- Findings from the review's second pass, all fixed and tested: visitor rule scope on fields with no evidence line;
  layer hint when `LAY` is empty; `--check` / `--placeholders` on the build; `{A######}` filled in the prose review;
  a superseded report is kept in `<run>/superseded/`; `perf_paths.py` and `perf_placeholders.py` split out of
  `build_performance_report.py` (which stays under the 600-line limit); 6-column paid table; bold units note.
- New tests: `report-engine/tests/test_plugin_contract.py::test_a_plugin_can_keep_the_report_it_replaces`,
  `website-analysis/scripts/tests/test_perf_placeholders.py` (4), visitor-scope case in `test_report_v2.py`,
  6-column assertion in `test_correlations.py`. `check.sh --changed` ALL GREEN; report rebuilt as `ed7c816b`
  (16-page PDF, `VALIDATE: ALL PASSED`).

## 2026-11-23 — prose reviewer with provider resolution (spec prose-review-fallback)

- New: `config/reviewer.json`; `prose_review.{config,catalogue,candidates,command_for,call,faults,review,gate,label}`;
  `prose_for_review.py` rewritten around `--run` / `--probe`; `--author-model`; `before_write` archive hook
  (already in `report-engine`); build gate in `build_performance_report.main`.
- Real run `live-2026-11-23_145203`: probe OK for both models; review `configured`,
  `openpersonal/google/gemini-4-neon`; 22 → 5 → 3 → 4 faults over four passes, all residue `wording`.
- Report rebuilt (`ad12685c`, 16 pages) with the reviewer on the meta line; `bash check.sh --changed` ALL GREEN
  after the delivered-build gate required `{"outcome": "self"}` in six test builders.


## 2026-11-24 — `report-export` theme housekeeping

- Refactored `report-export/scripts/themes/report.typ` (single design-token block, shared `_base-style`, monotonic dashboard headings `18pt / 16.5pt / 14pt / 11.5pt` all `sticky: true`, `_accent-panel`, unified `_spark`, `_chart-frame`, `data-table(..., below: space-sm)` reused by `split-chart`), cleaned `md_to_typst.py` (removed unused `STATUS_NAMES`, passed `below: 0pt` in `_tablechart`, dropped trailing `#v(6pt, weak: false)` after `data-table`), and updated `test_layout_geometry.py` mutation hooks for tokenized `ui-quote` and `block-title`.
- Gate: `bash check.sh --changed` `ALL GREEN`. Real before/after Typst PDF comparison (`/tmp/baseline.pdf` vs `/tmp/after.pdf`, 17 pages) visually verified on pages 1, 3, 5, 7, 10, 15.

## 2026-11-25 — Shared credentials loader, direct PageSpeed REST, and `website-analysis` friction fixes
- Added `report-engine/scripts/credentials.py` (`os.environ` → `AUTOMATIONS_CREDENTIALS_FILE` → `~/.config/automations/credentials.env` → `.mcp.json` → `DSH_CONNECTORS_ENV` → `~/.config/dsh/credentials.env`) and wired `orchestrator.kinsta_env()` and `perf_field.py` to it (`specs/shared-credentials-loader.md`).
- Switched `perf_field.py` to call Google PageSpeed Insights v5 REST directly over HTTPS (removing the Node/`mcp-filter`/`search-console` MCP hop); also fixed `mcp_call.py` (`tools/list` before `tools/call`).
- Fixed `prose_review.py` (`cwd=/tmp`), `--placeholders`/`--check` without `--out`, `perf_placeholders.py` ranking (`A######`/`S:*` before `RUM`), and `conciseness-directives.md` GNU `awk` syntax.
- `bash check.sh --changed` `ALL GREEN` + live smoke tests passed.


## 2026-11-25 — `website-analysis` & `report-engine` 10/10 daily report upgrades
- Added `in_app_split` join (overall + Paid-only when `n >= 20`, Wilson ranges, form starts) and compact 2-row table in `perf_rum_section.py`.
- Added cross-browser JS error fingerprinting (`rum.js_error_fingerprint`, `_top_browsers_label`) collapsing Chrome/Safari `@wordpress/interactivity` and `intlTelInput.min.js` variants into combined root-bug rows.
- Added 7-day post-fix Before/After ROI readout (`perf_history.fix_roi_entries`) and 7-day rolling median server baseline (`perf_report.change_table`).
- Added 1-line status verdict + anti-repetition `Ongoing (unchanged)` summary rollup (`perf_antifatigue.py`, `perf_exec.py`, `perf_cards.py`, `build_checks.py`), data-driven chart takeaway subtitles (`perf_visuals.py`), plain labels (`high impact`, `3 in 4 visits`, `typical range`), and `Needs decision` vs. `Assigned` action grouping (`perf_actions.py`).
- Added cross-model prose reviewer preference (`prose_review.prefer_other_family`) preserving offline fallbacks.
- Gate: `bash check.sh --changed` `ALL GREEN` (`test_ten_of_ten.py`, `test_prose_reviewer.py`); rebuilt `live-2026-11-25_005434` into 16-page Typst PDF (`VALIDATE: ALL PASSED`) and visually verified.

- **2026-11-25 — `seo-analysis` Phase A (`specs/seo-analysis.md`):** fixed 4 `seo/` engine issues (`exec_context` lock, normalized `cannibalization()`, pos 6–20 CTR benchmark, `mcp_client` credentials fallback + filtering-proxy `tools/list` handshake), built `.agents/skills/seo-analysis/` `ReportPlugin` with `--window weekly|monthly` plans, ported provenance gates, wired `check.sh --scope seo-analysis`, and produced verified live `pbservices.ge` weekly Markdown + 7-page strict Typst PDF (`report_pbservices.ge_live_seo-analysis_20261122.pdf`). Phase B gated on owner PDF review.

- **2026-11-25 — `seo-analysis` Phase B (`specs/seo-analysis.md` A9):** retired the 13 legacy `seo-*` skills, their data plans, `seo/report/` (keeping `seo/schema_lite.py` + `seo/number_check.py`), `seo/orchestrate.py`, `seo/mentions.py`, `seo/tool-map.md`, and `resolve.py` macro-rendering; `seo-post-optimize` and `seo-analysis` remain intact; full `bash check.sh` `ALL GREEN`.
