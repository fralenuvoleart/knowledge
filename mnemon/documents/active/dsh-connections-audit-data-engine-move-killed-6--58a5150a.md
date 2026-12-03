---
id: "58a5150a-707e-42f2-9ae5-84fe872d52b2"
title: "DSH connections audit — data-engine move killed 6/7 MCP servers; launcher and AGENTS.md fixed (3 Dec 2026)"
description: "Root cause and fix for the silent MCP startup failure after `seo/` moved to `.agents/skills/data-engine/` on 2026-12-02: repoRoot() probe in mcp-registry.mjs, the AGENTS.md pipeline path, before/after server tool counts, and the eight remaining stale or unowned pieces of the DSH knowledge layer."
status: "active"
created_at: "2026-12-02T19:37:40.817Z"
updated_at: "2026-12-02T19:37:40.817Z"
content_hash: "1b4ab253acb6bc7840334d5edf1e323d01ff6ac3bd06eb33f7803faafab3bdb1"
source_paths:
  - ".dsh/connectors/mcp-registry.mjs"
  - ".dsh/AGENTS.md"
  - "code/knowledge/README.md"
  - "code/knowledge/mnemon/README.md"
  - ".config/Claude/claude_desktop_config.json"
  - "Documents/deepseek-harness/default-workspace/dsh-connectors-bundle"
session_ids:
  - "30301220-96cc-4998-9e1f-0138440f84f7"
memory_body_ids:
  []
---

# DSH connections audit — the fifth layer was dead

Audit of what DSH 0.5.x actually reads for rules / memory / skills / credentials / connections, run
2026-12-03 on Francesco's machine. **Verdict: four layers worked, connections were dead — six of seven
MCP servers had failed to start in every session since the 2026-12-02 `seo/` → `data-engine` move.**
Fixed at the launcher; the running app still needs a restart to pick it up.

Related, still accurate on credential wiring: `5337ee6d-7589-4ad9-8bec-a401bba27292` and
`c2fabbc7-0ee9-4b68-beb0-bbd868a7e9a6`. Both describe the repo-root probe as
`seo/mcp-servers/google-ads-planner`; that string is what broke — the probe path is now
`.agents/skills/data-engine`.

## Layers and how each was verified

| Layer | Source | Proof |
|---|---|---|
| Rules | `~/.dsh/AGENTS.md` + `~/.agents/AGENTS.md` (→ `knowledge/USER.md`) | both present in the session prompt |
| Memory | `~/code/knowledge/mnemon` (`dataDir` + `userDataDir`) | `mnemon_status` healthy, document search returned real records |
| Skills | `~/.dsh/skills` → 11 repo skills, `~/.agents/skills` → brainstorm/humour/paseo, bundled office | all 26 listed in the session catalog |
| Credentials | `~/.config/dsh/credentials.env` (symlink → `~/.config/automations/credentials.env`) | `google_health` acquired a token |
| Connections | workspace connector bundle + `~/.dsh/connectors` | 1/7 → 7/7 servers after the fix |

## Root cause — a dead probe path, made silent

`~/.dsh/connectors/mcp-registry.mjs`:

- `repoRoot()` L19–33 took the first candidate that `existsSync`'d
  `seo/mcp-servers/google-ads-planner`. After the move nothing matched, so it threw
  `AUTOMATIONS repository not found`.
- L73 passed the same dead path as the Planner's `server.py` argument.
- `resolveServer()` builds the registry object **eagerly**, so one throw took out every server, not
  only the Planner. With `failOnStartupError: false` the failure produced no visible error — hence
  months of "MCP just doesn't work" silence.

`DSH_REPO_ROOT` was set in the environment but pointed at nothing useful, so the override never saved
it. The file's own comment promised "moving the repo is a one-line change here" — it wasn't.

## Fix applied

1. `mcp-registry.mjs` — one constant for the data-engine location, used both by the probe and by the
   Planner args; `DSH_REPO_ROOT` still wins when set.
2. `~/.dsh/AGENTS.md` — repo bullet said "`seo/` pipeline"; the SEO report row ran
   `seo/pipeline.py`. Both now point at `.agents/skills/data-engine/scripts/pipeline.py`.

## Verification (real probe, not code reading)

Pre-fix probe: analytics, search-console, google-ads, planner, kinsta, monday all returned 0 tools.
Post-fix, a fresh MCP handshake reported:

| Server | Tools | Matches filter JSON |
|---|---|---|
| analytics | 3 | yes |
| search-console | 14 | yes |
| google-ads | 3 | yes |
| google-ads-planner | 2 | yes |
| kinsta | 11 | yes |
| monday | 12 | yes |
| connectors | 10 | yes |

Two side results: calling a filtered-out tool returns `-32601 "not an exposed tool"` from
`mcp-filter`, which is the filter working, not a broken server; and the `analytics` / `search-console`
servers routinely report `status: timeout` in the probe while still exposing their full tool list —
timeout there means "slow handshake", not "dead".

## Still broken or stale (not fixed in that pass)

3. **`gh` is not authenticated as `fralenuvoleart`** — `gh auth status` says the keyring token is
   invalid, contradicting `AGENTS.md`. Needs an interactive `gh auth refresh`.
4. **paseo skills sit outside the SSoT.** Six skills exist only as three identical untracked copies
   (`~/.agents/skills`, `~/.claude/skills`, `~/.gemini/config/skills`); DSH loads the first. Nothing in
   `~/code/knowledge/` owns them, so a home rebuild loses them and edits drift between copies.
5. **`knowledge/README.md` is wrong** where it says global skills are not loaded by DSH — DSH scans
   `~/.agents/skills`, which is why brainstorm and humour appear in every session.
6. **Dead memory dirs documented as live.** `knowledge/mnemon/workspaces/<hash>/` holds two empty
   `MEMORY.md` from 6 Nov; current config writes one global store under `mnemon/runtime`, but
   `mnemon/README.md` still describes one store per project.
7. **Connector definitions live in a scratch folder.** The DSH profile links
   `@francesco/dsh-connectors` to `Documents/deepseek-harness/default-workspace/dsh-connectors-bundle`
   — not git, next to preview PNGs, outside `knowledge/`. Deleting that workspace severs every MCP
   connection.
8. **A second connection source.** `~/.config/Claude/claude_desktop_config.json` carries its own
   Kinsta key and an old `/mnt/backup/...` service-account path, contradicting "one secrets file".
9. **`knowledge/` is dirty** — 168 untracked documents plus modified runtime memory, README, FACTS
   and BACKLOG.

## Next steps, in order

1. Restart DSH — the running app holds the old registry; until then only `connectors` tools exist.
2. `gh auth refresh` (interactive, owner only).
3. Move `dsh-connectors-bundle` into `~/.dsh/connectors` or a repo so workspace cleanup can't sever
   connections.
4. Give the paseo skills one home in `knowledge/skills/` and symlink the three app dirs to it.
5. Commit `knowledge/` — a source of truth with 168 uncommitted documents is not one yet.

## Source paths

- `~/.dsh/connectors/mcp-registry.mjs` (probe + Planner args, the fix)
- `~/.dsh/AGENTS.md` (repo bullets, SEO report command)
- `~/code/knowledge/README.md`, `~/code/knowledge/mnemon/README.md`, `~/.config/Claude/claude_desktop_config.json`
- `~/Documents/deepseek-harness/default-workspace/dsh-connectors-bundle/` (bundle + `cordis.patch.yml`)
