# Operational Changelog — pbservices.ge

> **Cold archive (append-only, newest first).** Never loaded in full during a run — grep when a finding touches a past change or deploy date. Active operational context lives in [`pbservices.ge.md`](pbservices.ge.md).

---

### 2026-12-14 — Meta Ads Launch (Facebook / Instagram Conversion Campaigns)
- Launched Meta Ads conversion campaigns pointing primarily to `/services/bank-account-georgia/` and `/services/company-registration-georgia/`, increasing mobile in-app browser traffic.
- Note for RUM history: Meta's headless ad-review crawler (`AS32934`) spiked raw US LCP on `11` and `14 Dec` before `AS32934` IPv4 ranges were added to `website-analysis/config/datacenter_cidrs.json` on `2026-12-22`.

---

### 2026-12-10 — International Edge Cache Warmer Phase 1 (`CheckHost`, 6 Paths)
- Rolled out Phase 1 of regional edge warming via `check-host.net` (`CheckHost` UA, ~15–16 nodes) on 6 paths (`/`, `/about/`, `/contact/`, `/ru/`, `/ru/kontakty/`, `/ru/blog/proizvodstvennyj-kalendar-gruzii/`).
- **Audit finding (2026-12-22):** Kinsta origin logs (`2026-12-20`) recorded 17–18 origin hits/day per node IP on `/` (<30 min apart), and non-Meta US TTFB on the 6 paths did not improve (`0.40 s` pre-launch → `0.77 s` in 10–14 Dec → `1.06 s` in 15–17 Dec). Expansion to Phase 2 (21–27 paths) paused pending developer check of `cf-cache-status` / `ki-cf-cache-status` headers.

---

### 2026-11-27 — Major Cumulative Performance, Script & SEO Update (Francesco, self)

**Action category: Performance, third-party scripts, database hygiene, SEO/URLs, cache purge**
1. Deployed all pending performance fixes from the task backlog.
2. Removed duplicate Greenshift inline styles across **128 posts** in the WordPress database.
3. Added **2 safety nets in `fralenuvole`** plugin to prevent future Greenshift style duplications.
4. Enabled Greenshift setting to merge block CSS into the top of the page.
5. Cleaned corrupted serialized values in the WordPress database caused by Greenshift updates (previously scrambled page styles and oversized icons).
6. Optimised third-party scripts: **removed Microsoft Clarity** and switched **Yandex Metrica to the lightweight version** (Clarity and Yandex were the two largest script offenders).
7. Updated **26 EN posts** for YMYL quality and fixed misspelled URLs.
8. Cleaned up duplicate posts for cannibalization risk and added corresponding **301 redirects**.
9. Updated internal links in **9 EN articles** to point directly to their final URLs.
10. Fixed **12 links in RU articles** that were pointing to EN pages instead of RU pages.
11. Flushed Autoptimize and Kinsta caches and launched the Sevalla cache warmer (expect temporary slower loads on 27 Nov during warmup).

**Measured post-deploy results (homepage):**
- HTML size **-32%**: 712 KB (85 KB gz) → **482 KB (62 KB gz)**
- Asset files **-30%**: 91 files → **71 files**
- INP **-90%**: 200 ms → **32 ms**

**Pipeline follow-up noted:** Add a multi-region edge warmer pulling the top 20–30 URLs after each purge (current Sevalla warmer warms origin/server cache only, not Cloudflare edge PoPs).

---

### 2026-11-10 — Probe User-Agent Whitelisted (Francesco, self)
- Added `Kinsta-Log-Analyzer-Probe/1.0 (+internal verification; not organic traffic)` to MyKinsta → Tools → Bot Protection → Exceptions so baseline probes return `200` with `x-kinsta-cache: HIT` instead of `403` + `__cf_bm`.

---

### 2026-11-08 — Server Cache TTL back to 7 Days (Francesco, self)
- Edge/server cache TTL set to **7 days** (`s-maxage=604800`) again (supersedes the 2026-07-23 revert to 24h).

---

### 2026-07-23 — Server Cache TTL Test: 24h → 7 Days — CONCLUDED (Francesco, self)
- Tested 7-day TTL (604,800 s) from 2026-07-17 to 2026-07-23. No observable HIT/MISS/origin-load difference; reverted to 24h (later superseded on 2026-11-08).

---

### 2026-07-16 — Full Denied IPs Audit & Redirects Snapshot (Francesco, self)
- 18 Denied IPs audited via Kinsta API (including GCP crawlers `34.185.133.109`, `34.179.198.189` added 2026-07-15 and Azure scanner `40.83.78.94` added 2026-07-16).
- 121 MyKinsta redirect rules exported (`references/redirects-pbservices.ge.csv`), no loops; added trailing-slash 301s for `/ru/uslugi/lichnyj-schet-v-gruzinskom-banke` and `/services/hr-outsourcing-georgia`.

---

### 2026-07-13 — DNS Moved to Kinsta DNS (Adrian, Kinsta Support)
- Moved `pbservices.ge` DNS from personal Cloudflare to Kinsta DNS; personal Cloudflare bypassed entirely.

---

### 2026-07-10 — Nginx Security Rules (Uros, Kinsta Support)
- File blocks: `/wp-admin/install.php` (plus default `/xmlrpc.php`).
- URI keyword blocks: `yinlang388`, `388ym.com` (POST body inspection not available at Nginx level).
- SQLi query-string blocks: `UPDATEXML`, `EXTRACTVALUE`, `GTID_SUBSET`, `UNION SELECT`, `ANALYSE(`, `/**/` (does not URL-decode).
- Rate limits: `admin-ajax.php` (logged-out) 60 req/min, `?s=` 20 req/min per IP, `wp-login.php` default 6 req/min, `ChatGPT-User` 30 req/min (`burst=20 nodelay`).

---

### 2026-07-08 — TLS Minimum Version Test (Vladimir, Kinsta Support)
- Tested TLS 1.2 → reverted to 1.3; `ERR_HTTP2_PROTOCOL_ERROR` root cause was client-side RAV Endpoint Protection.

---

### 2026-07-05 — WP REST Cache Plugin Deactivated (Francesco, self)
- Deactivated WP REST Cache to eliminate interference with form submissions and REST endpoints.

---

### 2026-07-03 — Schema & Structured Data for WP Flagged (Chris/Ljiljana, Kinsta Support)
- Plugin generating PHP 8.5 deprecation warnings on every page load.

---

### 2026-07-01 — Cron Interval (Ghassen, Kinsta Support)
- Server cron interval changed from 15 minutes to **5 minutes** for live and staging.

---

### 2026-06-30 — Easy Optimizer Replaced with Autoptimize (Francesco, self)
- Uninstalled Easy Optimizer (aggressive preloader saturating PHP workers after cache clears) and replaced with Autoptimize (CSS/JS minification only, no caching).

---

### 2026-06-27 — 404 Caching Disabled, O2O Disabled, Force-Cache Rules Added (Kinsta Support)
- Disabled 404 caching (was 15 min) to stop amplifying intermittent Polylang 404s.
- Disabled Cloudflare O2O double-caching (switched to DNS-only A records before full Kinsta DNS move on Jul 13).
- Added force-cache rules stripping `?eopreload`, UTM params, `?yclid`, `?gclid`, `?fbclid`, `?etext` from cache keys.

---

### 2026-06-19 to 2026-06-21 — DNS, SSL & Redirect Cleanup (Kinsta Support)
- Removed redundant Force HTTPS / www redirects, fixed Cloudflare zone clash, reset Bot Protection to default, added initial `?yclid=` force-cache rule.
