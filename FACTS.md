# Operational Facts

Shared cross-project environment facts. Readable from any tool (`USER.md` points here).
One fact, one place — update here when a path, port, limit, or default changes.

## Default Site (`pbservices.ge`)

| Resource | Value |
|---|---|
| GA4 | property `353738640` ("PB services - GA4", read-only service account) |
| Search Console | `https://pbservices.ge/` |
| Kinsta site | `d764a7a4-6dab-4b52-bc7a-9e6772c34fe2` ("pbservicesge") |
| Site profile | `~/code/automations/seo/config/sites/pbservices.ge.json` |
| Reports | `~/Documents/Reports/pbservices.ge/` |
| Monday.com default board | `18392721321` (workspace "PB SERVICES", id `5131062`) |
| Own cache warmer IP | `193.122.108.213` (not a bot) |

Other sites exist (`sc-domain:pbproperty.ge`, `pbproperty`, `pbnova.com`, `pbserver.kinsta.cloud`) — not default, no site profile yet.

## Kinsta Access & Quirks

- **SSH (key-based, no password):**
  - Live prod (`pza-pbservicesge-live-prod`, root `/www/pbservicesge_706/public/`): `ssh -o BatchMode=yes pbservicesge@89.168.108.245 -p 51137`
  - Staging: `ssh -o BatchMode=yes pbservicesge@89.168.108.245 -p 27571`
- **Kinsta MCP `logs_get`:** accepts only the enum `error`, `access`, `kinsta-cache-perf` (not `error.log` / `access.log`).

## Credentials

- Two stores (never copy values into chat, patches, memory, or git):
  1. `~/.config/dsh/credentials.env` (mode 600) — DSH MCP servers.
  2. `~/code/automations/.mcp.json` (gitignored) — `kinsta-logs` and `seo/pipeline.py` (includes PageSpeed key under `mcpServers["search-console"].env`).
- Service account: `pbs-service-account@pb-services-1729760938249.iam.gserviceaccount.com`.
- Env or MCP registry changes require a full session restart.

## Analytics & API Quirks

- **Search Console / GA4 lag:** Search Console finalises ~3 days late, GA4 ~2 days late. Label the tail provisional.
- **GSC "Generative AI features" UI export:** impressions only (no clicks, CTR, positions, or queries — cannot join to conversions). Validate transcriptions by checking the daily series sums to device totals. Additive vs subset of normal web impressions is unconfirmed.
- **Microsoft Clarity Export API:** `GET https://www.clarity.ms/export-data/api/v1/project-live-insights` with `Authorization: Bearer <CLARITY_API_TOKEN>` (in `~/.config/dsh/credentials.env`). Params: `numOfDays` (1–3), `dimension1/2/3` — use `"Country"` (not `"Country/Region"`), `"Device"`, `"URL"`, `"OS"`, `"Browser"`, `"PageTitle"`, `"ReferrerUrl"`, `"Source"`, `"Medium"`, `"Campaign"`, `"Channel"`. Limits: 10 req/project/day, last 1–3 days, 1,000 rows.
- **`pbservices.ge` lead analysis:** webforms only (WhatsApp/Telegram incomplete); only Monday.com excludes staff/test entries; <10 leads/day in Monday is suspiciously low; Russia/Uzbekistan throttling is an established user fact; ~1 s load differences are not root causes.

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
