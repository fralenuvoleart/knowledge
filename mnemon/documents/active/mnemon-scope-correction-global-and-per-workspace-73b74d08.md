---
id: "73b74d08-562c-404e-9c3d-88549e8aa6a8"
title: "Mnemon scope correction: global and per-workspace stores are both live (Nov 2026)"
description: "Correction to the global-mode note: dsh-mnemon runs global USER.md plus per-workspace MEMORY.md; deleting a workspaces/<sha> folder destroys that project's memories.json. Includes the observed runtime-source failure, repair steps and what remains unverified."
status: "active"
created_at: "2026-11-06T03:49:44.958Z"
updated_at: "2026-11-06T03:49:44.958Z"
content_hash: "4e0c0f40bc89011a9ea7077ce7c482b5efc945fda3df05c2a4946e3c79c9d2a5"
source_paths:
  - "knowledge/mnemon/README.md"
  - "knowledge/mnemon/documents/active/mnemon-storage-layout-in-the-knowledge-repo-glob-f29f1a14.md"
  - "knowledge/USER.md"
session_ids:
  - "b8599baa-cd1d-4dad-948d-0a817921dd93"
memory_body_ids:
  []
---

# Mnemon scope correction (2026-11-06)

Corrects `f29f1a14` ("Mnemon storage layout in the knowledge repo (global mode)"), whose
"per-workspace scope — retired 2026-11-06" line is wrong and led to a destructive cleanup.
See also `1429f0b6` (scope-mode trade-offs) and `8dcdf8e8` (component choices).

## What is actually configured

The bundle config on this machine sets **both scopes at once**, not one or the other:

```yaml
- id: mnemon
  config:
    storageScope: custom          # MEMORY.md + memories.json stay per workspace
    runtimeUserScope: global      # USER.md is one global file
    dataDir: /home/francesco/code/knowledge/mnemon
```

So under `dataDir`:

| Path | Scope | Role |
|---|---|---|
| `runtime/USER.md` | global | one profile, injected into every request; `runtime/memories.json` beside it is the machine copy |
| `workspaces/<sha256-of-project-path>/runtime/` | per project | that project's `MEMORY.md`, `USER.md` and **`memories.json`** — the real store for that workspace |
| `documents/active/*.md` | shared | project documents |

`memories.json` is the store; the markdown files are projections of it. Deleting the workspace
folder deletes that project's memory, and the projection cannot rebuild the store.

## Failure observed

Cleanup deleted `workspaces/` as "unused in global mode". The memory runtime source then failed and
the runtime tool disappeared from the tool list. Repair performed:

1. Restore the two `workspaces/<sha>/runtime/` trees from git (the folders were not tracked). Git
   restored only the empty `MEMORY.md`/`USER.md`; `memories.json` is ignored, so an empty one had to
   be recreated in each.
2. Note that git restores files, not modes: the plugin's own store is `700` directories and `600`
   files, restored copies came back `755`/`644`. Modes were reset to match.
3. Correct the README, which had claimed global-only storage.

Measured layout afterwards (`knowledge/mnemon/`): `runtime/` (global store, `memories.json` 4
entries), two empty workspace stores, four active documents, `~/.mnemon` gone.

## Unverified / still open

- The runtime source was **still unavailable at the end of that session** (`Source Action is not
  offered by the current View`), so neither cause is confirmed. The View is assembled before tool
  calls, so the repair can only show on the following turn.
- File modes as a cause is a hypothesis, not an established requirement.
- The duplicate preference entries in `USER.md` were consolidated mid-failure, but those writes did
  not persist; the consolidation still needs redoing against a healthy source.
- `README.md` in `knowledge/mnemon/` was corrected in commit `09541c1` (earlier, wrong README in
  `cc43270`); the workspace-folder deletion must not be repeated.

## Reusable rule

Treat `workspaces/<sha256>/runtime/memories.json` as live state, never as disposable scaffolding,
regardless of which scope toggle is on. Back it up before any layout cleanup; deleting the folder is
destructive even when the markdown looks empty.
