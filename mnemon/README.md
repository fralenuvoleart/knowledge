# mnemon's storage

Written by the `dsh-mnemon` plugin. **It never reads this file** — this is for us, so the folders
mean something when we look at them.

## Layout

```
mnemon/
├── runtime/                  the global profile — USER.md and MEMORY.md, injected every turn
├── documents/                documents that are not tied to one project
└── workspaces/<hash>/        one folder per project — NOT in use (see below)
```

## Mode: global

Per-workspace mode was switched off on 2026-11-06. Every conversation was opened in
`default-workspace`, so all memory landed in one bucket anyway and the hash folders only added
noise. Turn it back on when sessions are actually opened from `~/code/automations` and
`~/code/pbservices`. The retired folders were deleted; nothing was lost.

## Which folder is which project (only when per-workspace is on)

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
