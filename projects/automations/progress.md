# Project Progress

## Current state

The repo is a shared Agent-Skills toolkit (`.agents/skills/`) plus its non-skill SEO tooling (`seo/`). No service runtimes live here.

### SEO/GEO skills toolkit (`.agents/skills/` + `seo/`)
- 13 `seo-*` skills (12 reports + weekly `seo-brief`) + `kinsta-logs` + `report-export` + `web-to-pdf`.
- Capability registry v8 + resolver (rendered cap/site/include blocks, generated Data Sources tables, live/cached schema validation, semantic dimension/metric checks).
- Scripted data layer: `seo/pipeline.py` + `seo/data-plans/` — cache-first pulls, evidence recording, analysis into `computed/`; row limits completed (split/page), temporary failures retried, write guard, fail-closed `requires_servers`.
- Report gate: findings validated against `findings-schema.json` (stdlib Draft-7 subset `seo/report/schema_lite.py`) + cross-field rules; every URL and figure checked against evidence and computed outputs (`number_check.py`); figures from data still cut at the row limit refused.
- Site rules (`seo/config/rules/<domain>.json` + `seo/rules.py`) — classification shared with the SEO sheet; site profiles + status-tagged action history. Profile data filled (`ads_customer_id`, `priority_pages`, `competitors`, `gsc_property`, `ga4_property`); brand rule confirmed by the owner: `пб сервис` and `gecrypto` are not brand terms.
- Analysis modules: GSC (movers, striking distance, low CTR with own-data CTR curve, cannibalization, decay classes, brand/language split, value model, totals, inspection summary), GA4 by the rules (channels, page types, languages, AI share, Search Console vs GA4), crawler (robots per path, sitemaps, link graph, hreflang, canonicals, page facts; robots.txt respected), DataForSEO and Ads helpers, coverage.
- Fixed run folders + shared cache in `~/Documents/seo-reports`; weekly `seo-brief` merges and ranks actions across reports.

## In Progress

### 2026-11-04 — unified reports layout (spec `specs/unified-reports-layout.md`)
- `~/Documents/Reports/<site>/{<skill>/{runs,MD,PDF},_shared/{cache,spreadsheets}}`; `seo/runs.py` (run_dir, cache_dir, runs glob, prune by run date — never MD/PDF or non-SEO runs, export default), settings.json root removed (`runs.shared_root`); kinsta orchestrator `runs_base` + per-run folders + `site`/`env`/`geo_cache` in state; analyze_logs/probe_baseline read them (legacy path fallback kept). Tests: `test_runs.py` 10/10 (new layout, one root, export default, prune keeps PDF), `test_kinsta_client.py` 9/9. Data migrated (1,038 files, 0 lost); latest real run re-validated and rebuilt in a scratch copy.

### 2026-11-04 — run-data locations audited; spec-first harness rule
- kinsta-logs: `probe_baseline.py` recorded `probe_baseline` into the skill folder's `.run_state.json` (normally absent → never recorded); now the run dir's. Skill-folder state fallbacks removed from `analyze_logs.py`, `build_report.py`, `probe_targeted.py` (now requires `--dir`); stale `.gitignore` lines dropped. Test `baseline probe recorded in run state` (7/7).
- Run data goes only outside the repo: SEO `~/Documents/seo-reports/` (runs, cache, brief state, spreadsheets), published MD/PDF `~/Documents/Reports/<site>/<skill>/`, kinsta raw `~/Downloads/kinsta-logs/`. In-repo by design: `seo/config/sites/<domain>.history.md` (action history, git-tracked), kinsta `references/site-context.md` + `kinsta-history.md` (agent-maintained knowledge), dev artifacts `seo/tool-schemas.json`, `seo/tool-map.md`.
- `harness/spec-template.md` + AGENTS.md "Spec first" rule (spec in `plans/<date>-<task>.spec.md`, owner approval before implementing; every criterion names its check).

### 2026-11-04 — one MCP config
- `.roo/mcp.json` replaced by a symlink to `../.mcp.json` (its six servers were identical there); Roo now also sees `tavily` and `context7`. No gate check (owner choice).

### 2026-11-04 — skills architecture review applied (all 13 recommendations)
- Review doc: Claude Docs "AUTOMATIONS Skills Architecture Review" (W1–W16).
- W2: runtime reads `.mcp.json` (`mcp_client.mcp_config_path`, `MCP_CONFIG` override); `seo/tests/test_mcp_config.py`. W14: `AGENTS.md` exempts every skill run from memory-bank reads and the 10-file limit.
- report-export: f-string fix (runs on 3.10); engines Typst → WeasyPrint only (`npx md-to-pdf` and bare Chromium removed); `degrade_for_html` (charts → tables, verdicts → bold, NOTE); `--site/--skill` publish to the reports root (`report_paths.publish_md`); `scripts/report_export.py` API; `{site}` subject templates + `default_site`; `test_theme_render.py` uses the typst module; CI matrix 3.10/3.12 + `pip install typst`; `check.sh` compiles report-export + kinsta-logs scripts.
- SEO skills: delivery step (skill-common `pipeline.md`) now publishes with `--site/--skill`; `resolve.py --write` + `--map` re-rendered.
- kinsta-logs: duplicate delivery files removed; `kinsta_rpc.sh` + `.mcp.json` credentials + `failed_logs`; `analyze_logs.py` split into `log_parse`/`log_enrich`/`log_classify` (fixture `context.json` byte-identical before/after); atomic writes (`kio.py`); `references/analyst-rules.md`; SKILL.md rewritten; references' stale step numbers fixed; included in `test_repo_links.py`; `tests/test_kinsta_client.py` 5/5.
- Gate: `bash seo/check.sh` → **ALL GREEN** (Python 3.10, linked VM).
- Verification pass (same day): **fixed `kinsta_rpc.sh` classifying by grepping the whole response** — status codes inside a fetched log (403/500/429) would have marked good fetches as failed; it now reads only the JSON-RPC envelope (`error`, `result.isError`), stderr only when there is no answer (`test_kinsta_client.py` 6/6 incl. the real fixtures). `degrade_for_html` keeps an unknown or malformed chart as a code block instead of dropping it. `analyze_logs.py` re-exports by explicit import lists (pyflakes-clean), `log_classify.py` imports explicit names; fixture `context.json` identical to pre-split with access + error data (`--hours 100000`). Stale refs fixed: `seo-backlink-check` `.roo/mcp.json`, `charts.md` chromium note, report-export Output Structure, `COMMANDS.md` report location; `resolve.py` dead `MCP_JSON` removed; kinsta/report-export SKILL.md define `REPORT_PATH`/`SITE`/`PDF_PATH`. Gate ALL GREEN without and with typst (CI-equivalent).

