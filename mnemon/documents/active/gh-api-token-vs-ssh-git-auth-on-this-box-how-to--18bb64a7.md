---
id: "18bb64a7-e02d-405f-b7f5-c46acfcf9418"
title: "`gh` API token vs SSH git auth on this box: how to tell which credential is dead (resolved 3 Dec 2026)"
description: "Resolution of the \"gh is not authenticated\" item left open by the DSH connections audit: SSH git auth and the gh-stored API token are independent credentials, so `git push` succeeding says nothing about `gh api`. Includes the fingerprint/mtime checks used to prove which one was broken and the final verified state."
status: "active"
created_at: "2026-12-03T01:54:38.288Z"
updated_at: "2026-12-03T01:54:38.288Z"
content_hash: "13d19b0d3e445ec1a4fe4358009505e4804a02913d7c4d7a3000ba71e8da1ddd"
source_paths:
  - ".dsh/AGENTS.md"
  - ".config/gh/hosts.yml"
  - ".config/gh/config.yml"
  - ".local/share/keyrings/login.keyring"
  - ".dsh/connectors/mcp-registry.mjs"
session_ids:
  - "7f8faeab-b255-4d47-bf5c-793dfbb6e2b9"
memory_body_ids:
  []
---

# `gh` API token vs SSH git auth

Closes item 3 of the 3 Dec 2026 DSH connections audit (see document
`58a5150a-707e-42f2-9ae5-84fe872d52b2` for the MCP registry root cause and the rest of that pass).

## The distinction

Two unrelated credentials share the GitHub account `fralenuvoleart`:

| Path | What it authenticates | How it failed / passed |
|---|---|---|
| SSH key (`ssh -T git@github.com`) | clone, fetch, push | always worked — "Hi fralenuvoleart!" |
| Token in the gh keyring | every `gh` subcommand: `api`, `pr`, `issue`, `release`, `auth status` | token revoked/expired server-side: `gh api user` → HTTP 401 Bad credentials |

So `git push --dry-run` succeeding, and `git ls-remote` listing branches, are **not** evidence that
`gh` works. The reverse also holds: a green `gh auth status` says nothing about SSH remotes.

## Diagnosis that actually settles it

1. `gh api user` (and `--hostname github.com`) → any 401 is the stored token, not the account, not the
   network. The same URL with no `Authorization` header returns HTTP 200, which rules out proxy/DNS.
2. Fingerprint the stored credential: `gh auth token | sha256sum | cut -c1-12`. A refresh only
   "lands" on this machine if that prefix **changes**.
3. Timestamps are the tell for whether a refresh ran here at all: a successful login/refresh rewrites
   `~/.local/share/keyrings/login.keyring` and/or `~/.config/gh/hosts.yml`. A user reporting "I
   refreshed it" while both mtimes are older than the claim means it was run elsewhere (another
   machine, container, root shell).
4. `GH_TOKEN` / `GITHUB_TOKEN` unset in both fish and non-login shells excludes an env-vs-keyring
   split; `GH_CONFIG_DIR` empty means the default `~/.config/gh` is in play.

## Outcome

Second attempt (`gh auth login -h github.com -p ssh -w`, finished in the browser on this box) changed
the token fingerprint and `gh api user` then returned HTTP 200 as `fralenuvoleart`;
`gh auth status` reports "Logged in to github.com account fralenuvoleart (keyring)", protocol ssh.

The claim in `~/.dsh/AGENTS.md` ("GitHub — `gh` CLI, authenticated as `fralenuvoleart`") is therefore
true as written and needs no edit. Do not "fix" that line again on the strength of a single 401; check
the fingerprint and keyring mtime first.

## Lesson worth keeping

When a credential looks dead, name *which* credential before touching config: here the account was
correct in every check the user cited, and the audit's own wording ("not authenticated") was wrong in
what it implied. Verify with the real API call, not with the surrounding commands that happen to work.
