# knowledge

Facts about me and about my projects, kept as plain files. Readable without any tool — a text editor
and a decade are enough.

## What is here

| Path | Holds |
|---|---|
| `USER.md` | global permanent rules (symlinked into DSH, Pi, Claude Code, and Antigravity) |
| `FRALENUVOLE-PORTRAIT.md` | *Fralenuvole* — personal portrait drawn from this archive (for reading, not loaded by tools) |
| `FACTS.md` | shared operational facts (IDs, SSH ports, API limits, credential stores, repo traps) |
| `BACKLOG.md` | single cross-project parking lot for deferred polish and mid-flight discoveries |
| `sites/<domain>.md` | per-site hot operational memory (≤ 80 lines, read every report run) + `<domain>-log.md` cold deploy/action archive |
| `projects/<repo>/` | four files per repository, carried over from the old `memory-bank/` folders |
| `prompts/` | reusable starter prompts with usage instructions (symlinked to `~/.pi/agent/prompts` for Pi) |
| `skills/` | global, tool-agnostic skills (`brainstorm`, `humour`; symlinked into `~/.agents/skills/`, `~/.claude/skills/` and `~/.gemini/config/skills/`). `~/.agents/skills` is a discovery root for both DSH and Pi, so these load there too. Repo-bound skills live in `~/code/automations/.agents/skills/` (Antigravity via `~/.gemini/config/skills.json`, Pi via `~/.pi/agent/settings.json` `skills`, DSH via `~/.dsh/skills`). The Paseo `paseo*` skills are IDE-specific: that app installs its own copies into the same app skill dirs, and this repo does not track them |

Each project folder holds the same four files:

- `productContext.md` — what it is, and who it is for
- `systemPatterns.md` — how it is built, and what must not break
- `activeContext.md` — **only** what is true now and what is open; hard cap ≤ 60 lines
- `progress.md` — how it got here, dated, newest first

When something finishes, it moves from `activeContext.md` to `progress.md` and leaves the active file.
That is the rule that stops the two from saying the same thing.

## How tools read it

- `USER.md` is symlinked into each tool's native global slot (`~/.agents/AGENTS.md` for DSH, `~/.pi/agent/AGENTS.md` for Pi, `~/.claude/CLAUDE.md` for Claude Code, `~/.gemini/config/rules/AGENTS.md` for Antigravity), so it loads automatically everywhere.
- `FACTS.md` and `projects/<repo>/` load on demand when a task needs them.
- Each tool's built-in auto-memory (`mnemon/runtime/`, `~/.pi/agent/memory/`, `~/.claude/projects/*/memory/`, `~/.gemini/antigravity/brain/`) is treated as disposable local working cache — never as the source of truth for rules.

## The rule that keeps it working

**One fact, one zone.** If the same thing appears twice, one copy is wrong. When something changes shape
— a path, a default, a removed tool — fix it here in the same task that changed it.

Precedence when two sources disagree: **`AGENTS.md` wins for rules, this folder wins for facts, and the
newer dated entry wins over the older one.**

## Project map

| Folder | Project | Code |
|---|---|---|
| `projects/automations/` | the skills repo and the SEO pipeline | `~/code/automations` |
| `projects/pbservices/` | the `pbservices.ge` WordPress site | `~/code/pbservices` |
| `projects/fralenuvole/` | the `fralenuvole` WordPress plugin | `~/code/pbservices/wp-content/plugins/fralenuvole` |
| `projects/sevalla/` | automation services shared with collaborators | `~/code/sevalla` |
