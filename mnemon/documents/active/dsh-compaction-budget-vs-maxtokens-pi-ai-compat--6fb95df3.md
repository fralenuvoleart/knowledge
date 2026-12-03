---
id: "6fb95df3-055e-435c-8386-ed52b19d52ce"
title: "DSH compaction budget vs maxTokens & pi-ai compat gate (cordis.patch.yml)"
description: "Why high maxTokens in cordis.patch.yml shrinks DSH compaction budget (dsh-compaction-basic), which pi-ai compat flags DSH offers vs withholds (supportsStrictMode vs sendSessionAffinityHeaders), and the 65536 patch applied to OpenRouter models."
status: "active"
created_at: "2026-11-24T01:59:23.129Z"
updated_at: "2026-11-24T01:59:23.129Z"
content_hash: "7ff23099fdd8c26e2d7d22db891ed5d478da5971919bcb2036ab5d772bc133db"
source_paths:
  []
session_ids:
  - "2565621d-6e1e-4c78-8e29-c19ce84acf0b"
memory_body_ids:
  []
---

# DSH `maxTokens` compaction budget & `dsh-llm-pi-ai` compat gate

Follow-up to **ffb193e2-f71a-498c-8fee-806f23e3e29d** (OpenRouter 402 credit-reservation error). Beyond OpenRouter's upfront credit check, setting a near-full `maxTokens` in `~/.dsh/profiles/desktop/cordis.patch.yml` also shrinks DSH's own auto-compaction budget.

## 1. Why high `maxTokens` triggers premature auto-compaction

Verified in the installed DSH desktop bundle:

- `/opt/deepseek-harness-desktop/resources/app/dsh/node_modules/@deepseek-ai/dsh-llm-pi-ai/lib/index.js` (lines 695–697, 1921–1922): exposes each model's configured `maxTokens` as `defaultMaxTokens`.
- `/opt/deepseek-harness-desktop/resources/app/dsh/node_modules/@deepseek-ai/dsh-compaction-basic/lib/index.js` (lines 124–132, 757–758, 940): computes `reservedCompletionTokens` from `requestHeader.config.maxTokens ?? defaultMaxTokens ?? 0`, then reserves it out of `contextWindow`:
  `messageBudgetTokens = contextWindow - reservedCompletionTokens`.

On a `1,048,576`-token window:
- `maxTokens: 943718` leaves only `104,858` tokens for messages before compaction headroom, causing premature auto-compaction and wasting ~90% of the context window.
- `maxTokens: 65536` leaves `983,040` tokens for messages.

Even with ample OpenRouter credits, keep `maxTokens` modest (e.g. `65536`) rather than near `contextWindow`.

## 2. `dsh-llm-pi-ai` compat flag gate

Verified in `/opt/deepseek-harness-desktop/resources/app/dsh/node_modules/@deepseek-ai/dsh-llm-pi-ai/lib/index.js` (lines 400–434):

- **Offered** (configurable in `cordis.patch.yml` under `compat`): `supportsStrictMode`, `thinkingFormat`, `supportsDeveloperRole`, `cacheControlFormat`, `supportsLongCacheRetention`, `maxTokensField`, `supportsReasoningEffort`, etc.
- **Withheld** (cannot be enabled via `cordis.patch.yml`): `sendSessionAffinityHeaders`, `sessionAffinityFormat`, `openRouterRouting`, `vercelGatewayRouting`, `supportsToolSearch`, `supportsMidConvoSystemMessages`, `supportsMidConvoToolAdditions`.

Because `sendSessionAffinityHeaders` is withheld, OpenRouter session-affinity headers cannot be turned on through DSH profile config. Do not patch `/opt/deepseek-harness-desktop/` directly (updates overwrite it); only consider a local proxy if OpenRouter Activity logs show poor `cached_tokens` hit rates on multi-turn sessions.

## 3. Applied patch (`~/.dsh/profiles/desktop/cordis.patch.yml`)

Backup saved at `~/.dsh/profiles/desktop/cordis.patch.yml.bak-20261124-maxtokens` (restart DSH Desktop to load):

- `deepseek/deepseek-v4-pro-0813`: `maxTokens` `393216` → `65536`
- `deepseek/deepseek-v4.1-flash`: `maxTokens` `943718` → `65536`
- `google/gemini-4-neon`: `maxTokens` `943718` → `65536`; added `reasoningEfforts.xhigh: xhigh` and `compat.supportsStrictMode: true`
