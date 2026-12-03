---
id: "7d511691-c5b1-4600-8a6f-535c34178fa7"
title: "pbservicesge.kinsta.cloud in the live access log — live's own Kinsta domain, not a staging leak (Nov 2026)"
description: "Diagnosis that pbservicesge.kinsta.cloud is Live's own Kinsta fallback domain (not a staging leak), with host/Googlebot counts from the 7–10 Nov 2026 access log, code checks against FRL_ENV_MAP, what could not be verified, and the proposed non-canonical-host 301."
status: "active"
created_at: "2026-11-10T11:08:11.155Z"
updated_at: "2026-11-10T11:08:11.155Z"
content_hash: "a9cb600ac0094b62cd6fe2acc92814ed5c98e3bd1123ba60f6eb90eaf7f95170"
source_paths:
  - "config/environment/config-environment.php"
  - "includes/helpers/functions-access-control.php"
session_ids:
  - "ef9ead4c-015d-4579-b974-29fafb74d8ad"
memory_body_ids:
  []
---

# Question

`pbservicesge.kinsta.cloud` shows up in the pbservices.ge access log, including Googlebot hits on
`/robots.txt` and `/services/bank-account-georgia/`. Is staging leaking into production?

**Answer: no.** It is the Live environment's own permanent Kinsta fallback address, served by the same
install as `pbservices.ge`. Nothing from staging (which lives on
`stg-pbservicesge-staging.kinsta.cloud`) is involved.

# Evidence

Kinsta tools (`sites_get`, `environments_list`) show site `d764a7a4-6dab-4b52-bc7a-9e6772c34fe2` with
two environments: **Live** — domains `pbservices.ge` *and* `pbservicesge.kinsta.cloud`, plus a
`mysqleditor-pbservicesge.kinsta.cloud` helper host — and **Staging** —
`stg-pbservicesge-staging.kinsta.cloud`.

Live access log, last 20,000 lines (API ceiling; no pagination, no time-window filter),
07 Nov 14:25 → 10 Nov 11:04 UTC:

| Host (first log column) | Requests |
|---|---|
| `pbservices.ge` | 19,837 |
| `www.pbservices.ge` | 118 |
| `mysqleditor-pbservicesge.kinsta.cloud` | 24 |
| `pbservicesge.kinsta.cloud` | 21 |

Googlebot in that window: **485 crawls** — 474 `pbservices.ge`, 7 `www`, 4 on
`pbservicesge.kinsta.cloud`. Those 4 are two visits only (09 Nov 08:20, 10 Nov 10:21), each a
`robots.txt` fetch followed by one page, both `200`. Remaining hits on that host: a handful of real
browsers arriving through the Cloudflare challenge, and five `robots.txt` fetches from scanners on
DigitalOcean / AWS / GCP ranges. Nothing is blocked or damaged — 0.1 % of traffic.

Code checks: no redirect plugin installed; theme `pbs` and the `fralenuvole` plugin contain no host
redirect; `FRL_ENV_MAP` (`config/environment/config-environment.php`) lists `pbservices.ge`, the three
production domains and the three staging hosts — **not** `pbservicesge.kinsta.cloud`. So
`frl_is_valid_environment_host()` (`includes/helpers/functions-access-control.php`, ~L510–517) returns
false there and no environment-specific behaviour runs. Its `robots.txt` is stock WordPress (only
`/wp-admin/` disallowed) and advertises the `pbservices.ge` sitemaps, so the host answers 200 to
crawlers instead of redirecting.

# Not verified

- Whether Google actually indexed any `*.kinsta.cloud` URL, and what canonical those pages emit: the
  Kinsta/Cloudflare edge answers this machine with a "Just a moment…" 403 on both hosts, and the Search
  Console property covers only `https://pbservices.ge/`.
- Search Console did confirm `https://pbservices.ge/services/bank-account-georgia/` indexed,
  self-canonical, crawled 10 Nov ~03:19 UTC.

# Recommendation (offered, not applied — awaits owner approval)

One 301 rule: any request whose host is neither `pbservices.ge` nor `www.pbservices.ge` redirects to
`pbservices.ge`. Staging keeps its own hostname, so it stays untouched. Treat as a small change with a
pre/post sitemap + canonical check, not an emergency.

Relevant prior records: `82f1989d` (site facts: `/services/` is the English section, `/service/` are
legacy 301s), `de296628` (log-evidence register).
