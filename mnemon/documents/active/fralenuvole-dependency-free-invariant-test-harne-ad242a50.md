---
id: "ad242a50-eadd-44d3-bfb6-fc3032e366d6"
title: "Fralenuvole — dependency-free invariant test harness, pre-commit hook and staging smoke script (Nov 2026)"
description: "Test infrastructure added to the Fralenuvole plugin after the 52-item fix pass: four invariant tests with WP stubbed (rewriter invalidation, flush accounting, cache-key contract, meta clear), a local pre-commit hook, and a staging smoke script. All files untracked at handoff."
status: "active"
created_at: "2026-11-10T08:43:10.550Z"
updated_at: "2026-11-10T08:43:10.550Z"
content_hash: "736026127d69921e44d2b2f94505e8c64dc1af4955003367f42a4817d0431827"
source_paths:
  - "wp-content/plugins/fralenuvole/tests/invariants/run.php"
  - "wp-content/plugins/fralenuvole/tests/invariants/lib/wp-stub.php"
  - "wp-content/plugins/fralenuvole/tests/invariants/install-pre-commit.sh"
  - "wp-content/plugins/fralenuvole/tests/smoke-urls.sh"
  - "wp-content/plugins/fralenuvole/tests/smoke-urls.example.txt"
session_ids:
  - "15b91318-92e3-49ba-b817-559f6c1d30cf"
memory_body_ids:
  []
---

# Fralenuvole — invariant tests, pre-commit hook, smoke script

Follow-up to `7fd50f6d-afe7-48e3-b02f-5e20600d1847` (the 52-item fix pass, which owns the
rewrite-flush design these tests now guard) and the defect register `6952cc8c-aa5b-4906-a08a-6ec5939e04d5`.
Plugin root: `~/code/pbservices/wp-content/plugins/fralenuvole/`. Everything below is **new and
untracked** — nothing was committed; committing will run the hook and pass.

## Why this shape

No PHPUnit, no WordPress, no database. Plain PHP with WordPress stubbed, because the properties worth
guarding (option-write counts, flush timing, cache-key equality) are observable from function calls and
global state alone, and the plugin's real test path would need a live site.

- `tests/invariants/run.php` — runner; globs `*-test.php` and runs **each file in its own PHP process**
  so stubs and function declarations cannot collide. Exit 1 if any file fails; `--quiet` prints one line
  per file.
- `tests/invariants/lib/wp-stub.php` — the shim (options store, actions/filters, cron, term meta).
- `tests/invariants/lib/assert.php` — assertion helpers.

Run with `php tests/invariants/run.php`. 4 files, 53 assertions, all green.

## What each file guards

| File | Property |
|---|---|
| `rewriter-invalidation-test.php` | Steady request performs **zero** option writes and does not bump the exclusion version; a changed registry writes the hash and bumps the version exactly once each; the per-post-type / per-taxonomy hash-refresh hooks stay gone (one refresh callback only). |
| `flush-accounting-test.php` | One flush per change; never in the same request that raised it, never on frontend; the pending flag survives to the next admin/cron request; an init-time flush survives the dispatcher's exit and leaves a pending flush behind; activation schedules **one** event (the legacy flush event must not also be scheduled). |
| `cache-key-contract-test.php` | Writer key equals the clearer key, including the explicit-language case; language groups prefix by language and never share a key; non-language groups ignore the language argument; hashed array keys keep `a/b` and `ab` distinct and stay stable. |
| `meta-clear-test.php` | Overlapping language lists union without duplicate deletes; nothing tracked means no key deletes and no group clears; one batch clear per tracked object; language deletion purges the metafields group across languages; a removed language is unreachable per object. |

While authoring, `flush-accounting-test.php` first failed on "activation does not also schedule the
legacy flush event": the test expectation was corrected to the code's actual single-event behaviour,
after which all 20 assertions passed.

## Pre-commit hook

`tests/invariants/install-pre-commit.sh` writes `.git/hooks/pre-commit` (backs up a foreign hook first),
then the hook runs `php tests/invariants/run.php` followed by `php -l` on staged PHP files. Verified by
running it directly: exit 0. The hook is local to this clone — it is not part of the repo, so a fresh
clone needs the installer re-run.

## Staging smoke script

`tests/smoke-urls.sh <base-url> [url-list-file]` — POSIX sh, curl only. For the homepage and every listed
URL it checks: HTTP 200, at most one redirect, a self-referencing canonical (or the expected canonical
given as the second `|`-separated field of a list line), and no leftover `{{...}}` translation delimiters.
With no list file it also checks every `hreflang` alternate advertised on the homepage, so the language
homepages need no configuration. Example list: `tests/smoke-urls.example.txt`.

Validated end-to-end against a local fixture (`http://127.0.0.1:8765/` and `/it/` → both ok, exit 0).

**Caveat found:** `https://pbservices.ge/` answers **403 to non-browser clients** (curl, exit 0, no
redirect), so the script cannot be run against the live site from this machine — the failure reads as a
missing canonical when it is really a blocked user agent. Run it from an allowed network or against the
staging domain. `https://pbservices.ge/wp-config.php(.frl)` returning 403 is the same host-level
protection noted in `0b812103-73ae-4daa-adf5-9b4af9646dd1`.

## Gate at handoff

`php -l` 175 files exit 0 · PHPStan `[OK] No errors` · PHPCS 164 files (9 in `tests/`) 0 issues ·
all four invariant files pass · pre-commit hook exit 0.

## State

`9e8c8e2 v5.8.9 Alpha` holds the seven fixed files from the fix pass. Untracked additions:
`tests/invariants/` (11 files), `tests/smoke-urls.sh`, `tests/smoke-urls.example.txt`.
