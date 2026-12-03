---
id: "d3326c5b-42a9-42bb-b408-616bea7d110f"
title: "automations repo: seo-gate CI red on every push — root cause and options (Nov 2026)"
description: "Why GitHub emails arrive for fralenuvoleart/automations, where the workflow came from, and the three tests that fail on CI because .mcp.json is gitignored."
status: "active"
created_at: "2026-11-06T04:55:30.864Z"
updated_at: "2026-11-06T04:55:30.864Z"
content_hash: "e8bb33767c56ad077bc6d8ab919fe293ef1cca0db959ac4d634b2970d5784548"
source_paths:
  - ".github/workflows/seo-gate.yml"
  - "seo/check.sh"
  - "seo/tests/test_digest.py"
  - "seo/tests/test_pipeline.py"
  - "seo/tests/test_repo_links.py"
  - "tools/render-mcp-config.mjs"
  - "README.md"
session_ids:
  - "c8c4a451-7c9d-4216-a2f0-cec52c3b25c9"
memory_body_ids:
  []
---

# seo-gate CI is red on every push (repo `~/code/automations`, private, `fralenuvoleart/automations`)

Investigated 2026-11-06 after the owner asked why GitHub was emailing him. Answer, evidence and
options only — nothing was changed.

## Why the emails arrive

Not a subscription and not a local automation: `.github/workflows/seo-gate.yml` exists in the repo
and declares `on: push` and `on: pull_request` with no branch filter, so GitHub runs it on its own
runners (ubuntu-latest) for every push. GitHub's default Actions notification is "failed workflows
only", which is why only failures produce mail. `gh` could not confirm the exact setting — the token
lacks the `notifications` scope (`gh auth refresh -h github.com -s notifications` would add it).

## Where the workflow came from

Commit `ec43950` "ci: run seo/check.sh on push; worktree setup restores gitignored local config",
dated 2026-11-02, authored as `Fralenuvole Developer <dev@fralenuvole.art>` — the machine's global
git identity. Git cannot distinguish a human from an assistant commit here; authorship is just
whatever identity was configured. The job gets a read-only token (`Contents: read`), so it cannot
push back.

Job shape: matrix `python-version: ["3.10", "3.12", "3.13", "3.14"]`, `pip install "typst>=0.11"`
so the PDF theme and chart tests run, then `bash seo/check.sh` — a deliberate mirror of the local gate.

## Why it fails (run 42147448768, commit 067f8b6, 3.12 job, 13 s)

| Test | Failure |
|---|---|
| `seo/tests/test_digest.py` | `MCP config not found: .../work/automations/automations/.mcp.json` |
| `seo/tests/test_pipeline.py` | same missing `.mcp.json` |
| `seo/tests/test_repo_links.py` | `AssertionError: broken links` in `test_every_relative_markdown_link_resolves` |

Root cause of the first two: `.mcp.json` is gitignored by design. `README.md` documents the template
`.mcp.json.example` (tracked) rendered by `node tools/render-mcp-config.mjs` into the gitignored
output, because secrets are written in exactly one file. CI checks out only tracked files, so the
tests are asserting on a file that a clean checkout can never contain.

The 3.12 job fails first and fail-fast cancels the rest, so 3.10/3.13/3.14 show "Cancelled" rather
than their own verdicts. Five consecutive pushes (09:33–10:00 on 2026-11-06) were red this way.

## Options (owner decides)

1. Repo page → Watch → Custom → untick **Actions**: stops the mail, keeps the red runs.
2. Repo → Settings → Actions → General → **Disable actions**: stops the runs entirely.
3. Delete `.github/workflows/seo-gate.yml` and push: permanent removal.
4. Fix the three tests so a clean checkout is green — e.g. have the MCP-dependent tests skip when
   `.mcp.json` is absent, and repair the broken relative markdown links. This is the only option
   that keeps the off-machine gate meaningful.

Preference in the session was to treat the runs as genuinely red rather than noise, so option 4 is
the real fix and 1–3 are the quick silencers. Not yet approved or actioned.
