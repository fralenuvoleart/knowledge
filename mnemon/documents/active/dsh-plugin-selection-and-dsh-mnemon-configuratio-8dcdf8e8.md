---
id: "8dcdf8e8-d1a0-4f8b-b924-a7a65af0a8a5"
title: "DSH plugin selection and dsh-mnemon configuration (Nov 2026)"
description: "Decision record for DSH plugin evaluation (dsh-context, dsh-mnemon, skills-manager, better-sidebar, dshfind) and the chosen mnemon component settings and storage layout."
status: "active"
created_at: "2026-11-06T02:21:50.092Z"
updated_at: "2026-11-06T02:21:50.092Z"
content_hash: "e4e50c777d6db742f0859d663621647e69fc05257a0d5022c9c8a5b5a5d376ea"
source_paths:
  []
session_ids:
  - "1aa22a91-f309-4b80-8870-17981daa072c"
memory_body_ids:
  []
---

# DSH plugin selection and dsh-mnemon configuration (Nov 2026)

Decision record from a session on the desktop profile of DeepSeek Harness (0.2.1 line).
Purpose: know which plugins were judged worth installing and why, and how mnemon is configured,
without re-reading four READMEs next time.

## Installed and enabled

| Plugin | Version | What it gives |
|---|---|---|
| `dsh-context` | 0.81.2 | Read-only insight into token composition per request, cost per session, cache hit rate, which tool schemas consume context, what each compaction reclaims. Measured answers to "what does a turn cost / where do my tokens go". |
| `dsh-mnemon` | 0.5.40 | Runtime hot memory (`USER.md` + `MEMORY.md`), project Documents, memory-space providers, skills page, idle-review subagent. |

Installation was done through the plugin manager, which also records the bundles in the desktop
profile: dependencies `dsh-context` and `dsh-mnemon` alongside `@francesco/dsh-connectors`, and
matching `dsh.profile.bundles` entries. A page refresh is needed to see dsh-context's Context panel.

Caveat for dsh-context: its per-category figures are estimates from DSH density heuristics, not
billing data; exact provider numbers appear only when a step is pinned (Actual Prompt / Output /
Cache). Use it to locate the expensive thing, not to audit an invoice.

## Evaluated and declined

- **`dsh-skills-manager`** — scans 20+ agent directories (Roo, Claude Code, Codex, Cursor,
  Windsurf, Qoder, ...) to centralise skills. Declined: it wants to write to `~/.dsh/skills`, which
  is a symlink into `~/code/automations/.agents/dsh-skills`; writing through the link bypasses the
  repo's skill gate. It also solves a "too many agent layers" problem that was deliberately removed
  (Roo dropped, Pi kept as the only fallback). Revisit only if three or more agents are used again.
- **`DSH-better-sidebar`** — full workbench (file tree, git graph + commit panel, editable editor,
  bottom terminal, subagent topology). Declined: rebuilds the editor role already given to Code OSS,
  needs host 0.2.2-rc.1+ (would require pinning v0.28.2 on the 0.2.1 line), and its own README states
  that since v0.23.0 the fs routes do no workspace-containment check — they can read/write any path
  the host user can reach. The only desirable piece was the subagent topology view.
- **`dshfind`** — not software: an Astro community site (dshfind.com) indexing plugins by the GitHub
  topic `dsh-plugin`, plus structured lessons from DSH basics up to the Cordis paper concepts. Verdict:
  use the lessons as reading, don't "install" anything.

## dsh-mnemon component settings chosen

mnemon installs with every component enabled; the intended profile is selective:

| Component | Setting | Rationale |
|---|---|---|
| Runtime memory (`USER.md` + `MEMORY.md`) | **on** | The only part plain files cannot do: loads into every turn without being opened. |
| Project Documents | **on** | It is mnemon's *automatic* memory written by the agent; `knowledge/projects/` is the *handwritten* record. Different author, different job — duplication is a discipline issue, not a feature argument. Documents are workspace-scoped with long ids, so they are searched, not browsed. |
| Memory Spaces (9 third-party providers: native, OpenViking, Honcho, mem0, Hindsight, Holographic, RetainDB, Byterover, Supermemory) | **off** | Third-party backends; client data leaving the machine for no benefit here. A missing-source warning on the Memory System page is expected and cosmetic. |
| Skills source | **off** | It can rewrite `SKILL.md` files, which govern the agents; not worth the risk. |
| Default layered strategy (`mnemon-strategy-default-three-tier`) | left on | With the other components off it degrades to runtime memory only, which is the wanted behaviour. Optional strategies (general, auto-capture, light-context, scoped) ship disabled. |

Idle review / auto-capture to be tried later and compared against what would have been written by hand.

## Storage location decision

mnemon state stays at `~/.mnemon/` (`documents/`, `runtime/MEMORY.md`, `runtime/memories.json`,
`runtime/USER.md`), **outside** the `knowledge/` repository. Reason: `knowledge/` promises plain files
readable by a human and written by hand; mnemon's store is generated JSON plus databases and lock files.
Putting it inside would create one folder with two owners and force git-ignores inside a committed
tree. The honest version of "one place" is: one place for knowledge, one documented place for tool
state — a line added to the knowledge README.

## Reusable criteria for judging a DSH plugin

1. Does it write anywhere that matters (skills dir, knowledge repo, symlinked directories)?
2. What filesystem reach does it have — are its routes workspace-contained, or can it read the whole disk?
3. Does it replace a role already assigned elsewhere (e.g. editor → Code OSS)?
4. Is the host version compatible, or would the plugin pin the harness back?
5. What does it give me, at a glance — the README feature table and demo video answer this better than
   any plugin directory, whose descriptions are too dry to decide from.
