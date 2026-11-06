---
id: "1429f0b6-929f-4769-9727-b455cb8f30d6"
title: "Mnemon storage location, backup coverage and scope modes (Nov 2026)"
description: "Open decision on where dsh-mnemon keeps state: ~/.mnemon vs ~/code/mnemon vs inside knowledge/, backup coverage evidence, gitignore patterns, and one-pile vs per-project scope trade-offs. Follow-up to 8dcdf8e8."
status: "active"
created_at: "2026-11-06T02:39:33.166Z"
updated_at: "2026-11-06T02:39:33.166Z"
content_hash: "3a1568e3ebc051b7d38ba26185c7cd713ec9a648c4a8c17292f04e043543531a"
source_paths:
  []
session_ids:
  - "00a518d0-89b8-4ab7-8d82-f63634cb748f"
memory_body_ids:
  []
---

# Mnemon storage location, backup coverage and scope modes

Follow-up to document `8dcdf8e8-d1a0-4f8b-b924-a7a65af0a8a5` (plugin selection and mnemon
configuration). That record decided "keep the store outside `knowledge/`". This one adds the backup
evidence and the remaining location/scope options. **The location question is still undecided.**

## What is on disk today

`~/.mnemon/` currently holds:

- `documents/` — created document store (`index.json`, `lock` files, one dir per document)
- `runtime/USER.md`, `runtime/MEMORY.md` — the readable projection
- `runtime/memories.json` — rewritten on every save

## Backup coverage — the decisive fact

The nightly backup script (`DEST_ROOT=/mnt/backup/BACKUP/WEB`, `TARGET=$DEST_ROOT/code`,
`rsync -a --delete` from `CODE_ROOT`, keeping `code-<date>` history) copies **`~/code` only**.

So: `~/.mnemon/` is backed up **nowhere**, and neither would `~/knowledge/`. Any "one place to back
up" answer has to place the store under `~/code`.

## Options

| Location | Backed up | Owner boundary |
|---|---|---|
| `~/.mnemon/` (status quo) | no | clean: one owner, outside git |
| `~/code/mnemon/` (recommended) | yes | clean: sibling of `knowledge/`, outside any repo |
| `~/code/knowledge/mnemon/` | yes | mixed: user-written and tool-generated files in one tree |

Naming note: introduce no variant names for the hand-written folder. `knowledge/` keeps its name;
the tool's folder is plain `mnemon/`.

## Why not inside `knowledge/` (durable objections, not tidiness)

The gitignore/tidiness argument was explicitly rejected by the user as weak. The objections that hold:

1. `git clean -xdf` inside the repo deletes untracked/ignored content, i.e. the memory store.
2. `knowledge/` promises "anything here, you wrote or approved". `USER.md` there is generated from
   `memories.json`; a hand edit is the wrong way to change it. Mixed authorship destroys the one
   useful question: *did a person write this?*
3. `memories.json`, lock files and a `mnemon.db` (SQLite) per memory space are live state. Committing
   a live SQLite file can snapshot it mid-write, cannot be diffed, and restoring an old copy while
   the plugin runs leaves journal and file out of step.
4. Tracking it makes every memory write dirty the repo, losing the empty `git status` signal.

## If it is nevertheless tracked inside `knowledge/`

Track only the readable half — every `USER.md` and `MEMORY.md`. Ignore machine state by **filename at
any depth** (works in both storage modes, unlike exact paths):

```gitignore
mnemon/**/memories.json
mnemon/**/.memories.lock
mnemon/**/index.json
mnemon/**/.index.lock
mnemon/**/*.db
mnemon/**/*.db-wal
mnemon/**/*.db-shm
```

## Scope modes (one pile vs per project)

- One pile (current default): one `USER.md`/`MEMORY.md`, documents shared across workspaces.
- Per project: each workspace gets its own store, hence its own `USER.md`. There is **no top-level
  profile** read in that mode — "keep one USER.md at the top" is not possible through the plugin.
  The choice then is: one profile that loads automatically (copies, drift) versus one authored profile
  in `knowledge/USER.md` that nothing loads automatically.
- Isolation of project documents is the only real reason to switch. Recommendation given: stay on one
  pile unless `pbservices` facts leaking into `automations` conversations becomes a real problem.
- The bundle exposes a per-source `dataDir` setting, so runtime and documents *may* be scopeable
  separately — unconfirmed from the installed package, must be checked on Plugins → dsh-mnemon →
  Storage after switching.

## Next step

Undecided. Check the Storage page component list for per-source scope, then point the store either at
`~/code/mnemon/` (one backup root, two folders, one owner each) or leave it at `~/.mnemon/` and add a
README line recording that tool state is deliberately unbacked and outside this repository.
