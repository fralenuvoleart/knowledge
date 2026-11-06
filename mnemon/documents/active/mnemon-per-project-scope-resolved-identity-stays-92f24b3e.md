---
id: "92f24b3e-01e0-4800-aee7-050b2b0ad25f"
title: "mnemon per-project scope resolved: identity stays in knowledge/USER.md via AGENTS.md pointer (Nov 2026)"
description: "Resolution of the per-project vs one-pile scope question: mnemon runs per-project for isolation, while the single identity profile stays ~/code/knowledge/USER.md read through the always-loaded ~/.dsh/AGENTS.md pointer; includes the case-rename fix (commit c688949). Follow-up to 1429f0b6."
status: "active"
created_at: "2026-11-06T02:44:31.444Z"
updated_at: "2026-11-06T02:44:31.444Z"
content_hash: "eebd1c45b8e138c1a8ca23dd8810873a746b6239f12142c316b9d25088e8d501"
source_paths:
  []
session_ids:
  - "6eb4b02e-6056-4122-a8c9-2e7db3c72da7"
memory_body_ids:
  []
---

# mnemon per-project scope: what was decided

Follow-up to `1429f0b6-929f-4769-9727-b455cb8f30d6` (storage location, backup coverage, gitignore
patterns) and `8dcdf8e8-d1a0-4f8b-b924-a7a65af0a8a5` (plugin selection and component settings).
Those left the scope question open; this records the outcome.

## The question the user actually asked

He wants mnemon in **per-project** mode (isolation: `pbservices` notes must not surface while working
on `automations`) **and** wants DSH to keep reading *one global* profile file. The two look
incompatible, so this was resolved explicitly.

## What per-project mode really costs

In per-project mode every workspace gets its own store, and `USER.md` is part of that store. There is
**no top-level profile the plugin reads** — so "keep one USER.md at the top" is not something the
plugin can be configured to do. The settings UI does expose a Storage scope selector and a per-source
`dataDir` (custom directory, accepts `~/…`), but the installed bundle does not reveal whether runtime
and document sources can carry *different* scopes; that has to be read off the Storage page after
switching, not guessed.

Forced choice, stated plainly:

| Want | Consequence |
|---|---|
| profile injected automatically | one copy per project, and they drift |
| one profile file | nothing injects it; it is read only because an instruction says so |

## Resolution adopted

mnemon is **not** the owner of identity. Identity stays a single hand-written file:

1. `~/code/knowledge/USER.md` — the one source of truth for who he is.
2. `~/.dsh/AGENTS.md` names it and tells the agent to read it first; that file is always loaded, so
   DSH reads the profile every session without mnemon's help.
3. mnemon runs **per-project**; its per-project `USER.md` files are agent notes (project habits),
   never "who I am". Divergence between them is then harmless by construction.
4. The mnemon store directory is set under `~/code` (any name he chooses) so the nightly rsync of
   `~/code` covers it. `~/.mnemon/` and `~/knowledge/` are backed up nowhere.
5. Pi / Code OSS read the same global file, but only if each repo's `AGENTS.md` adds the pointer —
   verified during review: no repository's `AGENTS.md` pointed at `USER.md`, so Pi had no profile.

## Fix applied

The identity file was `user.md` while the README and every pointer said `USER.md` — a broken
reference on a case-sensitive filesystem. Renamed to `USER.md` and the `~/.dsh/AGENTS.md` pointer
updated to match; committed as `c688949` in `~/code/knowledge`.

## Durable lesson

Scope mode is a storage decision; identity is a file decision. Keeping them separate dissolves the
one-pile/per-project argument: enable the isolation you want, and let an always-loaded pointer do the
profile loading.
