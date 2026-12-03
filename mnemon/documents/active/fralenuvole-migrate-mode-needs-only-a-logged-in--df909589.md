---
id: "df909589-a3a1-4644-99e2-e1e407b6d1c5"
title: "Fralenuvole — migrate mode needs only a logged-in user; FRL_MIGRATE_KEY removed, Query Monitor stays active on production (Nov 2026)"
description: "User decisions closing the two open items from the review round: FRL_MIGRATE_KEY and ?frl_key= deleted so ?frlmode=migrate grants any logged-in user, and query-monitor is confirmed intentionally active on fralenuvole.art and master. Supersedes the migrate-access description in 97568b4e."
status: "active"
created_at: "2026-11-10T00:14:50.159Z"
updated_at: "2026-11-10T00:14:50.159Z"
content_hash: "3a7231030580bfd72de97622f9edff190af344ec7cc22a0603695ec68bae6d78"
source_paths:
  - "includes/helpers/functions-access-control.php"
  - "includes/bootstrap.php"
  - "core/environment/class-environment-manager.php"
  - "config/environment/config-environment.php"
  - "docs/CORE-DEBUGGER.md"
  - "docs/PLUGIN-PERMISSIONS.md"
  - "docs/CORE-ENVIRONMENT.md"
session_ids:
  - "513c3760-8686-42ff-b9c9-877c16b9e0ad"
memory_body_ids:
  []
---

# Fralenuvole — migrate mode = logged-in user, no break-glass key

Closes the two open decisions recorded at the end of
`c12545eb-3f64-4a9a-ab07-67096a0bbff9` (review round: base-removal double-strip, static-front
anchoring, per-session nonce keys). **This supersedes the migrate-access rule as written in
`97568b4e-ef2f-46cb-b998-b08dc873acb6` §1**, which described an administrator-only branch that no
longer exists. Paths are relative to the fralenuvole plugin root.

## 1. `FRL_MIGRATE_KEY` / `?frl_key=` removed — any logged-in user gets migrate mode

The user rejected the break-glass design outright ("I don't want this behavior"): the only
requirement for `?frlmode=migrate` is a logged-in session, not a secret constant plus a matching
query parameter, and not administrator capabilities.

`frl_has_access()` in `includes/helpers/functions-access-control.php` now has one rule instead of
three:

```php
// Migrate mode: break-glass access for a logged-in user.
if ( defined( 'FRL_MODE' ) && FRL_MODE === 'migrate'
	&& function_exists( 'is_user_logged_in' ) && is_user_logged_in()
) {
	return true;
}
```

- The `hash_equals( FRL_MIGRATE_KEY, $_GET['frl_key'] )` branch and the
  `current_user_can( 'manage_options' )` branch were both deleted, so there is exactly one condition
  to reason about.
- A repo-wide grep for `FRL_MIGRATE_KEY` / `frl_key` returns nothing.
- `function_exists( 'is_user_logged_in' )` is kept as a guard for load paths where WP's pluggable
  functions are not yet defined (same reason the earlier admin branch had a `function_exists` guard).
- Docs corrected in four places so nothing still instructs defining a removed constant:
  `docs/CORE-DEBUGGER.md`, `docs/PLUGIN-PERMISSIONS.md`, `docs/CORE-ENVIRONMENT.md`, and the
  `includes/bootstrap.php` docblock for `?frlmode=`.

Harness result: logged-in + migrate + no key → `GRANTED` / `GRANTED`; logged-out + migrate + no key
→ `DENIED` / `DENIED`.

### Consequence worth remembering

`Frl_Environment_Manager::enforce_environment_settings()` runs through `frl_has_access()`, so
environment enforcement in migrate mode now also requires a logged-in session. An anonymous request
carrying `?frlmode=migrate` no longer triggers enforcement — that is accepted, not a regression.

## 2. Query Monitor on production is intentional

Active-wins environment config activates `query-monitor` on `fralenuvole.art` and `master` because
both environment templates list it active while the base default lists it inactive. The user
confirmed this is what they want; `config/environment/config-environment.php` was left untouched and
the active-wins rule stays as is. Do not "fix" this in a later round.

## Gate

| Check | Result |
|---|---|
| `php -l`, all touched files | clean |
| PHPStan level 5 | baseline 150 → **145**, no new findings |
| PHPCS (changed files) | 0 errors, 2 pre-existing warnings (1 file) |
| Phone pattern-gate regression | 35/35 PASSED |
| Migrate harness | logged-in granted, anonymous denied |

Final diff **51 files, +1096/−1018**, staged so the index matches the worktree.
