---
id: "14bd90aa-b71d-4a7b-86a2-d4abd3a937b7"
title: "pbservices.ge — GA4 \"AI Assistant\" channel vs the GSC generative-AI impressions report (window 9 Aug – 8 Nov 2026)"
description: "Evidence-backed finding that GA4's native AI Assistant channel group converts ~19.5% (mostly ChatGPT) on pbservices.ge, why it cannot be joined to the GSC generative-AI impressions report, and what each dataset can and cannot answer."
status: "active"
created_at: "2026-11-10T10:14:08.284Z"
updated_at: "2026-11-10T10:14:08.284Z"
content_hash: "d692e8b93bbf8ade240e110c3ff6246383c7c07558b5a9a824739cbd9faf9079"
source_paths:
  []
session_ids:
  - "195c5088-5e73-4709-af23-cc19b6de2de6"
memory_body_ids:
  []
---

# GA4 AI Assistant channel vs the GSC generative-AI report (pbservices.ge)

Checked 10 Nov 2026. Gauges two datasets that look like one funnel but are not. GA4 property
`353738640` ("PB services - GA4", read-only), timezone Asia/Tbilisi, window **9 Aug – 8 Nov 2026**
(the export window chosen to match the GSC AI export). Search Console property `https://pbservices.ge/`.

Context: the GSC UI's **Generative AI features (Beta)** report had just been exported to CSV and written
into a Google Sheet. Google Ads/GA4 API facts, the 403 service-account trap and the workbook layout live
in `00483286-2497-4302-8cef-e08b9b442dfd` (GSC generative-AI report, no API surface). This record adds
the GA4 side and the join that must **not** be made.

## 1. GA4 already has the channel — no custom definition needed

`sessionDefaultChannelGroup` on the property contains a native **AI Assistant** value. Same 3-month
window, sessions / key events / key-event rate:

| Channel | Sessions | Key events | Rate |
|---|---|---|---|
| **AI Assistant** | **632** | **137** | **19.5%** |
| Paid Search | 17,833 | 1,386 | 6.9% |
| Referral | 689 | 55 | 4.9% |
| Organic Search | 21,562 | 634 | 2.5% |
| Direct | 13,003 | 367 | 2.4% |
| Organic Social | 348 | 19 | 4.6% |
| Cross-network | 82 | 26 | 25.6% |
| Unassigned | 147 | 11 | 6.1% |

Highest rate of any channel with meaningful volume — roughly 8× organic. (Cross-network shows a higher
percentage on 82 sessions only; not comparable volume.)

## 2. Composition: it is almost entirely ChatGPT

`sessionSource` within the channel:

| Source | Sessions | Key events | Rate |
|---|---|---|---|
| chatgpt.com | 487 | 130 | 24.0% |
| gemini.google.com | 109 | 7 | 5.5% |
| claude.ai | 30 | 0 | 0% |
| perplexity.ai | 4 | 0 | 0% |
| gemini | 2 | 0 | 0% |

The channel number is a ChatGPT number; Gemini traffic arrives but does not convert.

## 3. 137 key events are not 137 leads

Event breakdown in the channel: `FRL_click_cta_top_whatsapp` 55, `..._telegram` 33 (88 chat clicks),
`FRL_submit_popup` 23, `FRL_submit_service` 17, `FRL_submit_contact_page` 6, `FRL_submit_calendly` 3
(49 form submissions). Quote the split, not the headline rate, when comparing to form-lead channels.

## 4. Landing pages are commercial, not editorial

Homepage 229 sessions at 34.1%, then `/contact/` (20), `/services/individual-entrepreneur-georgia/`
(19), `/services/bank-account-georgia/` (16). This is the **opposite** of the GSC AI report, whose top
pages are `/blog/cost-of-living-in-georgia-prices/` and four `/ru/` blog posts — assistants send people
who already know what they want; AI surfaces display informational pages.

Data-quality hole: **147 of 632 AI sessions (23%) have no landing page recorded**, and only 2 of those
converted. Page mix is partly unknown and the channel rate is understated by it.

## 5. Do not divide 131,777 by 632

The two datasets count different things and cannot be joined:

- **GSC generative-AI report** counts *appearances* in Google's own AI surfaces — 131,777 impressions
  over 9 Aug – 8 Nov (44,620 in the 11 Oct – 7 Nov 28-day window, 10.0% of the 447,728 web impressions
  for the same 28 days). Impressions only: the export's every tab carries one metric column and its
  `Filters` tab reads `Search type = Web (text-based)`, `Date = Last 3 months`. No clicks, CTR,
  positions or queries — so it cannot be joined to any conversion work.
- **GA4 AI Assistant** counts *arrivals* from assistant sites (ChatGPT, Gemini, Claude, Perplexity). A
  click out of a Google AI Overview does not land in this channel — it arrives as ordinary organic and
  is indistinguishable from a normal search click.

So a click-through rate "derived" from the pair is meaningless. Also unresolved: whether GSC AI
impressions are additive to or a subset of the web total (Google's help page returned truncated
content), so treat the 10% share as indicative.

Internal consistency check that validates the transcription: the 92-row daily series sums to 131,777,
matching device totals exactly (mobile 68,366 + desktop 61,996 + tablet 1,415). Countries: Georgia
51,316 (38.9%), Russia 16,188 (12.3%), US 7,084 (5.4%), India 4,956 (3.8%).

## 6. Reusable reading of the two

- GSC AI report answers **where you appear** in Google AI surfaces; no earning signal exists in it.
- GA4 AI Assistant answers **what assistant traffic earns**; it cannot tell you which Google AI
  appearance produced a visit.
- The strategic point that survived both datasets: visibility gains are worthless while 98 of 116 band
  pages convert nothing — the capture problem, not the exposure problem, is the constraint.
