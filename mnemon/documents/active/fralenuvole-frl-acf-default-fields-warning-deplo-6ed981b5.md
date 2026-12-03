---
id: "6ed981b5-bde0-4508-b60c-ad1ae5422577"
title: "Fralenuvole `$frl_acf_default_fields` warning — deployed-build forensics and the guard already in main (Nov 2026)"
description: "Root-cause of the pbservices.ge log warning \"Undefined variable $frl_acf_default_fields\" at functions-modules.php:251, proven to come from an old on-site build (commits 148927c/341a091, v5.7.4.4), with a PHP 8.5.12 reproduction harness, no-regression check, branch/version map, and the live-verification dead ends."
status: "active"
created_at: "2026-11-09T11:49:49.551Z"
updated_at: "2026-11-09T11:49:49.551Z"
content_hash: "d16873e7625a1590f6df839482e19a3bb87675478af295322830e0a3eaedcee2"
source_paths:
  - "includes/helpers/functions-modules.php"
  - "modules/acf/config-options-acf.php"
  - "config/config-base.php"
  - "includes/helpers/functions.php"
  - "fralenuvole.php"
session_ids:
  - "63cc80eb-6b9f-4c54-b389-0e4b605ebbfb"
memory_body_ids:
  []
---

# Fralenuvole `$frl_acf_default_fields` warning — what it actually is

Investigation into a live warning on **pbservices.ge** (`.../wp-content/plugins/fralenuvole`):

```
PHP Warning: Undefined variable $frl_acf_default_fields in .../includes/helpers/functions-modules.php on line 251
```

**Conclusion: the repo is already fixed; the warning comes from an older build deployed on the site.**
Nothing in the current codebase can emit it. That makes this a deployment-verification problem, not a
code problem. Follow-up to the Fralenuvole audit `6952cc8c-aa5b-4906-a08a-6ec5939e04d5` and rounds
`c27e1a00-f9a3-4830-b4cb-b0b028a780c5` / `3afc5c0c-9502-4289-bda6-53f12f1b82e3`. Paths are relative to
the fralenuvole plugin root.

## Mechanism

`frl_modules_module_get_config($module_key)` in `includes/helpers/functions-modules.php` includes the
module's `config-options-*.php` and then dereferences a variable built from the module key:

```php
$var_name = frl_prefix( $module_key . '_default_fields' );   // frl_acf_default_fields
if ( frl_is_array_not_empty( $$var_name ) ) {                 // line 251 in the buggy build
```

A `$$var_name` dereference of a variable the included file never defines emits the warning. It is benign
in effect — `frl_is_array_not_empty(null)` is false, so the function already returned `array()` — which
is why it appeared as log noise rather than a broken page.

## Why line 251 pins the deployed build

Three conditions must coincide: line 251 *is* the `if ( frl_is_array_not_empty( $$var_name ) )` line,
`modules/acf/config-options-acf.php` *exists* (so it gets included), and that file defines no
`$frl_acf_default_fields`.

| Commit | Date | Version | Line 251 is the `$$var_name` check | ACF config file |
|---|---|---|---|---|
| `148927c` | 2026-07-09 | 5.7.4.4 | yes, no guard | present, header/guard only |
| `341a091` | 2026-07-09 | 5.7.4.4 | yes, no guard | present, header/guard only |
| `5112603` | 2026-07-09 (+~20 min) | 5.7.4.4 | no — `isset()` guard added | `$frl_acf_default_fields = array();` restored |
| `301d93d` | 2026-07-09 | 5.7.4.4 | — | file **deleted** (`D modules/acf/config-options-acf.php`) |
| main HEAD | — | 5.8.8 | no — guarded | absent |

So `148927c` / `341a091` are the only revisions that reproduce the line number *and* the file state.
Earlier history is not a candidate: the file was a full options array until `7e43b2e` (2026-07-07); the
"add options to modules tab" docblock and `section_title_acf` / `acf_icon_field` /
`acf_icon_shortcode` fields were progressively stripped on 2026-07-09, and `0822452` had already
removed the ACF Icon sub-module.

`301d93d` is a plain deletion, **not** a rename into `config-constants-acf.php` — that rename hypothesis
was tested and is wrong.

## Reproduction (PHP 8.5.12, local)

Ran the real `functions-modules.php` in a harness with an ACF-shaped config file (bootstrap guard only):

- old code → `PHP Warning: Undefined variable $frl_acf_default_fields` — reproduced verbatim;
- `isset( $$var_name ) ? $$var_name : array()` (current main) → no warning, returns `array()`;
- `$$var_name ?? array()` → no warning, returns `array()`.

No-regression check: on a module that *does* define fields, old and new output were byte-identical
(`IDENTICAL`). The guard changes nothing except the log line, because both versions already fell
through to `array()` when the variable was absent.

Grep for `acf_icon_field` / `acf_icon_shortcode` in current code: **no references**, so the removed ACF
defaults have no live consumer.

## The fix, if the site is not upgraded

Either is sufficient and is a one-line/two-line edit:

1. **Loader guard (preferred, protects every module)** in the *deployed* `includes/helpers/functions-modules.php`:

   ```php
   $var_name    = frl_prefix( $module_key . '_default_fields' );
   $field_value = isset( $$var_name ) ? $$var_name : array();
   if ( frl_is_array_not_empty( $field_value ) ) {
       return $field_value;
   }
   ```
2. Or add `$frl_acf_default_fields = array();` after the bootstrap guard in the deployed
   `modules/acf/config-options-acf.php`.

**Do not copy the whole current `functions-modules.php` onto an old build** — it calls helpers that may
not exist in the shipped version. Patch the two lines, or ship the 5.8.8 upgrade deliberately (staging
first).

## Deployment risk this exposed

If live really is on 5.7.4.4, then everything committed after 2026-07-09 — including the Nov 7–8
performance work and the remediation rounds — **is not on pbservices.ge**. That is the bigger issue.

The `master` branch is a second trap: it sits at 5.7.2 (head `6c6d41d`, 2026-05-14) and has **no
guard at all**, so any build from it warns again. Keep it out of deployments or cherry-pick the guard.

## Why live could not be read (all dead ends)

- Kinsta MCP `environments_wp-cli` returns `NOT_FOUND` for env `c80108e0-0999-42e8-93a9-eb6f1945f691`
  (site `d764a7a4-6dab-4b52-bc7a-9e6772c34fe2`) although `logs_get` works for the same env id — the WP-CLI
  tool is broken, not the credentials.
- The public Kinsta API has no `wp-cli` route; every guessed shape
  (`/environments/<id>/wp-cli`, `/sites/<site>/environments/<env>/tools/wp-cli`, `.../wp-cli/execute`)
  returned 404.
- SSH `pbservicesge_706@89.168.108.245` → `Permission denied (publickey,password)`; `~/.ssh/config` only
  knows `OVH` and `hetzner-ailab`.
- `pbservicesge.kinsta.cloud` and the public site answer **403** (Cloudflare "Just a moment..." challenge).

So "the deployed build is the 2026-07-09 one" is **deduced from the line number and config-file state, not
read from the live file**. One check settles it: WP Admin → Plugins → Fralenuvole version.
`5.7.4.4` = the July build with the bug; `5.8.8` = the warning has another source and needs a second look.

## Loose end

The log entries also mention classes (`Frl_Diag`, cache-manager) — `Frl_Diag` lives in
`assets/mu/zz-cache-flush-logger.php` and `class-cache-manager.php` dates to `b51a967` (2026-04-01), so
the live plugin could plausibly be a *mixed* deployment. Not resolved; another reason to check the
reported plugin version first.
