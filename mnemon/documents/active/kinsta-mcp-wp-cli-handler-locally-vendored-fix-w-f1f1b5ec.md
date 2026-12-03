---
id: "f1f1b5ec-ae25-4178-abe3-854c1b9e8d09"
title: "Kinsta MCP WP-CLI handler — locally vendored fix (wrong endpoint + missing polling)"
description: "Why kinsta.environments.wp-cli returned NOT_FOUND for every environment, the vendored patched copy under ~/.dsh/connectors/kinsta-mcp-fixed, the registry entry that launches it, the revert path, and the direct REST fallback for run-wp-cli-command."
status: "active"
created_at: "2026-11-10T07:00:56.934Z"
updated_at: "2026-11-10T07:00:56.934Z"
content_hash: "f9b4db169e49545de01c2cab4de237f5f9d7e9d78a2a597777a29497f7762db0"
source_paths:
  []
session_ids:
  - "097a4eeb-8875-42d4-9abc-488615030f9f"
memory_body_ids:
  []
---

# Kinsta MCP — WP-CLI tool, vendored fix

Side work of the fralenuvole fix pass (`7fd50f6d-afe7-48e3-b02f-5e20600d1847`). Not part of the plugin
repo; the patch lives in the DSH connectors directory (`~/.dsh/connectors/`).

## Symptom

`mcp__kinsta__environments_wp-cli` answered `404 / environment was not found` for **every** environment,
including valid ones. Site, environment and log tools were unaffected.

## Two faults in upstream `kinsta-mcp@1.0.3`

1. **Wrong route.** It posts to `/environments/{env_id}/wp-cli`. The real endpoint is
   `POST /sites/environments/{env_id}/run-wp-cli-command`.
2. **Async, never polled.** That endpoint answers `202` with `{operation_id}`; the command output only
   exists at `GET /operations/{url-encoded operation_id}` → `data.result`. Upstream returns the 202 body
   and stops, so even on the correct route the caller would get an id, not output.

`kinsta-mcp@1.1.0` fixes only the route, not the polling — upgrading alone does not solve it.

## What is installed

- `~/.dsh/connectors/kinsta-mcp-fixed/` — copy of the installed 1.0.3 package with `dist/index.js`
  changed in the WP-CLI handler only: correct endpoint, then poll the operation (1.5 s, then every 3 s,
  up to 40 tries), return `{operation_id, output}`. `PATCH.md` documents the change. `node_modules/` was
  copied from the existing install, so no network is needed; tool names and schemas are unchanged, so the
  `kinsta-tools.json` whitelist still applies as-is.
- `~/.dsh/connectors/mcp-registry.mjs` — the `kinsta` server entry launches
  `node ~/.dsh/connectors/kinsta-mcp-fixed/dist/index.js` instead of `npx -y kinsta-mcp@1.0.3`, with a
  comment explaining why.

## Verification

Spoken to over MCP stdio exactly as DSH does it (`initialize`, then `tools/call`):

```
initialize → kinsta-mcp 1.0.3
call → { "operation_id": "environment:run-wp-cli-command-3699ea1f…", "output": "https://…\n" }
call → { "operation_id": "environment:run-wp-cli-command-7f90cb9d…", "output": "en\n" }
```

DSH spawns MCP servers at startup, so a running session keeps the old process; the fix is live only after
an app restart or a new session.

## Known limit

The command runs asynchronously on Kinsta's side. A slow command (a full `wp db export`, say) can outlast
the ~40 polls (≈2 minutes); the tool then returns the operation id with a timeout note and the caller must
poll `GET /operations/{id}` itself.

## Fallback if the tool is unavailable

```
POST https://api.kinsta.com/v2/sites/environments/{env_id}/run-wp-cli-command
     {"wp_command": "wp option get siteurl"}
→ 202 {"operation_id": "…"}
GET  https://api.kinsta.com/v2/operations/{url-encoded operation_id}
→ {"status":200,"data":{"result":"…"}}
```

Credentials `KINSTA_API_KEY` / `KINSTA_COMPANY_ID` live in `~/.config/dsh/credentials.env` (never print).

## Revert

Change the `kinsta:` entry in `mcp-registry.mjs` back to
`command: '/usr/bin/npx', args: ['-y', 'kinsta-mcp@1.0.3']`.
