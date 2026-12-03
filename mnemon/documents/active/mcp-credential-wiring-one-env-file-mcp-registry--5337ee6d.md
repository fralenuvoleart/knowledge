---
id: "5337ee6d-7589-4ad9-8bec-a401bba27292"
title: "MCP credential wiring: one env file → mcp-registry.mjs → per-server env (no secrets in profile)"
description: "Where the `analytics`, `search-console`, `google-ads` MCP keys actually live (checked 11 Nov 2026): single ~/.config/dsh/credentials.env read by ~/.dsh/connectors/mcp-registry.mjs and handed to each child by launch-mcp.mjs; variable-to-server map, the Google service-account path indirection, and why PAGESPEED_API_KEY never reaches search-console."
status: "active"
created_at: "2026-11-11T09:50:10.694Z"
updated_at: "2026-11-11T09:50:10.694Z"
content_hash: "845aafac0589c91c9495bad5e5f45e48de799bc9a23229f92ce79f7ecd9c6e0e"
source_paths:
  - ".dsh/connectors/mcp-registry.mjs"
  - ".dsh/connectors/launch-mcp.mjs"
  - ".dsh/connectors/server.mjs"
  - ".config/dsh/credentials.env"
session_ids:
  - "5696f317-a7fa-4861-bd8a-17440a0f19ec"
memory_body_ids:
  []
---

# Where the MCP credentials actually live

Established 11 Nov 2026, when the user pointed at the three `mcpServers` JSON blocks (with values
redacted) and asked where those keys are. Answer: **not in any config the user edits** — they are read
from one env file at startup and injected per server.

## The chain (three files, one secret source)

| Layer | Path | Role |
|---|---|---|
| Secret source | `~/.config/dsh/credentials.env` (mode 600, ~1.3 KB, 8 keys) | the only place values live |
| Resolver | `~/.dsh/connectors/mcp-registry.mjs` | loads the env file (`loadEnv`, L35–50) and builds a per-server `{command, args, env}` spec (`resolveServer`, L52–104) |
| Launcher | `~/.dsh/connectors/launch-mcp.mjs` | `node launch-mcp.mjs <serverName>` spawns the child with `{...process.env, HOME, ...spec.env}` |

So a pasted `mcpServers` block is **output**, not source. Editing it changes nothing; edit
`credentials.env` and restart the session (MCP servers are spawned at startup, so a running session
keeps the old env).

Env file override: `DSH_CONNECTORS_ENV`. Repo root override: `DSH_REPO_ROOT` (fallback
`~/code/automations`, located by probing `seo/mcp-servers/google-ads-planner`).

## Variable → server map

| Key in `credentials.env` | Reaches |
|---|---|
| `GOOGLE_SA_JSON_PATH` | becomes `GOOGLE_APPLICATION_CREDENTIALS` for `analytics`, `google-ads`, `google-ads-planner` (`GOOGLE_APPLICATION_CREDENTIALS` is also accepted as a fallback, `mcp-registry.mjs:54`) |
| `GOOGLE_CLOUD_PROJECT` | same three Google servers |
| `KINSTA_API_KEY`, `KINSTA_COMPANY_ID` | `kinsta` |
| `TAVILY_API_KEY` | `tavily` |
| `DEFAULT_GA4_PROPERTY`, `DEFAULT_GSC_SITE` | defaults only (currently `353738640`, `https://pbservices.ge/`) |
| `PAGESPEED_API_KEY` | read by `~/.dsh/connectors/server.mjs:522` for the `pagespeed` tool; **empty** — PageSpeed falls back to the anonymous worldwide quota |

## Two traps worth remembering

1. **The Google "key" is a file path, not a string.** `GOOGLE_SA_JSON_PATH` points at the
   service-account JSON (`/mnt/backup/BACKUP/DB/AUTH/pb-services-service-account-key.json`); that file
   is the credential. Note its mode is world-readable (`755`) while `credentials.env` is `600`.
2. **`search-console` deliberately gets `env: {}`.** The server is started with `npx -y
   search-console-mcp@2.1.4` and no env, so even a filled-in `PAGESPEED_API_KEY` would never reach it —
   its own OAuth/credentials must come from elsewhere. Do not debug GSC by "missing" env vars here.

## Verification performed

With the credentials as they are: Google Ads answered for customer `5963609731`; `search-console`
connected (2 sites) and GA4 property `353738640` read OK. So the single env file is genuinely what is in
use — no second copy in profiles or patches.

## Related

- Kinsta-specific defect and the vendored fix: see documents `f1f1b5ec-ae25-4178-abe3-854c1b9e8d09`
  and `cdd0daf1-3165-41fe-8183-ca28d73e3000`.
- The GSC service-account 403 trap (project mismatch) is documented in
  `00483286-2497-4302-8cef-e08b9b442dfd`; the working `search-console` MCP reaches the API by another
  route, which is consistent with trap 2 above.
