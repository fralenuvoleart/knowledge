# System Patterns

A WordPress installation. The repository at `~/code/pbservices` is **not** a copy of the site — it tracks
only the files edited on it.

## What is ours

- `wp-content/themes/pbs/` — the site's theme; most changes happen here.
- Our must-use plugins: `eos-deactivate-plugins.php`, `frl-mu-plugin.php`,
  `index-wp-mysql-for-speed-update-filter.php`, `kinsta-manual-cache.php`, `zz-cache-flush-logger.php`.
- `wp-content/maintenance/` — the maintenance page and its assets.

## What must never be committed

`wp-config.php` (credentials live on the server only) · `wp-content/uploads/`, `cache/`, `*.log` ·
WordPress core · third-party plugins and themes · Kinsta's `mu-plugins/kinsta-*` and `object-cache.php` ·
`.vscode/sftp.json` (SFTP password).

The `fralenuvole` plugin sits under `wp-content/plugins/` but has its own repository
(`github.com/fralenuvoleart/fralenuvole`). **Do not edit plugin code in this tree.**

## How a change reaches the site

Manual SFTP upload (`.vscode/sftp.json`, `remotePath: /public_html`, `uploadOnSave: false`). A PHP change
is not live until the file is uploaded **and** the Kinsta cache is cleared — MCP `kinsta` →
`edge-cache_clear`, or the `kinsta-manual-cache` mu-plugin for a targeted purge. Verify against the live
URL rather than assuming.

## Invariants

- A WordPress core update must not add tracked files to the repository.
- Credentials never enter the repository — this was violated once (SFTP password) and fixed on
  2026-11-05.
