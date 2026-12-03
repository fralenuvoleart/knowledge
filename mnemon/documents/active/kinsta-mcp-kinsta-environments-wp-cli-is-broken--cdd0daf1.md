---
id: "cdd0daf1-3165-41fe-8183-ca28d73e3000"
title: "Kinsta MCP `kinsta.environments.wp-cli` is broken (v1.0.3): wrong path, and the raw-API workaround that works"
description: "Diagnosis of the Kinsta MCP wp-cli tool 404 (wrong endpoint path in kinsta-mcp 1.0.3), the correct API route, and the direct-API procedure (202 + operation_id polling) that runs WP-CLI anyway; all other Kinsta MCP tools and the credentials are fine."
status: "active"
created_at: "2026-11-10T06:38:03.909Z"
updated_at: "2026-11-10T06:38:03.909Z"
content_hash: "ab4a3dec1470884721e199a95fb7a54e4d1904904befb48a57f8868c172e7d7b"
source_paths:
  []
session_ids:
  - "c042f86a-17a2-4279-8383-81f6117a2379"
memory_body_ids:
  []
---

# Kinsta MCP `environments.wp-cli` returns 404 for every environment — tool defect, not credentials

Established 10 Nov 2026 while working on `pbservices.ge`. The user asked why Kinsta access worked in
other codebases but not here. Answer: **access works everywhere; exactly one tool is wrong.**

## The defect

`kinsta.environments.wp-cli` (package `kinsta-mcp` **1.0.3**, launched via `npx`) posts to

```
POST /sites/environments/{env_id}/wp-cli          ← what the tool does
```

Read from the server source in the npx cache: `~/.npm/_npx/.../kinsta-mcp/dist/index.js`
(the `wp-cli` tool registration block, around the `/environments/${args.env_id}/wp-cli` path).

That route does not exist in Kinsta's API, so every call 404s with
`{"message":"Not Found","path":"/sites/environments/<env_id>/wp-cli"}`. The surfaced symptom reads like
"environment was not found", which misleads — the environment id is fine.

Kinsta's own OpenAPI file (`kinsta-openapi.yaml`, downloaded copy `/tmp/kinsta-api.yaml`) gives the real
route at line 9440:

```
POST /sites/environments/{env_id}/run-wp-cli-command
  operationId: runWPCLICommand
  202 → { operation_id }        # asynchronous: poll the operation
```

Body schema at `kinsta-openapi.yaml:3702-3711`:

```yaml
wp_command:
  type: string
  maxLength: 5000
  pattern: ^wp\s+[a-zA-Z0-9_\-./:=@'\s]+$
```

So the tool is missing `/sites` **and** replaces the final segment with `wp-cli`.

## What still works, confirmed this session

`kinsta.ping`, `sites_list`, `sites_get`, `environments_list`, `logs_get`, `operations_status`,
`edge-cache_clear`, `tools_clear-cache`, `tools_restart-php`, `backups_list`, and raw bearer-token calls
to `https://api.kinsta.com/v2`. Credentials (`KINSTA_API_KEY`, `KINSTA_COMPANY_ID`; key set = yes) are
not the problem. Tool filter file: `~/.dsh/connectors/kinsta-tools.json` (11 tools).

## Workaround — call the API directly and poll

1. `POST https://api.kinsta.com/v2/sites/environments/{env_id}/run-wp-cli-command`
   with `Authorization: Bearer $KINSTA_API_KEY` and body `{"wp_command": "wp ..."}`.
2. Expect **202** plus `operation_id`, e.g. `environment:run-wp-cli-command-<uuid>`.
3. `GET https://api.kinsta.com/v2/operations/{operation_id}` until status 200 with
   `data.result` holding the command's stdout.

Multiple commands can be batched into one `wp_command` joined by `;` / newlines; the returned `result`
is the concatenated output, which is fine for `wp option get`, `wp plugin list`, `wp core version`.

## Rule

When a Kinsta MCP tool 404s, read the path it builds against `kinsta-openapi.yaml` before concluding
anything about credentials, site ids or environment ids. A 404 with the path echoed back is a routing
defect in the connector, and the direct API is the fallback.

## Verification this unblocked (live, 5.8.8, 10 Nov 2026)

WP 7.1.4; `show_on_front=page`, `page_on_front=7`; Polylang `force_lang=1`, `hide_default=1`,
`redirect_lang=1`; `frl_disable_comments=1`; `frl_disable_rewriter=0`; `frl_disable_translator=0`;
`frl_translator_taxonomies=0`; `frl_plugin_version=5.8.8`; `DISABLE_WP_CRON=1`; active theme `pbs`;
object cache `redis-cache`. Site id `d764a7a4-6dab-4b52-bc7a-9e6772c34fe2`.
