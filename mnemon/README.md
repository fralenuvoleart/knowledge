# mnemon's storage

Written by the `dsh-mnemon` plugin. **It never reads this file** — this is for us, so the folders
mean something when we look at them.

## Layout

```
mnemon/
├── runtime/                  the global profile — USER.md and MEMORY.md, injected every turn
├── documents/                documents that are not tied to one project
├── data/                     Memory Spaces
└── workspaces/<hash>/        legacy: per-project stores from before the global switch — empty, unused
```

## Everything is here, and how it got here

All three stores now live in this folder:

| What | Where |
|---|---|
| `USER.md` — who I am | `runtime/` |
| `MEMORY.md` — project facts | `runtime/` (one pile) |
| Documents | `documents/` |
| Memory Spaces | `data/` |

Getting the runtime here took an explicit configuration row, because it defaults to `~/.mnemon`
and ignores the core storage setting:

```yaml
- id: mnemon-source-runtime
  config:
    dataDir: /home/francesco/code/knowledge/mnemon
    userDataDir: /home/francesco/code/knowledge/mnemon
```

Both keys are needed: `dataDir` covers `MEMORY.md`, `userDataDir` covers `USER.md`. With only the
first, the profile kept resolving to `~/.mnemon`. **The change applies on restart** — a running
plugin does not re-read its configuration, which is why a marker test right after the edit still
landed in the old place.

Verified 2026-11-06 after restart: an entry written through the tool appeared in
`runtime/USER.md` here, and `~/.mnemon` was then removed.

## The legacy `workspaces/` folders

The config runs `storageScope: custom` with `runtimeUserScope: global`, so there is **one**
`MEMORY.md` (`runtime/`) and no per-project store. The two folders under `workspaces/` are leftovers
from the per-workspace setup used before 2026-11-06: all four files in them are empty and nothing
writes there. Their names are the SHA-256 of the project's absolute path, e.g.:

```sh
printf '%s' /home/francesco/Documents/deepseek-harness/default-workspace | sha256sum
```

| Folder | Was |
|---|---|
| `86a77cde59ff…` | `~/Documents/deepseek-harness/default-workspace` |
| `d0e653c4f584…` | no registered workspace matches — created while the storage location was being switched |

## What is tracked in git

Tracked — the readable half:

- `runtime/USER.md`, `runtime/MEMORY.md`
- `documents/**/*.md`
- the four empty `workspaces/*/runtime/*.md` leftovers (deletable with `git rm -r mnemon/workspaces`)

Ignored — machine state (see `../.gitignore`):

- `memories.json`, `index.json`, `.memories.lock`, `.index.lock`, `*.db`

## Two USER.md files, and the difference

| File | Who writes it | How the assistant sees it |
|---|---|---|
| `../USER.md` | me, by hand | read once at session start, because `AGENTS.md` says to |
| `runtime/USER.md` | the plugin, from what it collected | injected into every request |

They are not copies of each other. If I change a preference in `../USER.md`, the plugin's copy keeps
the old one and — because it is injected every turn — the old one wins in practice. When a preference
changes, both need to change.
