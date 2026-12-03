---
id: "da00622b-71c1-480c-9057-b5b4b6477f62"
title: "Fralenuvole — migrate-mode access model finalized (administrators, plugin capability only)"
description: "Final, user-approved rule for ?frlmode=migrate in the fralenuvole plugin: FRL_MIGRATE_KEY removed, administrators bypass only FRL_PLUGIN_ACCESS (delete_plugins), the superadmin gate stays intact; plus the confirmed decision to keep Query Monitor active on production."
status: "active"
created_at: "2026-11-10T00:20:39.017Z"
updated_at: "2026-11-10T00:20:39.017Z"
content_hash: "7c31515d9913ab7d0838310aca8b19b68fe45fa430e2b0d79f3067d04b756218"
source_paths:
  - "includes/helpers/functions-access-control.php"
  - "includes/bootstrap.php"
  - "core/environment/class-environment-manager.php"
  - "config/environment/config-environment.php"
  - "docs/CORE-DEBUGGER.md"
  - "docs/PLUGIN-PERMISSIONS.md"
  - "docs/CORE-ENVIRONMENT.md"
session_ids:
  - "56cd47d9-9d10-4253-b029-9d2ec8810432"
memory_body_ids:
  []
---

# Fralenuvole — migrate-mode access model, final form

Closes the two open decisions left by `c12545eb-3f64-4a9a-ab07-67096a0bbff9` (review round:
base-removal double-strip, static-front anchoring, per-session nonce keys). Earlier context:
`19ea6845-7c09-4509-84ce-558d25a2c85d`, `97568b4e-ef2f-46cb-b998-b08dc873acb6`. Paths are relative to
the fralenuvole plugin root.

The user iterated three times on this rule in one turn; the final shape below is the one he approved,
not an intermediate.

## Final rule in `frl_has_access()`

`includes/helpers/functions-access-control.php`:

```php
function frl_has_access( $capability = FRL_PLUGIN_ACCESS ) {
	// Migrate mode: administrators bypass the plugin capability only, never superadmin.
	if ( defined( 'FRL_MODE' ) && FRL_MODE === 'migrate'
		&& $capability === FRL_PLUGIN_ACCESS
		&& function_exists( 'current_user_can' ) && current_user_can( 'manage_options' )
	) {
		return true;
	}

	// Standard loading: current_user_can is available …
```

Verified against the real function (not a replica):

```
administrator (uid 7, manage_options, not superadmin)
  default (delete_plugins): GRANTED      superadmin: DENIED
superadmin (uid 1)
  default (delete_plugins): GRANTED      superadmin: GRANTED
subscriber (uid 9)
  default (delete_plugins): DENIED       superadmin: DENIED
```

## Why the capability guard exists

`FRL_PLUGIN_ACCESS` is `delete_plugins`; `'superadmin'` is a pseudo-capability exclusive to User ID 1
(see `docs/PLUGIN-PERMISSIONS.md`). A bare `return true` in migrate mode granted *every* capability,
including the destructive User-ID-1-only actions — the user caught this explicitly. Migrate mode is
break-glass access to the plugin during a domain migration, so it unlocks the plugin capability and
nothing else; the superadmin gate keeps resolving through its own branch.

## Removed: `FRL_MIGRATE_KEY` and `?frl_key=`

The constant was defined nowhere in the repo and the user did not want that break-glass path. Deleted
from `frl_has_access()` and from all documentation; grep confirms zero references remain. Consequence
worth remembering: Environment Manager enforcement in migrate mode also runs through
`frl_has_access()`, so an anonymous request carrying `?frlmode=migrate` no longer triggers enforcement.

Docs kept in step in four places: `docs/CORE-DEBUGGER.md`, `docs/PLUGIN-PERMISSIONS.md`,
`docs/CORE-ENVIRONMENT.md`, and the `includes/bootstrap.php` docblock (plus the
`core/environment/class-environment-manager.php` comment).

## Query Monitor on production — intended

Under the active-wins rule, `query-monitor` is activated on `fralenuvole.art` and `master` because both
environment templates list it active while the base default lists it inactive. The user confirmed this
is correct; `config/environment/config-environment.php` was deliberately left untouched.

## Gate at the end of the round

| Check | Result |
|---|---|
| `php -l`, all touched files | clean |
| PHPStan level 5 | baseline 150 → 145, no new findings |
| PHPCS (changed files) | 0 errors, 2 pre-existing warnings |
| Phone pattern-gate regression | 35/35 |
| Migrate access harness | admin granted, subscriber and anonymous denied |

Diff for the whole round: 51 files, +1096/−1018, staged so the index matched the worktree.
