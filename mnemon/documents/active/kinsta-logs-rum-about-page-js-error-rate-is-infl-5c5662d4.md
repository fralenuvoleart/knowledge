---
id: "5c5662d4-791c-4c36-b109-4e09f99ee966"
title: "kinsta-logs RUM — About-page JS-error rate is inflated by ResizeObserver (3 Dec 2026)"
description: "Why the 3 Dec 2026 pbservices.ge About-page \"5.2% JS error rate\" finding is inflated (visitor-vs-view counting, benign ResizeObserver classified as site error), per-page evidence, and the ruled-out broken-deploy hypothesis."
status: "active"
created_at: "2026-12-04T04:12:19.576Z"
updated_at: "2026-12-04T04:12:19.576Z"
content_hash: "5ed875c563bfe214fec4faa57df05b9cc394851486545e0876443f4f361c9c11"
source_paths:
  - ".agents/skills/kinsta-logs/scripts/rum.py"
  - ".agents/skills/kinsta-logs/scripts/rum_slices.py"
  - ".agents/skills/kinsta-logs/scripts/config/defaults.json"
session_ids:
  - "2fbaf2b4-d737-48e2-aee8-6ed67cd8625d"
memory_body_ids:
  []
---

# kinsta-logs RUM — JS-error rate inflation and a "looks critical" finding that is not

Investigation of the 3 Dec 2026 pbservices.ge performance report's About-page finding
("12 error views of 229, 5.2% error rate"). Related records: beacon schema/findings
`0c610373-6850-42b8-a197-f3d43f2bccfc`, `js_error` columns `5f33574e-c477-4316-a05b-71cd20b9b570`,
"(no message)" diagnosis `425655a9-2cf1-470f-b8fd-c45fc499db3d`.

## Verdict
**The 5.2% figure is a rate over a tiny base, and most of it is a benign browser warning.**
Over 27 Nov–3 Dec 2026, human visitors only: 229 About page views, **5 views with a real site error**,
plus 1 view with a failed resource load. Three of the six "error views" are
`ResizeObserver loop completed with undelivered notifications`, which breaks nothing visible.

## Per-page breakdown (human rows, 14,792 rows in window)
| Page | Views | Site-error views | What |
|---|---|---|---|
| `/about/luka-telia/`, `/about/nino-zanguri/`, `/about/inga-mikava/` | 1 each | 3 | ResizeObserver loop (benign) |
| `/ru/o-nas/komanda/` | 9 | 1 | no message (failed resource load) |
| `/about/team/` | 59 | 1 | `TypeError`, Chrome **91** (~4 years old) |
| `/ru/o-nas/` | 6 | 1 | `SyntaxError: Unexpected token ':'` / `'.'` in `navigation/view.min.js`, `search/view.min.js` |

## Two counting defects found
1. **Report wording.** `page_type_split.about` reports `error_visitors: 12` next to `views: 229`
   and a 5.2% rate; the 12 are error *visitors*, the views carrying an error are 6 (5 site + 1
   no_message). The report renders the visitor count as if it were views.
2. **Classification gap (site-wide).** `ResizeObserver` rows have no `error_source`, so
   `error_class()` in `rum.py` falls through to `"site"` and they count in the error rate. Site-wide
   the pipeline shows 65 error views / 1.4% with `site` = 140 events over 65 views — inflated by the
   same warning. `config/defaults.json` → `js_errors` has no benign class (classes tried in order:
   `no_message`, `cross_origin`, `extension`, `injected`, `third_party`, default `site`).
   Proposed fix: a new benign class matched on `^ResizeObserver loop` that is counted in `classes`
   but excluded from `error_views`/`error_rate` — a shared-config change, not applied.

## Ruled out (with evidence)
- **Broken deploy of the two modules:** both serve today from
  `/wp-includes/js/dist/script-modules/block-library/navigation/view.min.js` and `.../search/view.min.js`
  as 200 `application/javascript`, valid ES-module syntax; `/ru/o-nas/` ships its
  `type="importmap"` (`@wordpress/interactivity` → `script-modules/interactivity/index.min.js`) and
  both module tags correctly. A first check returned 404 only because the wrong path
  (`/wp-includes/blocks/...`) was constructed — always resolve the real path from the access log.
- **Cloudflare challenge / mass 403s on module files:** 90× 200, 2× 404 in the window.
- **Culprit signature:** `Unexpected token ':'` and `'.'` is HTML parsed as JavaScript — that one FI
  visitor on Chrome 157 over 3G received an HTML/404/challenge response in place of the script on
  2 Dec. Environmental, not reproducible.

## Method notes
- Hand-parsing beacon rows without the pipeline's `human` filter gave 6 error views vs the
  pipeline's 12; `rum.py` `summary()` drops bots and derives `error_views` only from `site`-class
  errors. Reproduce numbers through the pipeline functions, never a hand reader.
- The beacon header count and data width mismatch when `msg`/`src`/`line` are empty (they land under a
  `null` key) — read via the pipeline's beacon reader, not ad-hoc TSV splitting.
