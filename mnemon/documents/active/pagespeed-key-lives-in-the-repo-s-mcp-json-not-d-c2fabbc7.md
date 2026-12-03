---
id: "c2fabbc7-0ee9-4b68-beb0-bbd868a7e9a6"
title: "PageSpeed key lives in the repo's `.mcp.json`, not DSH's credentials.env — two credential routes and the pending wiring fix"
description: "Where PAGESPEED_API_KEY actually is (repo ~/code/automations/.mcp.json → search-console env, read by seo/mcp_client.py), why the chat session still sees the anonymous quota after the value was added to ~/.config/dsh/credentials.env, and the one-line mcp-registry.mjs fix still required. Checked 11 Nov 2026."
status: "active"
created_at: "2026-11-11T10:07:49.643Z"
updated_at: "2026-11-11T10:07:49.643Z"
content_hash: "ebf14953997ba2336d31dc29a1b17369ae7940d83de173a6929ffaa666f18c91"
source_paths:
  - "code/automations/.mcp.json"
  - "code/automations/seo/mcp_client.py"
  - "code/automations/.agents/skills/kinsta-logs/scripts/perf_field.py"
  - ".dsh/connectors/mcp-registry.mjs"
  - ".config/dsh/credentials.env"
session_ids:
  - "1a1225ad-bddd-4f0b-8a51-326a332063f9"
memory_body_ids:
  []
---

# Two credential routes, and the PageSpeed key that only one of them has

Checked 11 Nov 2026 on `pbservices.ge`, after the user asked where the PageSpeed key is because the
`kinsta-logs` skill uses it. Corrects a wrong first answer: the key is **not** only in
`~/.config/dsh/credentials.env`.

## The two routes are independent

| Route | Config file | Read by | Reaches |
|---|---|---|---|
| DSH runtime (this chat) | `~/.config/dsh/credentials.env` (mode 600) | `~/.dsh/connectors/mcp-registry.mjs` builds each server's `{command,args,env}`; `launch-mcp.mjs` spawns it with `{...process.env, HOME, ...spec.env}` | `mcp__analytics__*`, `mcp__search-console__*`, `mcp__kinsta__*`, `mcp__tavily__*`, `mcp__google-ads*` |
| Repo pipeline / skills | `~/code/automations/.mcp.json` (gitignored, untracked — sole copy on disk) | `seo/mcp_client.py` (`MCP_JSON = ROOT/.mcp.json`; `MCP_CONFIG` overrides, relative = from repo root) | `seo/pipeline.py` and the `kinsta-logs` scripts |

`kinsta-logs` gets real-user speed through that second route: `perf_field.py` calls
`clients.call("search-console", "pagespeed_analyze", …)`; `orchestrator.py` saves `pagespeed.json`;
`perf_analyze.py` parses it. Without the server the report still builds and states why the tile is empty.

## Where the PageSpeed key actually is

`~/code/automations/.mcp.json`, around line 50, under
`mcpServers["search-console"].env.PAGESPEED_API_KEY`. A 39-character Google key (`AIza…` prefix).
The value is not reproduced here on purpose; identify it by file+key, length, or SHA-256, never by echo.

DSH's `credentials.env` had the same variable name with **no value**, and the `search-console` entry in
`mcp-registry.mjs` still passes `env: {}`. A filled-in env var alone therefore changes nothing: the
launcher hands the child only the variables listed in the registry spec.

## State of the user's fix (half done, verified)

1. User added the value to `credentials.env`. Verified: 39 chars, `AIza` prefix, SHA-256 prefix
   `6c74ae6e` — identical to the `.mcp.json` copy, so it is the same key, byte for byte.
2. `mcp-registry.mjs` was **not** touched (mtime still 10 Nov 2026); `search-console` is still
   `env: {}`. The running `search-console-mcp` processes had no `PAGESPEED_API_KEY` in their
   environment, so this session still runs PageSpeed on the shared anonymous quota.

Proof method that works for any MCP server: `pgrep -af <server>`, then grep the variable in
`/proc/<pid>/environ` (`tr '\0' '\n' < …`). Cheaper and more decisive than calling the tool.

## Pending fix

`~/.dsh/connectors/mcp-registry.mjs`, `search-console` entry:

```js
env: { PAGESPEED_API_KEY: env.PAGESPEED_API_KEY || '' },
```

Then restart the session — MCP servers are spawned at startup, so a running session keeps the old env.
Not applied yet; it was offered and awaits approval.

## Evidence the key itself is good

Direct call to the PageSpeed Insights API with the stored value returned **HTTP 200** with both
`loadingExperience` (CrUX field data) and `lighthouseResult` for `https://pbservices.ge/`. So the
credential is valid; only the chat-side wiring is missing.

## Related

- DSH-side map of every variable to its server, plus the Google service-account path indirection
  (`GOOGLE_SA_JSON_PATH` → `GOOGLE_APPLICATION_CREDENTIALS`, `/mnt/backup/BACKUP/DB/AUTH/…`,
  world-readable 755 while the env file is 600): document `5337ee6d-7589-4ad9-8bec-a401bba27292`.
  Note that document predates this finding and states `search-console` "deliberately gets `env: {}`" —
  the value is now present in `credentials.env`; only the registry line is missing.
