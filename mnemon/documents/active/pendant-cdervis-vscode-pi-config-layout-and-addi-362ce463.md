---
id: "362ce463-8aab-4e10-848e-1ea04742e306"
title: "Pendant (cdervis.vscode-pi) config layout and adding a second OpenRouter key (Nov 2026)"
description: "Where the Pendant VS Code extension actually keeps credentials and model config (~/.pi/agent, not VS Code settings), and the verified route to a second key for the same provider via a custom provider entry in models.json."
status: "active"
created_at: "2026-11-22T07:45:07.222Z"
updated_at: "2026-11-22T07:45:07.222Z"
content_hash: "3f5dcb8b66481d23a577218bb6507daf3b45ec830e93e5bd6325346ccb02b699"
source_paths:
  - ".pi/agent/auth.json"
  - ".pi/agent/models.json"
  - ".pi/agent/settings.json"
  - ".config/Code - OSS/User/settings.json"
session_ids:
  - "495fcc62-be62-44a8-b8dd-d9ad564fab2b"
memory_body_ids:
  []
---

# Where Pendant keeps its config

Investigated on Code OSS after the user could not find where the extension holds its API keys.
Pendant is the extension id `cdervis.vscode-pi`; its runtime agent directory is **`~/.pi/agent/`**
(resolved in the bundle from `getAgentDir()`), *not* the VS Code user settings file.

| File | Contents |
|---|---|
| `~/.pi/agent/auth.json` | Provider credentials keyed by provider id (e.g. `openrouter` with `type: oauth` and access/refresh, or `type: api_key`). One entry per provider. |
| `~/.pi/agent/models.json` | `$schema: https://pi.dev/schemas/models.schema.json`; `providers.<id>` holds overrides and custom providers (display name, `baseUrl`, `api`, `apiKey`, `models[]`). |
| `~/.pi/agent/settings.json` | `defaultModel` (currently `openrouter/~deepseek/deepseek-flash-latest`), `packages`, `defaultThinkingLevel`, compaction settings. |
| `~/.config/Code - OSS/User/settings.json` | Only `pendant.*` behaviour settings — no credentials, which is why nothing key-shaped showed up there. |

## One credential per provider — a second key needs a second provider

The extension's own dialog string is explicit: *"Replaces the saved API key. Pi keeps one credential
per provider."* Verified against the shipped locales (`settings/en.ploc.br`, `shared/en.ploc.br`:
"API key · from {source}", "API key · from models.json", "API key · auth.json", "Use OAuth or an API
key. Pendant saves credentials in auth.json."). So there is **no second OpenRouter slot**: a second
OpenRouter key has to arrive as another provider id with its own base URL.

Two routes, both equivalent:

1. **In the app** — Settings → Providers → *Add custom provider*: provider id (e.g. `openrouter2`),
   Base URL `https://openrouter.ai/api/v1`, API format `openai-completions`, paste the key, add models.
   The custom-provider form validates id format (`/^[a-z0-9]+(?:[-_.][a-z0-9]+)*$/`), rejects
   credential-bearing or non-HTTPS base URLs, and warns when the id overrides a built-in provider.
2. **By hand** in `models.json`, as a sibling of `openrouter`:

```json
"openrouter2": {
  "name": "OpenRouter (second key)",
  "baseUrl": "https://openrouter.ai/api/v1",
  "api": "openai-completions",
  "apiKey": "$OPENROUTER_KEY_2",
  "models": [{ "id": "google/gemini-4-neon" }]
}
```

`apiKey` in `models.json` accepts a literal key, `$ENV_VAR` interpolation, or `!command` output — that
field is how a custom provider carries its credential instead of `auth.json`.

Its models then appear as `openrouter2/<model-id>` in the picker, separate from the existing
`openrouter/...` entries, and the first key stays untouched.

State at time of writing: the `openrouter2` entry had **not** been added; the user was asked whether to
add it and with which key/env variable. No secret values recorded here.

Related: `b0d97ebd-c132-4af9-a2d1-aa68dd0e6b7d` covers a different Pendant question (why chats open
permanent editor tabs), same extension.
