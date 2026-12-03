---
id: "7ba7f74b-7b3e-4802-b0c8-b7df0b300206"
title: "Chromium profile crash recovery — backup locations and restore handoff (Nov 2026)"
description: "Chromium lost bookmarks/settings/session after an Arch/CachyOS crash; the pre-crash profile survives in two backup dirs with a verified restore plan awaiting user go-ahead."
status: "active"
created_at: "2026-11-14T08:22:14.560Z"
updated_at: "2026-11-14T08:22:14.560Z"
content_hash: "11f13a11b71f47f5f4ba95f539f3abf3e3bbc869ea795daed3b1020c85a21888"
source_paths:
  - "~/.config/chromium"
  - "~/.config/chromium-back-ovfs"
  - "~/.config/chromium-backup-crashrecovery-20261114_154911"
session_ids:
  - "6c117dfa-2c10-475c-87b6-77838aa1e003"
memory_body_ids:
  []
---

# Chromium profile crash recovery — handoff

## Situation
Arch/CachyOS crashed during a session. Chromium relaunched onto a fresh, empty profile at
`~/.config/chromium/` (no bookmarks, empty History/Cookies). The real pre-crash data is not lost:
two identical backups were written today (~13:44–14:00) before/around the crash.

## Backup locations (identical content)
- `~/.config/chromium-back-ovfs/`
- `~/.config/chromium-backup-crashrecovery-20261114_154911/`

Live (currently empty) profile: `~/.config/chromium/`

## What was verified in the backups
- **Bookmarks**: valid JSON, checksum ok, 118 URL bookmarks (top-level folders `bookmark_bar`,
  `other`, `synced`).
- **Preferences**: valid JSON, 71 top-level keys, 12 extensions, session section present.
- **History**: ~47 MB; **Cookies** and **Login Data** present (saved logins).
- **Session files**: binary Chromium format with `SNSS` magic header (not JSON — decoding as JSON
  fails with `UnicodeDecodeError`, which is expected). Last session (13:44) contains Gmail
  (PBS/Jessica labels), pbservices.ge, and Yandex Direct tabs; ~23 unique URLs in the last session,
  ~134 in the tabs file.

## Restore plan (awaiting user "go")
1. Close Chromium completely.
2. Move the current empty `~/.config/chromium/` aside as a safety copy (not deleted).
3. Copy one of the two backups back into `~/.config/chromium/`.
4. Relaunch Chromium and confirm bookmarks and tabs are restored.

The current live profile is empty, so nothing is lost by replacing it.
