# knowledge

Facts about me and about my projects, kept as plain files. **Readable without any tool** — a text
editor and a decade are enough. Nothing here depends on an agent, a plugin or a service.

## Zones, and who owns each

| Zone | Written by | Holds |
|---|---|---|
| `user.md` | me (or the agent, when I ask) | who I am, how I want to be worked with |
| `projects/<name>/` | me, or the agent when I ask | how each project is built, where it stands, how it got here |
| `runtime/` | **the agent, automatically** (when a memory plugin is enabled) | small observed facts |
| `documents/` | **the agent** (when a memory plugin is enabled) | investigations and handovers it wrote |

`runtime/` and `documents/` belong to whatever memory tool is installed. They do not exist until one is.
Everything else is mine and must never be generated wholesale.

## The rule that keeps it working

**One fact, one zone.** If the same thing appears twice, one copy is wrong. When something changes
shape — a path, a default, a removed tool — fix it here in the same task that changed it.

Precedence, when two sources disagree: **`AGENTS.md` wins for rules, this folder wins for facts, and the
newer dated entry wins over an older one.**

## How tools read it

- `~/.dsh/AGENTS.md` names `user.md` and tells the agent to read it first.
- Each repository's `AGENTS.md` names its project folder below.
- Nothing here is loaded automatically. An agent opens a file when the task needs it, and the pointers
  above are what make it know that.

## Project map

| Folder | Project | Code |
|---|---|---|
| `projects/automations/` | the skills repo and the SEO pipeline | `~/code/automations` |
| `projects/pbservices/` | the `pbservices.ge` WordPress site | `~/code/pbservices` |

Each project folder holds four files: `product.md` (what it is, who for), `system.md` (how it is built,
what must not break), `state.md` (where it stands now), `log.md` (dated history).
