---
id: "8b385758-9ba8-4ef2-a0fa-1a9b1b4abe4c"
title: "Fralenuvole — rewriter routing invariant suite (64 assertions from a live fixture), staging smoke validation and the Cloudflare block on live (Nov 2026)"
description: "Fifth invariant test file characterising the rewriter's routing contract from the live plugin config (4 languages, service/taxonomy base removal, catch-all exclusions, CPT inertness), the per-language catch-all gap it exposed, the 11-URL staging smoke pass, and why GitHub CI stays out of scope."
status: "active"
created_at: "2026-11-10T09:31:55.924Z"
updated_at: "2026-11-10T09:31:55.924Z"
content_hash: "045249ece5d549acb3c0d89e12c7649ee35a09ff14c1e662f85443e8b107f895"
source_paths:
  - "wp-content/plugins/fralenuvole/tests/invariants/rewriter-routing-test.php"
  - "wp-content/plugins/fralenuvole/tests/invariants/fixtures/live-rewriter.php"
  - "wp-content/plugins/fralenuvole/tests/invariants/lib/wp-stub.php"
  - "wp-content/plugins/fralenuvole/tests/invariants/lib/class-test-single-feature.php"
  - "wp-content/plugins/fralenuvole/tests/invariants/lib/class-test-tax-feature.php"
  - "wp-content/plugins/fralenuvole/tests/invariants/README.md"
  - "wp-content/plugins/fralenuvole/tests/smoke-urls.sh"
  - "wp-content/plugins/fralenuvole/tests/smoke-urls.txt"
  - "wp-content/plugins/fralenuvole/includes/constants.php"
session_ids:
  - "e4b63dfa-d7bb-45e6-9708-de5b92138977"
memory_body_ids:
  []
---

# Fralenuvole — rewriter routing coverage, smoke validation, Cloudflare

Extension of `ad242a50-eadd-44d3-bfb6-fc3032e366d6` (that document owns the harness design: plain PHP,
stubbed WordPress, one process per test file, pre-commit hook). This round adds the **routing** test
that was missing there and validates the result against a real site. Paths are relative to the plugin
root `~/code/pbservices/wp-content/plugins/fralenuvole/`. Nothing committed; `tests/invariants/`,
`tests/smoke-urls.sh`, `tests/smoke-urls.example.txt`, `tests/smoke-urls.txt` are untracked.

## Why a live fixture

Routing assertions are only meaningful against the *configured* permalink shapes, so the fixture
`tests/invariants/fixtures/live-rewriter.php` was written from the live plugin configuration rather than
invented. Recorded configuration (from `includes/constants.php` and read-only site inspection):

- languages **en / ru / ar / zh**, `en` hidden (no `en/` prefix in URLs); Polylang owns URLs;
- permalink structure `/blog/%postname%/` — static post base `blog`, posts page `/blog/`;
- category base removal enabled (base-removed category URLs are handled by the plugin feature);
- CPT `service` base translations: `en/services`, `ru/uslugi`, `ar/offers` — **no `zh` mapping**, so zh
  service URLs stay with core/Polylang;
- comments disabled → no single-CPT feed rule is generated;
- `frl_rewriter_remove_cpt_base` and `frl_rewriter_remove_tax_base` set, but CPT base removal is
  **inert on this site**: `flag`/`jurisdiction` are configured but not registered post types, so the
  feature disables itself. That "disabled feature must claim nothing" path is now asserted instead of
  assumed.

## The gap the test found immediately

First run: **56 passed, 4 failed** — the catch-all exclusion list contained the bare post base `blog`
but not the per-language forms, so `en/blog`, `ru/blog`, `ar/blog`, `zh/blog` were being swallowed by
the catch-all. Fixed in the exclusion construction, then assertion-by-assertion green. This is the
argument for the suite: a hand-checked URL list would not have hit those four.

## What the 64 assertions cover

- Rule order: embed first, comment-page second, generic single rule last and it carries the page/N guard.
- `/feed/` with comments off falls through to a plain 404 slug; comment pagination and embeds resolve.
- Per-language resolution of the `service` CPT (en/ru/ar carry the right `lang`); zh deliberately left to
  core; archive pagination is not swallowed by the single rule.
- No explicit taxonomy rule shadows `/blog/<post>/`; `/blog/` itself and posts under it are not hijacked.
- Catch-all exclusions: language roots (`en$ ru$ ar$ zh$`), `blog` **and every per-language `blog`**,
  every CPT base, every taxonomy base, `wp-admin`.
- Base-removed category resolution en + ru, paginated, with the post-name var dropped; unknown slug left
  for WordPress to 404; a request that already has a post type untouched.
- CPT base removal inert when `flag`/`jurisdiction` are not registered: no rules generated, no URL claimed.
- Team-member vs child page under `/about/`: hierarchy rebuilt, `team-member` var removed, 404 flag removed.

Totals after the round: **5 files / 117 assertions**, all green; `run.php` exits 0.

## Gates

`php -l` 179 files exit 0; PHPStan `[OK] No errors`; PHPCS 0 issues. PHPCS initially failed the new file
with `Generic.Files.OneObjectStructurePerFile` (two classes in one file) plus two
`NoReservedKeywordParameterNames` warnings on `$parent`; resolved by moving the two helper classes to
`tests/invariants/lib/class-test-single-feature.php` and `lib/class-test-tax-feature.php` and renaming
the parameter. `tests/invariants/README.md` was updated to describe the new file.

## Staging smoke check (what "works" looks like)

`tests/smoke-urls.sh` against `https://stg-pbservicesge-staging.kinsta.cloud/` with 11 URLs: 4 language
homepages, `/blog/`, two base-removed category archives, one post, two `service` singles (en base and ru
translated base), one team member. All 200, self-canonical, 0 redirects, 16 hreflang links, no leftover
`{{...}}` delimiters. Staging runs **5.8.8**, i.e. an older copy — one live post 404'd there until the
smoke list was switched to a post that exists on staging. Keep `tests/smoke-urls.txt` site-specific and
untracked; `smoke-urls.example.txt` is the template.

## Live site is not reachable from this machine

`pbservices.ge` returned **403** to curl. Headers show Cloudflare Bot Management (`server: cloudflare`,
`cf-ray`, `__cf_bm` cookie), and spoofing a Chrome user agent from the same machine still got 403 — the
score is not user-agent based. Conclusion: a UA whitelist is the wrong fix. Options, best first:

1. Cloudflare WAF custom rule `ip.src eq <public IP>` → *Skip* → Bot Fight Mode / Security Level / Managed Challenge.
2. Cloudflare Access service token (`CF-Access-Client-Id` / `CF-Access-Client-Secret`) plus a matching skip rule — no IP dependence.
3. Run the smoke from the Kinsta server against localhost.
4. Use staging (works today).

## Deliberate non-decision: no GitHub Actions

Asked whether the tests should move to GitHub; recommendation kept them local. The suite is
dependency-free and finishes in under a second, so the pre-commit hook gives feedback before the commit
exists; anything beyond the stubs needs MySQL plus the WordPress test library, which CI would have to
build for no extra signal; deploys are `git reset --hard` on the docroot, so CI would not gate them
unless a deploy gate were wired too. GitHub only pays off with multiple contributors reviewing PRs. If
more is wanted later, add a `pre-push` running PHPStan + PHPCS rather than a remote CI.
