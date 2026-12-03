---
id: "0bbbb071-00b2-4071-ae20-9fb2542e2903"
title: "DSH: adding an OpenRouter model that the bundled pi-ai catalog does not ship (google/gemini-4-neon, Nov 2026)"
description: "Diagnosis and fix recipe for the dsh-llm-pi-ai error caused by a post-release model missing from the installed pi-ai catalog: protocol comes from the catalog, `api` is provider-scoped only, and the `openrouter` route mixes two protocols — so the model needs its own provider route."
status: "active"
created_at: "2026-11-23T04:59:05.923Z"
updated_at: "2026-11-23T04:59:05.923Z"
content_hash: "73cf4879049992efe1384f80b269dc885f6a13356a8292c04a7027e3f95d6622"
source_paths:
  []
session_ids:
  - "059356c7-de58-4dc6-ae78-1b78de44d782"
memory_body_ids:
  []
---

# Adding an OpenRouter model the bundled pi-ai catalog does not ship

Investigated 2026-11-23 in the desktop DSH install, for `google/gemini-4-neon` (OpenRouter published it
2026-11-18, after the build was packaged). Reusable for any "model not in catalog" failure through the
`@deepseek-ai/dsh-llm-pi-ai` adapter.

## Symptom

A `models:` entry added under `providers.openrouter` in `~/.dsh/profiles/desktop/cordis.patch.yml` fails
validation because the adapter cannot determine which wire protocol the model speaks.

## Root cause, in three parts

1. **Protocol is read from the bundled catalog.** The adapter resolves each model's `api` from the
   installed pi-ai catalog (`@earendil-works/pi-ai` v1.1.0, used by `@deepseek-ai/dsh-llm-pi-ai` at
   `/opt/deepseek-harness-desktop/resources/app/dsh/node_modules/@deepseek-ai/dsh-llm-pi-ai`); a model
   absent from that catalog needs `api` declared in config. The installed OpenRouter catalog has **401
   entries** — anything published later is missing, and the list only changes with a DSH/pi-ai upgrade.
2. **`api` is provider-level only.** The config schema exposes `api` on a provider profile, not inside a
   `models` entry ("A route pi-ai does not ship needs `api`, `baseURL`, and a non-empty `models` list").
   So it cannot be attached to one model inside a shared provider block.
3. **The `openrouter` route mixes two protocols, so no single default can be inferred.** Tally over the
   installed catalog: 385 `openai-completions` on `https://openrouter.ai/api/v1`, 16 `anthropic-messages`
   on `https://openrouter.ai/api` (all `anthropic/claude-*`). Setting `api: openai-completions` on the
   whole `openrouter` route would force the Claude models onto the wrong endpoint and protocol.

## Fix: give the model its own route

```yaml
      openrouter-gemini:
        displayName: OpenRouter Gemini
        apiKeyEnv: OPENROUTER_API_KEY   # already stored in the harness credential store
        api: openai-completions
        baseURL: https://openrouter.ai/api/v1
        models:
          - id: google/gemini-4-neon
            name: "Google: Gemini 4 Neon"
            contextWindow: 1048576
            maxTokens: 943718
            input: [text, image]
            reasoningEfforts: {off: null, low: low, medium: medium, high: high}
            compat: {thinkingFormat: openrouter, supportsDeveloperRole: false}
```

OpenRouter's `/api/v1/models` confirms this model is served on `/api/v1/chat/completions` with
`reasoning_effort` support, `context_length` 1048576 and `max_completion_tokens` 943718 — matching the
values above. Adding a second route key is safe: the adapter keys routes by name and rejects only a
route another adapter already owns.

## Verification notes

- Inspecting the catalog requires running node **inside the DSH install directory** (cwd
  `/opt/deepseek-harness-desktop/resources/app/dsh`). Requiring an absolute directory such as
  `.../pi-ai/providers/all` fails (`MODULE_NOT_FOUND`), and a scratch script in `/tmp` cannot resolve the
  package (`ERR_MODULE_NOT_FOUND`). Import the package by name from the install cwd instead.
- The desktop profile directory is not writable for ad-hoc scratch files (`cp` into
  `~/.dsh/profiles/desktop` returns "Permission denied"); write scratch scripts elsewhere.
- Credential values live in `~/.dsh/.credentials.yaml` and `~/.config/dsh/credentials.env`; refer to
  them by ref name only, never paste values into patches or notes.

## Status

The separate-route edit was proposed to the user and was **not confirmed applied** in this session;
treat the YAML above as the recipe, and re-check `cordis.patch.yml` before assuming the route exists.

Related: the Pendant VS Code extension has its own, unrelated custom-provider mechanism for the same
problem — see the Pendant config document (`362ce463-8aab-4e10-848e-1ea04742e306`).
