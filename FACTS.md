# Operational Facts

Shared cross-project environment facts. Readable from any tool (`USER.md` points here).
One fact, one place — update here when a path, port, limit, or default changes.

## Default Site (`pbservices.ge`)

| Resource | Value |
|---|---|
| GA4 | property `353738640` ("PB services - GA4", read-only service account) |
| Search Console | `https://pbservices.ge/` |
| Google Ads | customer ID `5963609731` |
| Kinsta site | `d764a7a4-6dab-4b52-bc7a-9e6772c34fe2` ("pbservicesge") |
| Site profile | `~/code/automations/.agents/skills/data-engine/config/sites/pbservices.ge.json` |
| Reports | `~/Documents/Reports/pbservices.ge/` |
| Semrush (3 projects + CSV drop-ins) | `~/code/knowledge/projects/pbservices/semrush.md` (CSVs in `~/Documents/Reports/pbservices.ge/semrush/`; MCP intentionally off) |
| Monday.com default board | `18392721321` (workspace "PB SERVICES", id `5131062`) |
| Own cache warmer IP | `193.122.108.213` (not a bot) |

Other sites exist (`sc-domain:pbproperty.ge`, `pbproperty`, `pbnova.com`, `pbserver.kinsta.cloud`) — not default.

## Kinsta Access & Quirks

- **SSH (key-based, no password):**
  - Live prod (`pza-pbservicesge-live-prod`, root `/www/pbservicesge_706/public/`): `ssh -o BatchMode=yes pbservicesge@89.168.108.245 -p 51137`
  - Staging: `ssh -o BatchMode=yes pbservicesge@89.168.108.245 -p 27571`
- **Kinsta MCP:** `.mcp.json` runs upstream `kinsta-mcp@1.0.3` unfiltered (its `environments_wp-cli` handler 404s; no skill script uses it — WP-CLI goes over SSH). The 11-tool filter (`~/.dsh/connectors/kinsta-tools.json`) and the patched copy (`~/.dsh/connectors/kinsta-mcp-fixed`) apply only inside DSH.
- **Edge cache:** sites run Kinsta Edge Caching with the Cloudflare integration; a purge that changes nothing means Cloudflare or the WP page cache is still serving.
- **Kinsta MCP `logs_get`:** accepts only the enum `error`, `access`, `kinsta-cache-perf` (not `error.log` / `access.log`).

## Credentials

- Single secrets file (never copy values into chat, patches, memory, or git):
  1. `~/.config/automations/credentials.env` (mode 600) — canonical store for all API keys and service-account paths (`~/.config/dsh/credentials.env` is a compatibility symlink for DSH).
  2. `~/code/automations/.mcp.json` (gitignored) — generated, never hand-edited: `node tools/render-mcp-config.mjs` renders `.mcp.json.example` + the credentials file above; `--check` exits 1 on drift. Servers launch directly (npx / venvs), not through `~/.dsh/connectors` (restored 2026-12-02; a hand-edited copy routed `kinsta` and `search-console` via `mcp-filter.mjs` and broke when the repo layout moved).
- Service account: `pbs-service-account@pb-services-1729760938249.iam.gserviceaccount.com`.
- Env or MCP registry changes require a full session restart.

## Skills & On-Demand Connections

