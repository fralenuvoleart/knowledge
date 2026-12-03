---
id: "27cad655-9c89-4eb7-b57d-186b12d6b8f4"
title: "pbservices.ge — replacing the staging host in live content: verified footprint and WP-CLI procedure (Nov 2026)"
description: "Execution handoff for swapping stg-pbservicesge-staging.kinsta.cloud → pbservices.ge in the live WordPress DB: verified dry-run footprint per table, why wp search-replace beats Better Search Replace and raw SQL here, the exact commands with the two excluded tables and their reasons, row-vs-occurrence counting, and the post-replace cache purge and verification check. Supersedes the Better Search Replace plan."
status: "active"
created_at: "2026-11-10T11:44:54.127Z"
updated_at: "2026-11-10T11:44:54.127Z"
content_hash: "bebce9f4834f9f2c8b124d41fcc2c6953130893c82b2dc7918ca2b01e116661a"
source_paths:
  - "~/code/pbservices"
session_ids:
  - "46d8bb30-adfc-4595-8683-6d3b1702647d"
memory_body_ids:
  []
---

# Task

Swap `stg-pbservicesge-staging.kinsta.cloud` → `pbservices.ge` everywhere it is baked into the live
`pbservices.ge` database. The inventory of affected pages, block and images lives in
`59383cc7-70a0-4dae-b5d3-047a37aabb2a` — this document records the verified footprint, the tool
choice, and the procedure. It supersedes that document's Better Search Replace plan.

Related: `7d511691-c5b1-4600-8a6f-535c34178fa7` establishes that the *other* host in the logs,
`pbservicesge.kinsta.cloud`, is Live's own Kinsta fallback domain and appears nowhere in the DB, so
it is not part of this job.

# Verified dry-run footprint

`wp search-replace '<staging host>' 'pbservices.ge' --all-tables-with-prefix --skip-columns=guid
--dry-run --report-changed-only`, run as `pbservicesge@pza-pbservicesge-live-prod:~/public`:

| Table | Column | Rows | Type |
|---|---|---|---|
| wp_posts | post_content | 12 | SQL |
| wp_postmeta | meta_value | 5 | PHP |
| wp_mail_queue | message | 1 | PHP |
| wp_wsf_submit_meta | meta_value | 1 | PHP |
| wp_options | option_value | 1 | PHP |

The 12 / 5 figures matched an independent `LIKE '%stg-pbservicesge-staging.kinsta.cloud%'` probe.
Row sizes at the time: `wp_postmeta` 14,346 rows / 16.1 MB, `wp_posts` 1,572 / 28.0 MB,
`wp_options` 815 / 2.5 MB, `wp_usermeta` 544, `wp_termmeta` 47. WP-CLI 2.12.0.

"Replacements" counts **rows changed, not occurrences** — the 12 posts hold 59 occurrences between
them.

# Tool choice

**`wp search-replace` (CLI).** Serialization-aware, one process, one pass, prints every changed row.

- Better Search Replace plugin: same engine, but it drives admin-ajax in chunks, bootstraps WordPress
  many times and needs a browser. No benefit at ~17k rows.
- Raw SQL `UPDATE … REPLACE()`: fastest and the one that corrupts data. It does not understand
  serialized values, and the Greenshift `_gspb_post_css` rows are exactly that.

No performance work is needed: the job is a scan of ~17k rows and ~70 row updates on InnoDB, so
seconds and row locks only. No maintenance window.

# Commands

```
cd ~/public

# 1. dry run
wp search-replace 'stg-pbservicesge-staging.kinsta.cloud' 'pbservices.ge' \
  --all-tables-with-prefix \
  --skip-tables=wp_options,wp_wsf_submit_meta \
  --skip-columns=guid \
  --dry-run --report-changed-only

# 2. real run — same line, drop --dry-run
```

Expected result after the exclusions: three rows — 12 posts, 5 postmeta, 1 mail queue.

# Two exclusions, with reasons

- `wp_wsf_submit_meta` — the single row is a stored form answer (submission 385, field 240) whose
  value is literally the staging hostname. It is a record of what a visitor submitted, not site
  content; rewriting it falsifies data and changes nothing on the site.
- `wp_options` — the only matching row is Better Search Replace's own `bsr_data` setting, still
  holding search `stg-pbservicesge-staging.kinsta.cloud` → replace `pbservices.ge` with `dry_run`
  off. Replacing it would leave a pointless `pbservices.ge → pbservices.ge` rule.

`wp_mail_queue` (1 of 255 queued mails) is cosmetic; add it to the skip list to leave it alone.

`--skip-columns=guid` because GUIDs are permanent identifiers and are never rewritten.

SQL vs PHP in the Type column is normal: WP-CLI uses SQL `REPLACE()` on rows with no serialized data
and PHP on rows that have some, decided per row.

# After the replace

The update is instant; the stale caches are not:

1. `wp cache flush` (Redis object cache)
2. Purge the Kinsta edge cache (MyKinsta / `edge-cache_clear`)
3. Verify from the server itself:
   `curl -s -H "Host: pbservices.ge" http://127.0.0.1/services/bank-account-georgia/ | grep -c stg-`
   must return `0`

All 11 referenced images were confirmed present on live at the same `wp-content/uploads/...` paths,
so swapping only the host does not break any image. Take a MyKinsta backup before the real run,
then check the same URL on three pages.

# Open points

- The replace had not been executed at the time of writing; the user was validating the dry-run
  output and had not yet given the go-ahead.
- Pages whose staging URL lives only in Greenshift inline CSS are covered by the `wp_postmeta` line,
  but any future content-only find-and-replace would miss them.
