---
id: "ffb193e2-f71a-498c-8fee-806f23e3e29d"
title: "DSH/OpenRouter: near-full maxTokens triggers 402 credit-reservation error (fix: lower maxTokens)"
description: "Why a custom OpenRouter model with a near-1M maxTokens returns HTTP 402 on every request, and the maxTokens reduction that fixes it. Follow-up to the Gemini 4 Neon route recipe."
status: "active"
created_at: "2026-11-23T05:16:17.203Z"
updated_at: "2026-11-23T05:16:17.203Z"
content_hash: "ec9d0e1ebef3a6340a986e611c75c5c752e3c51e0e69aeb27d2ab3078e3630ec"
source_paths:
  []
session_ids:
  - "20abd2b4-7715-44b0-a253-27673571fcd3"
memory_body_ids:
  []
---

# OpenRouter 402 credit reservation vs maxTokens

Follow-up to the recipe in **0bbbb071-00b2-4071-ae20-9fb2542e2903** (adding an OpenRouter model the
bundled pi-ai catalog does not ship). Same desktop DSH setup; the profile file is
`~/.dsh/profiles/desktop/cordis.patch.yml`.

## Symptom

After the `openrouter-gemini` route for `google/gemini-4-neon` was applied and the app restarted,
every Gemini request failed before any model output with an OpenRouter `402`:

> This request requires more credits, or fewer max_tokens. You requested up to ~914076 tokens, but
> can only afford ~429379.

The error is not a DSH config problem — the route resolved and the request reached OpenRouter.

## Mechanism

OpenRouter reserves the model's configured `maxTokens` against the key's remaining balance *before*
the request runs, regardless of how short the eventual answer is. The Gemini route shipped with
`maxTokens: 943718` (the model's advertised `max_completion_tokens`, ~1M). The reservation was
roughly twice what the remaining balance covered, so the request was rejected outright.

## Fix

Lower the model's `maxTokens` to a value that both covers real use and fits under the balance. The
applied fix set `maxTokens: 65536` (64k) for `google/gemini-4-neon`, which is far more than a normal
answer or long reasoning run needs. The profile is read at boot, so the desktop app must be
restarted to load the change.

## Caveat

The same failure returns for any model whose `maxTokens` stays near the full context window.
`deepseek/deepseek-v4.1-flash` in the `openrouter` route still has `maxTokens: 943718` and will hit
the identical 402 the moment it is used through OpenRouter — lower it the same way before relying on
it. Raising the key's monthly limit or adding credits also works, but lowering `maxTokens` costs
nothing and loses nothing in practice.

Rule of thumb: keep a custom OpenRouter model's `maxTokens` well below the key's remaining balance
(e.g. 64k–400k), not at the model's theoretical maximum.
