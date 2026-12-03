---
id: "b68103b6-d414-4abd-8e29-43c709448a7c"
title: "pbservices.ge lead investigation — 15 Nov second correction: Yandex-ads-led recent decline, not organic"
description: "Supersedes f26db2d0's \"organic-led decline\" verdict: the recent 6-week lead drop is Yandex ads, verified across Monday, GA4, Google Ads and Yandex exports; organic is the 8-month trend, not the recent driver."
status: "active"
created_at: "2026-11-15T07:38:50.395Z"
updated_at: "2026-11-15T07:38:50.395Z"
content_hash: "ba2aa24cdb6315d6eafecff9695d7ad69b58dcec81fb803bf7059fef3a9d7c37"
source_paths:
  - "~/code/knowledge/projects/pbservices/lead-investigation/dsh-comparison.md"
session_ids:
  - "09e5b69e-91a2-43a1-bd86-bc6cf10aeecc"
memory_body_ids:
  []
---

# pbservices.ge lead investigation — second correction (15 Nov 2026)

Refines the verdict in `f26db2d0-a550-4639-96e5-549aad5625b2` (whose "organic-led decline"
conclusion was itself the first rebuttal over `8c52265c-76fa-4175-b0bd-a5a4867f72c0`). The owner pushed
back again, and the re-run showed: **for the recent 6-week decline the cause is Yandex ads, not organic.**
"Organic-led" describes the 8-month *baseline* trend, not the recent drop from the ad-boosted peak.

The two framings differ only by window — they do not conflict in data:
- **BASE → NOW** (13.6 → 14.4 weekday leads, +6%): versus the historical baseline the form is slightly
  *up*; the biggest baseline decliner is Google organic (5.2 → 3.5, −33%).
- **HIGH → NOW** (19.5 → 14.4, −5.1/weekday): the recent drop after the Aug–Oct advertising surge ended
  is **Yandex ads**, not organic.

Updated artifact: `~/code/knowledge/projects/pbservices/lead-investigation/dsh-comparison.md`.

## Decomposition of the recent −5.1/weekday (HIGH 19.5 → NOW 14.4)

| Channel | HIGH → NOW | Share of decline |
|---|---|---|
| Yandex ads | −1.4 | 28% |
| Google Ads | −1.1 | 22% |
| Direct | −0.9 | 18% |
| Google organic | −0.5 | 10% |
| none / yandex organic / AI / other | −1.3 | 25% |

Paid ads (Yandex + Google) = **−2.5, about half the recent decline**. Organic is only −0.5.

## Cross-source verification (independent of Monday)

- **Yandex xlsx exports:** conversions **4.24 → 3.35/day (−21%)**, clicks 104 → 80.9/day (−22%). The main
  search campaign "Бизнес Гид в Грузии" (`118290239`) dropped **1.79 → 1.06 conv/day (−41%)**.
- **GA4 `FRL_submit_conversions` by source:** yandex/cpc −0.63/day (largest source decline),
  direct −0.53/day, google/organic only −0.31/day, and google/cpc actually **+0.58/day**.
- **Google Ads (conversions/day):** flat — 7.57 → 8.0/day. The only Google decline is the
  **"Georgia RU" campaign: 13.8 → 4.9 clicks/day (−65%)**, offset by other campaigns.

## The "Russia" question, corrected again

The recent decline is concentrated in **Russian-language leads** (−3.0 of the −5.1 = 59%), driven by
**paid RU ads**, not the Russia throttle:
- Yandex ads → RU speakers: −1.1/weekday
- Google "Georgia RU" campaign: −1.0/weekday (−65% clicks)
- Google organic → RU: **+0.2/weekday** (up)

So "Russia" is the main declining segment, but as **Russian-language paid ads (Yandex + Google RU)**,
not visitors physically in Russia. Keep the Monday `Language` field (RU-language lead) distinct from the
beacon `country` field (visitor in Russia).

## The 6 historical anomaly days are a mix, not Russia-specific

Versus each day's weekday norm, Russian falls more on 2 days (24 Apr −3.2, 8 May −3.2), English falls
more on 3 (9 Jun −4.3, 24 Jul −3.2, 10 Aug −5.4), one equal (6 Nov −2.2). They do not cleanly point to
Russia — but the *recent* low days do align with the paid-RU-ads decline.

## Fix priority (revised)

1. **Restore/rebalance the Yandex campaigns** and the **Google "Georgia RU" campaign** — the main recent loss.
2. **Russia throttle** (~60% of in-Russia visitors never finish the load) — real but secondary to the trend.
3. **Form** — the 43/92 typed-and-left is still open (needs Clarity recordings), not server-side.
4. **Bot traffic** — inflates the "slow Western desktop" metric; filter in GA4.
