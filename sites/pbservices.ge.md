# Operational Knowledge — pbservices.ge

> **Hot operational memory (hard cap ≤ 80 lines).** Loaded every run in Step 2.
> - Machine-read facts (IPs, PHP threads, cache TTL, page types, `probe_urls`, beacon settings) live **only** in `.agents/skills/website-analysis/config/sites/pbservices.ge.json`.
> - Historical deploys and Kinsta support actions live in [`pbservices.ge-log.md`](pbservices.ge-log.md) (grep on demand, never load in full).
> - **Update rule:** Propose 1-line additions at the end of a run; persist only after owner confirmation. Supersede in place; move retired entries to `pbservices.ge-log.md`.

## Business & Audience Context
- **Locations:** Business owner in Tbilisi, Georgia (`UTC+4`); site admin in Manila, Philippines (`UTC+8`). Convert UTC hour buckets to both when judging traffic spikes.
- **Primary market:** Georgia (financial, residency, and banking services for foreigners relocating to Georgia).
- **RU & ZH traffic is legitimate:** Russian- and Chinese-speaking nationals are core target segments. Never treat RU/ZH traffic as suspicious unless the specific URL or payload is spam/injection.
- **Geo-IP sanity check:** When a top visitor country does not match Georgia/target markets, cross-check the ASN/org before calling it human traffic (US/EU hosting ASNs indicate proxies, CDNs, or scrapers).
- **Meta Ads launch (2026-12-14):** Facebook/Instagram conversion campaigns, driving higher mobile in-app browser traffic.

## Active Deploy & Baseline Notes
- **Third-party scripts (verified 2026-11-27):** Microsoft Clarity is **removed**; Yandex Metrica runs the **lightweight version**. Do not attribute slowness or INP issues to Clarity — if Clarity still appears in RUM/JS errors, flag it as stale cached HTML or a leftover tag.
- **Frontend baseline (verified 2026-11-27):** Greenshift CSS merged to top, duplicate inline styles removed across 128 posts (+ 2 `fralenuvole` guards), and corrupted Greenshift serialized DB values cleaned. Measured post-deploy homepage: HTML **482 KB** (62 KB gz, -32%), **71 assets** (-30%), INP **32 ms** (-90% vs. 200 ms).

## Active Infrastructure & Lessons Learned
- **Cache warming status (updated 2026-12-22):** `SevallaCacheWarmer/1.0` warms Kinsta origin cache site-wide. Phase 1 of an international `CheckHost` edge warmer (6 paths: `/`, `/about/`, `/contact/`, `/ru/`, `/ru/kontakty/`, `/ru/blog/proizvodstvennyj-kalendar-gruzii/` across ~15–16 country nodes) has run since **2026-12-10**, but origin logs show repeat origin hits every ~30–60 min from the same nodes and no US TTFB gain on those 6 paths — edge-cache stickiness is unconfirmed pending `cf-cache-status` header verification before expanding to Phase 2 (21–27 paths).
- **Probe User-Agent exception (verified 2026-11-10):** `Kinsta-Log-Analyzer-Probe/1.0` is whitelisted in MyKinsta → Bot Protection → Exceptions. If baseline probes suddenly return `403` + `__cf_bm`, check the exception before assuming an outage and fall back to the cache-perf log.
- **7-day server cache TTL (verified 2026-11-08):** Live server cache TTL is 7 days (`s-maxage=604800`). Earlier 24h vs. 7d test (Jul 2026) showed no measurable HIT/load difference; do not re-recommend changing TTL as a primary fix.
- **Nginx SQLi/spam rules (verified 2026-07-10):** Nginx URI/query-string rules do not URL-decode query strings or inspect POST bodies. Only recommend new 403 rules for a genuinely new URL pattern.