### 2026-11-04 — `billion-context` adjacent `output_config` & assistant-prefill host patch (`plans/patch-billion-context-output-config.py`)
- Updated `plans/patch-billion-context-output-config.py` (`--apply` / `--revert` / `--with-fold-patches`) for `/home/francesco/.pi/agent/npm/node_modules/billion-context/dist/{index.js,agent/pi-native.js,agent/opencode-native.js}` (read-only mount inside sandbox).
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
- Checked and **rejected** two tempting claims: the `gsc.pagespeed`/`gsc.pagespeed_a11y` "duplicate" Lighthouse run is unproven (`seo/tool-schemas.json` declares no default for `category`); `kinsta-logs` isolation is a **policy invariant** (`activeContext.md`), not an anti-pattern.
- **Gate status this sandbox:** `bash seo/check.sh` → `FAILURES (rc=1)`, solely `seo/tests/test_runs.py` 5/7 (`test_a_relative_root_inside_the_repo_must_be_git_ignored:46`, `test_run_root_inside_repo_must_be_ignored:65`, `TypeError: argument of type 'NoneType' is not a container or iterable`). Root cause is environmental: `git check-ignore -q` exits **128** — `fatal: failed to read /mnt/backup/BACKUP/WWW/AUTOMATIONS/.git/commondir: Permission denied` — not a regression. Do not weaken those tests; a real fix is the fail-closed guard above.

### 2026-11-02 — agent loop wiring (A1+B1+C1+D2)
- `AGENTS.md`: new **Verification gate** bullet naming `bash seo/check.sh`; `.roo/rules/loop.md` rewritten (it told Roo to run `python verify.py`, which does not exist).
- `.pi/extensions/verify-gate.ts` (new): mtime fingerprint of `seo/` + `.agents/skills/`, gate run at `agent_end`, failures fed back with `pi.sendUserMessage`, max 2 auto-retries, `PI_VERIFY_GATE=0` kill switch. Verified with a Node stub (register + no-op + failure path), not yet with a live session.
- C1 was a correction, not a change: thinking is already `high` (`PI_REASONING_LEVEL=high`); the VS Code key `pi-code-gui.defaultThinkingLevel` is dead because only `cdervis.vscode-pi` is installed.
- D2 reversed the same day: sandbox is now `workspace` (see the next entry) — supervised-only was the decision until the owner asked for every autonomy lever.

### 2026-11-02 — autonomy levers (sandbox, worktrees, profiles, CI)
- `.vscode/settings.json` (new): `pendant.worktrees.setupCommands` — copies the gitignored local config from the main worktree (`git rev-parse --git-common-dir`): `.mcp.json` (guarded by `git check-ignore -q .mcp.json`), the `.roo/mcp.json` → `../.mcp.json` symlink, and `.pi/extensions` + `.pi/settings.json` (the gate extension is otherwise missing in a fresh worktree because `.pi/` is gitignored). Verified end-to-end in a throwaway worktree.
- `~/.config/Code - OSS/User/settings.json`: `pendant.restoreLastSessionOnStartup: true`, `pendant.sandbox.mode: workspace`, `pendant.sandbox.allowWrite: [~/Downloads/kinsta-logs, ~/.cache]` (report artifacts land outside the repo). These two sandbox keys are **machine-scoped**, so workspace settings silently ignore them — they must stay in user settings. Rollback = `off`.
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

## Upcoming

- **Security**: rotate the Tavily and Kinsta API keys exposed in the previously-tracked `.roo/mcp.json` (now untracked) and now also present in `.mcp.json` (gitignored as of 2026-11-02); review the auto-approve lists. **Decided 2026-11-02: rotation declined (option C2) — keys stay in the gitignored `.mcp.json`; risk accepted by the owner, do not re-raise unless exposure changes.** Config layout also settled: keep the `.roo/mcp.json` → `../.mcp.json` symlink, no template/generator, no drift check (A1+B3); stale `.roo/mcp.json.bak` deleted.
- **DataForSEO** — connect (`.roo/mcp.json` + `servers.dataforseo.configured` in `seo/capabilities.json`) to enable `seo-backlink-check` and the SERP/competitor sections; then set `serp_locations` in the profile.
- **Search Console bulk export to BigQuery** — owner decision; only route to history beyond 16 months (no backfill: starts when enabled).
- **SEO sheet Apps Script** — switch it to read `seo/config/rules/pbservices.ge.json` (needs the script code).
- **Tavily schema cache** — run `python3 seo/mcp_client.py tavily` locally so `--validate-cached` covers `web.*`.
- **Google Business Profile** — connect to unlock map-pack analysis for local markets (`seo-audit`).

## kinsta-logs maintenance (2026-11-04)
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
