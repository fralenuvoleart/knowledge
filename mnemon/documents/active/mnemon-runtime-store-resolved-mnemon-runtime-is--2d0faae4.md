---
id: "2d0faae4-b30c-4be6-b636-9bcb95b148c6"
title: "Mnemon runtime store resolved: ~/.mnemon/runtime is live, dataDir override ignored (Nov 2026)"
description: "Resolution of documents 73b74d08 and 1429f0b6: where dsh-mnemon actually writes runtime memory, that the source config dataDir is accepted but not used, how a Memory Space was created without a UI button, and the local provider install. Includes the backup gap still open."
status: "active"
created_at: "2026-11-06T03:59:57.591Z"
updated_at: "2026-11-06T03:59:57.591Z"
content_hash: "45dafc31145c9f692be54c06de95d22d2fb8520601b414daab6dc136c9a145f0"
source_paths:
  []
session_ids:
  - "2c036a04-1028-4d3a-9582-47fb58aba15f"
memory_body_ids:
  []
---

# Mnemon runtime store: where it actually writes

Closes the open questions in `73b74d08-562c-404e-9c3d-88549e8aa6a8` (scope correction / failed
runtime source) and `1429f0b6-929f-4769-9727-b455cb8f30d6` (location + backup). Those documents
describe the intended layout under `dataDir`; this one records what was measured after the failure
was repaired on 2026-11-06.

## Measured truth

| What | Path |
|---|---|
| Documents (`documents/active/*.md`, `index.json`) | `/home/francesco/code/knowledge/mnemon/documents/` |
| Memory Spaces (`data/default/mnemon.db`, `.dsh-memory-bodies.json`) | `/home/francesco/code/knowledge/mnemon/data/` |
| **Runtime profile + store** | **`/home/francesco/.mnemon/runtime/`** (`memories.json`, `USER.md`, `MEMORY.md`) |

So the runtime half does **not** follow `dataDir`. The plugin's own core setting wins.

## The `dataDir` override is accepted and ignored

The runtime source's schema (`dsh-mnemon-source-runtime`) is:

```js
const Config = z.object({
  dataDir: z.string(),
  userDataDir: z.string(),
  memoryLimitBytes: z.number().step(1).min(1).max(MAX_RUNTIME_MEMORY_LIMIT_BYTES),
  userLimitBytes: z.number().step(1).min(1).max(MAX_RUNTIME_MEMORY_LIMIT_BYTES)
});
```

Adding `dataDir: /home/francesco/code/knowledge/mnemon` under `- id: mnemon-source-runtime`
validated fine and did force a remount, but had **no effect on the read path**: the source kept
reading and writing `~/.mnemon/runtime/`.

How that was proven rather than assumed: a throwaway marker entry was saved through the runtime tool,
then the disk was searched. The marker (and the reset entry count of 1, against 4 real entries)
appeared in `~/.mnemon/runtime/memories.json`. The override was subsequently **removed** — a setting
that is ignored is worse than none, because it makes the config describe a layout that is not real.

## Repair sequence that worked

1. Confirm the four global `user` entries exist in `knowledge/mnemon/runtime/memories.json`.
2. Copy that file over the empty `~/.mnemon/runtime/memories.json` (overwrites the marker).
3. Remove the `dataDir` pin from `- id: mnemon-source-runtime` in the profile's `cordis.patch.yml`
   (backups kept as `cordis.patch.yml.bak-*`); validate the YAML afterwards.

The failure mode to remember: the runtime source mounts once at startup holding a path. When that
path (or its contents) disappears, its `facts()` read fails and does not self-heal; the tool returns
and the injected profile is silently empty. Editing the config forced a remount; the remount alone
did not fix the data, because it recreated an *empty* default store.

## Memory Spaces have no "create" button

The Memory Spaces page has no create control. Spaces are created by the agent through the runtime
tool (name + routing description). One was created this session: **"Project decisions"**, described
as durable project facts, hosts, credentials layout, conventions, choices already made — explicitly
*not* personal preferences. It became active/healthy when a first fact (the `pbservices.ge`
default-site mapping) was written into it.

This also makes the auto-capture plugin meaningful: `dsh-mnemon-strategy-auto-capture` writes into a
Memory Space via the Source-local `remember` action, so with zero spaces (its original state) the
switch could be on and still have nowhere to write.

## Local provider install

```bash
npm install --global @mnemon-dev/mnemon    # lands in /home/francesco/.npm-global/bin/mnemon
```

Verified with `mnemon version 0.2.13` and a health check reporting `commandFound: true`. Before the
install, status said no space *could* be created; after, it only said none existed yet.

## Embedding warning is benign

`Embedding model unavailable · nomic-embed-text · protocol ollama · 0/0 embedded` means no local
Ollama. Keyword and graph search still work; embeddings only add semantic search and cost a
persistent service. Decision: leave it off until retrieval actually fails.

## Still open

`~/.mnemon/` is **outside `~/code`**, which the nightly backup (`TARGET=$DEST_ROOT/code`, `rsync -a
--delete`) copies. The live profile is therefore unbacked-up; `knowledge/mnemon/runtime/` holds a
copy of the same four entries but will drift if the plugin keeps writing to `~/.mnemon`. Fix is one
line in `tools/backup-config.sh` next to `~/.dsh` — offered, not yet approved.