- **Centralized skills & prompts:** `~/code/automations/.agents/skills/` is the single source of truth for repo skills (registered globally in Antigravity via `~/.gemini/config/skills.json`, in Pi via `~/.pi/agent/settings.json` `skills`, and in DSH via `~/.dsh/skills`). Global skills (`~/code/knowledge/skills/`) are symlinked into `~/.gemini/config/skills/` (Antigravity) and `~/.agents/skills/` (Pi). `~/code/knowledge/prompts/` is symlinked to `~/.pi/agent/prompts`.
- **Global Antigravity hooks:** `~/.gemini/config/hooks.json` runs `~/.gemini/config/hooks/plain-language-gate.sh` once per tool-using turn (`PreInvocation`, `invocationNum === 1`) to enforce plain-English translation of tool findings before replying.
- **On-demand MCP runner (from any repo, when MCP isn't mounted):** neither Antigravity (`~/.gemini/config/mcp_config.json` = `{}`) nor Pi mounts global MCP servers; `~/code/automations/.mcp.json` holds the 6 servers (5 Google/Kinsta + `open-seo-crawler`, lazily mounted by `pi-mcp-adapter` inside `automations`). From any repo, call `MCPClients().call(server, tool, args)` in `~/code/automations/.agents/skills/data-engine/scripts/mcp_client.py` using `~/code/automations/.venv/bin/python` for `kinsta`, `search-console`, `analytics`, `google-ads`, `google-ads-planner`, or `open-seo-crawler` (requires the local app running on `http://127.0.0.1:5002`). It reads `~/code/automations/.mcp.json`, spawns only the requested server, and exits. Cached tool schemas: `~/code/automations/.agents/skills/data-engine/tool-schemas.json`. (Shared data layer = the `data-engine` skill, formerly the top-level `seo` folder, moved 2026-12-02.)
- **Monday.com:** GraphQL API with `MONDAY_TOKEN` in `~/.config/automations/credentials.env` (canonical for AGY and Pi; MCP `monday` filtered by `~/.dsh/connectors/monday-tools.json` exists in DSH only).
- **Respond.io:** Developer API (`https://api.respond.io/v2`) with `RESPOND_IO_TOKEN` in `~/.config/automations/credentials.env` (spaceId `449441`).

## Analytics & API Quirks

- **Search Console / GA4 lag:** Search Console finalises ~3 days late, GA4 ~2 days late. Label the tail provisional.
- **GSC "Generative AI features" UI export:** impressions only (no clicks, CTR, positions, or queries — cannot join to conversions). Validate transcriptions by checking the daily series sums to device totals. Additive vs subset of normal web impressions is unconfirmed.
- **RUM beacon data (replaces Microsoft Clarity):** Clarity is retired; real-user performance data lives in the custom `fralenuvole` RUM beacon pipeline (used by the `website-analysis` skill).
- **`pbservices.ge` lead analysis:** GA4 tracks webforms and clicks on WhatsApp/Telegram buttons, while actual WA/TG conversions are only available in Monday.com; webform data is available in both GA4 and Monday.com. Only Monday.com excludes staff/test entries; <10 leads/day in Monday is suspiciously low; Russia/Uzbekistan throttling is an established user fact; ~1 s load differences are not root causes.

## Repository & Shell Traps

- **`~/code/automations` commit gate:** `core.hooksPath` is deliberately unset (2026-11-20); run `bash check.sh` by hand. Never reinstall the hook or use `--no-verify`.
- **Report PDF export:** use the `report-export` skill (`~/code/automations/.agents/skills/report-export`, Typst dashboard theme + `export_pdf.py --strict`), not ad-hoc WeasyPrint.
- **`fralenuvole` plugin:**
  - Option keys must not start with `debug_` (`assets/css/admin-ui.css:408` hides them when `WP_DEBUG` is off); use `debugger_*`. Renaming an option key resets it to 0 and deletes the kill-switch marker — re-enable after deploy.
  - Re-derive `dirname( __DIR__, N )` on any file move (`core/debugger/rum/rum-receiver.php:25` uses `N = 5`).
  - `FRL_RUM_COLUMNS` order is the contract with `rum.py` `COLS` in `automations`.
  - Invariant tests must end with `frl_test_done();` or failures exit 0. Check phpcs via `vendor/bin/phpcs -q; echo $?`.
- **Shell / git:**
  - Never export `GIT_DIR` at a shadow repo (children inherit it and write to the wrong repo).
  - Never run `pkill -f <pattern>` when `<pattern>` appears in your own command line.
