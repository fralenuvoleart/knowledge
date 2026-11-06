# knowledge

Facts about me and about my projects, kept as plain files. Readable without any tool — a text editor
and a decade are enough.

## What is here

| Path | Holds |
|---|---|
| `USER.md` | who I am, how I want to be worked with |
| `projects/<repo>/` | four files per repository, carried over from the old `memory-bank/` folders |

Each project folder holds the same four files:

- `productContext.md` — what it is, and who it is for
- `systemPatterns.md` — how it is built, and what must not break
- `activeContext.md` — **only** what is true now and what is open; short on purpose
- `progress.md` — how it got here, dated, newest first

When something finishes, it moves from `activeContext.md` to `progress.md` and leaves the active file.
That is the rule that stops the two from saying the same thing.

## How tools read it

- `~/.dsh/AGENTS.md` names `USER.md` and tells the agent to read it first.
- Each repository's `AGENTS.md` names its folder below.
- Nothing here loads automatically. An agent opens a file when the task needs it.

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
