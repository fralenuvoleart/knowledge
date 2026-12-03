---
id: "05e2be6c-9aa5-4d39-b4d9-54c6df201387"
title: "Moving a DSH profile bundle (dsh-connectors) out of the workspace: three pinned link sites plus pnpm's hidden second lockfile (3 Dec 2026)"
description: "Operating procedure and rollback for relocating a `link:`-installed bundle used by a DSH profile: package.json spec, pnpm-lock.yaml importer entry, node_modules/.pnpm/lock.yaml copy and the node_modules symlink all pin the absolute path; also records the credentials.env key cleanup and paseo skills SSoT consolidation from the same pass."
status: "active"
created_at: "2026-12-03T02:05:11.585Z"
updated_at: "2026-12-03T02:05:11.585Z"
content_hash: "09b3243533a74fcc3c1241ff7f2d54aac11230235923575d5aa71f3414f43703"
source_paths:
  - ".dsh/profiles/desktop/package.json"
  - ".dsh/profiles/desktop/pnpm-lock.yaml"
  - ".dsh/connectors-bundle/cordis.patch.yml"
  - ".config/automations/credentials.env"
  - "code/knowledge/README.md"
  - "code/knowledge/skills/paseo"
session_ids:
  - "af59b608-c151-4dc9-b5c2-780348b8d4fe"
memory_body_ids:
  []
---

# Moving a DSH profile bundle out of the workspace

Performed 3 Dec 2026 at the user's explicit go-ahead. Moved the workspace connector bundle
`~/Documents/deepseek-harness/default-workspace/dsh-connectors-bundle` →
`~/.dsh/connectors-bundle`, so the DSH profile no longer depends on a path inside a workspace folder.

Related: document `58a5150a-707e-42f2-9ae5-84fe872d52b2` (DSH connections audit) — it still cites the
old bundle path as `sourcePaths`; that reference is historical, not stale wiring.

## Why "one path" was wrong

A `link:`-installed dependency is pinned in **four** places, not one. Missing any of them either breaks
the bundle resolution or triggers an unwanted reinstall on next boot:

| Site | What it holds |
|---|---|
| `~/.dsh/profiles/desktop/package.json` | `"@francesco/dsh-connectors": "link:/home/…/dsh-connectors-bundle"` |
| `~/.dsh/profiles/desktop/pnpm-lock.yaml` (importer block, ~L12) | `specifier:` + `version: link:../../../Documents/…` (relative) |
| `~/.dsh/profiles/desktop/node_modules/@francesco/dsh-connectors` | symlink `../../../../../Documents/…` |
| `~/.dsh/profiles/desktop/node_modules/.pnpm/lock.yaml` | a **second copy of the lockfile that pnpm compares at boot** |

The `.pnpm/lock.yaml` copy is the trap: the project lockfile can look correct while boot still sees a
differing `link:` specifier and reinstalls. After editing both, `diff` them — they must be identical for
the importer block.

## Sequence that worked

1. Confirm the target is free, then `mv` the bundle directory.
2. Rewrite the `link:` spec in `package.json` (absolute path).
3. Rewrite the importer `specifier` and `version` in the project `pnpm-lock.yaml`
   (`version:` becomes the relative form, e.g. `link:../../connectors-bundle`).
4. `ln -sfn` the `node_modules/@francesco/dsh-connectors` symlink to the new directory.
5. Sync `node_modules/.pnpm/lock.yaml` so it is byte-identical to the project lockfile — this is the
   step that avoids a reinstall (and the network dependency that comes with it).
6. Leave `.bak-<date>-bundle` copies of the old `package.json` and lockfile in place as rollback.

Verification actually run (not code reading): both lockfiles parse; the `node_modules` symlink resolves
to the new dir; the patch declared in the bundle (`./cordis.patch.yml`) exists there and its 7 server
entries are intact; the four launcher scripts in `~/.dsh/connectors` (`server.mjs`, `mcp-filter.mjs`,
`launch-mcp.mjs`, `mcp-registry.mjs`) are untouched; no stale path references survive outside session
history, the two backups, and the audit document.

Effect is **not** live until DSH restarts. Rollback if the profile fails to load: move the directory
back, restore the two `.bak` files, and re-point the `node_modules` symlink at the original absolute
path.

Stale-path grep caveat: `.dsh/storages/session_projcache/*.json` and plugin-manager `pnpm.log` files
match the old path by design (history); they are not wiring.

## Same pass, two smaller items

**`CLARITY_API_TOKEN` removed from `~/.config/automations/credentials.env`** (canonical file; `~/.config/dsh`
is a symlink to it). Nothing read it — zero hits across skills, DSH connectors, Pi and Paseo configs, only
browser caches and old session logs. Loader and `.mcp.json` template check were re-run afterwards:
`missing: none`. `DEFAULT_GA4_PROPERTY` / `DEFAULT_GSC_SITE` are also still present and unread; they were
left alone deliberately rather than pruning a shared file.

**Paseo skills folded into the knowledge SSoT.** The six `paseo*` skill dirs now live in
`~/code/knowledge/skills/` with symlinks from `~/.agents/skills`, `~/.claude/skills` and
`~/.gemini/config/skills` — same pattern as `brainstorm`/`humour`, one copy. All six frontmatter `name:`
values were verified against the directory names after linking. `~/code/knowledge/README.md` was updated
to describe that layout (`~/.agents/skills` is a discovery root for both DSH and Pi).
