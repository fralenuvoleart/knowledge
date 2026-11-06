# mnemon's storage

Written by the `dsh-mnemon` plugin. **It never reads this file** — this is for us, so the folders
mean something when we look at them.

## Layout

```
mnemon/
├── runtime/                  the global profile — USER.md and MEMORY.md, injected every turn
├── documents/                documents that are not tied to one project
└── workspaces/<hash>/        one folder per project — holds that project's MEMORY.md
```

## Two scopes at once

This is the current setting, and it is easy to get wrong:

| What | Scope | Where |
|---|---|---|
| `USER.md` — who I am | **global** (`runtimeUserScope: global`) | `runtime/` |
| `MEMORY.md` — project facts | **per workspace** (`storageScope: custom`) | `workspaces/<hash>/runtime/` |
| Documents | global | `documents/` |

So the `workspaces/` folders are **live**, not leftovers. Deleting one destroys that project's
`memories.json` — the Markdown beside it is only a projection — and the memory source then fails
for that workspace. They are safe to delete only if you first switch `runtimeUserScope` away from
per-workspace and confirm the folders are stale.

## Which folder is which project

The folder name is the **SHA-256 of the project's absolute path**, nothing else. To find one:

```sh
printf '%s' /home/francesco/code/automations | sha256sum
```

Known folders:

| Folder | Project |
|---|---|
| `86a77cde59ff…` | `~/Documents/deepseek-harness/default-workspace` |
| `d0e653c4f584…` | no registered workspace matches — most likely created while the storage location was being switched |

## What is tracked in git

Tracked — the readable half:

- `runtime/USER.md`, `runtime/MEMORY.md`
- `workspaces/*/runtime/USER.md`, `workspaces/*/runtime/MEMORY.md`
- `workspaces/*/documents/**/*.md`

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
