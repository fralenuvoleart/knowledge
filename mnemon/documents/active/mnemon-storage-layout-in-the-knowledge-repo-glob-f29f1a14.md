---
id: "f29f1a14-5f95-44e2-b46d-3685c25a688b"
title: "Mnemon storage layout in the knowledge repo (global mode)"
description: "Notes on the mnemon store layout and the global-mode decision"
status: "active"
created_at: "2026-11-06T03:43:32.544Z"
updated_at: "2026-11-06T03:43:32.544Z"
content_hash: "ee9d0d47a1e636c844624dc224e26f7e1109e20cd2ba5844cd01c0cbe55ad6a8"
source_paths:
  - "knowledge/mnemon/README.md"
  - "knowledge/USER.md"
session_ids:
  - "session-6654c52e-548a-4aff-8f29-f9ba3b5e95f7"
memory_body_ids:
  []
---

Final layout after moving the dsh-mnemon store from `~/.mnemon` into `~/code/knowledge/mnemon`.
Verified against the files on disk, not the documentation.

## Layout

```
~/code/knowledge/
├── USER.md                     hand-written, read at session start via AGENTS.md
├── .gitignore                  mnemon machine files only
└── mnemon/                     plugin storage root (Plugins → dsh-mnemon → Storage)
    ├── README.md               written by hand: layout, naming, tracking rules
    ├── runtime/                the live store in global mode
    │   ├── USER.md             tracked
    │   ├── MEMORY.md           tracked
    │   └── memories.json       ignored — the machine copy both projections come from
    ├── documents/              global documents
    │   ├── index.json          ignored
    │   ├── active/*.md         tracked
    │   └── archived/           tracked
    └── workspaces/<sha256>/    per-workspace scope — retired 2026-11-06
```

## Mode decision (2026-11-06)

Per-workspace mode was switched off. Reason: every conversation was opened in
`default-workspace`, so all memory landed in one bucket anyway and the hash folders only added
noise. Revisit the per-workspace toggle when sessions are actually opened from
`~/code/automations` and `~/code/pbservices`.

A workspace folder is named by the SHA-256 of the project's absolute path:

```sh
printf '%s' /home/francesco/code/automations | sha256sum
```

## Tracking rules

Tracked: every `USER.md` and `MEMORY.md`, and every `documents/**/*.md`.
Ignored: `memories.json`, `index.json`, `*.lock`, `*.db`.

## The two USER.md files

| File | Written by | Seen by the assistant |
|---|---|---|
| `../USER.md` | hand | read once at session start, because `AGENTS.md` says so |
| `runtime/USER.md` | the plugin, from what it collected | injected into every request |

They are not copies. The injected one wins in practice, so a preference changed in the
hand-written file must also be changed in the plugin's copy.
