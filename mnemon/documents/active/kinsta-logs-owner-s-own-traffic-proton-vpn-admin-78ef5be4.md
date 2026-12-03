---
id: "78ef5be4-20c8-433b-a041-a4651a05d6d1"
title: "kinsta-logs — owner's own traffic (Proton VPN, admin IPs) is a measurement, never a finding"
description: "Owner-confirmed rule for pbservices.ge log analysis: 146.70.231.4 (M247, Proton VPN) is Francesco's own browsing and lives in owner_ips; own traffic may appear in Key numbers and the appendix but never as the headline or a Top action. Also records the form-signal fix and the still-open finding #2 register flaw."
status: "active"
created_at: "2026-11-12T03:44:06.333Z"
updated_at: "2026-11-12T03:44:06.333Z"
content_hash: "4afe546aaa2aadb8a032e53855847d82bcebc3ac8474a075d777bd306b887237"
source_paths:
  - ".agents/skills/kinsta-logs/references/site-context.md"
  - "seo/config/sites/pbservices.ge.json"
  - "Documents/Reports/pbservices.ge/kinsta-logs/MD/report_pbservices.ge_live_202611112253_performance.md"
session_ids:
  - "9eed6956-ce61-4ab9-9573-8bee17f55bf1"
memory_body_ids:
  []
---

# kinsta-logs — own traffic is a measurement, not a finding (pbservices.ge, 12 Nov 2026)

Owner correction during the live run `report_pbservices.ge_live_202611112253` (window 11 Nov 2026,
~8,000 requests). Two decisions and one still-open gap. Related: `82f1989d` (earlier owner decisions,
canonical paths, admin IP), `f81e0d68` (pipeline defects).

## 1. The 22.3 s request was the owner, not a bot or a visitor

A single `GET /` at 08:37:58 UTC took 22.312 s, all but 1 ms inside PHP — the only request over 10 s in
the window, from `146.70.231.4`. It had been labelled `likely bot` (hosting network, one request, no
session) and escalated to P0 / Action 1 "Send Kinsta the stall timestamp".

**Owner confirmed 2026-11-12: that address is him browsing through Proton VPN**, not a stranger and not
an admin session. The same window's WP-CLI batch (08:25–10:46) was separate admin work and did not make
the request; whether the batch slowed the server underneath it is not settleable from the access log.

Recording, in the two places the pipeline reads:

- `seo/config/sites/pbservices.ge.json` → `owner_ips` (already holds `admin_ips`, server IPs).
- `.agents/skills/kinsta-logs/references/site-context.md` → per-site note, alongside the admin IPs and
  the Sevalla cache-warmer / server-IP entries.

Classification code unions `server_ips` and `owner_ips` when deciding that a row is the site itself;
the audience becomes `site`, so the row never becomes finding evidence.

**Proton rotates exits.** Confirm each new address with him before adding it; never treat the whole
M247 / AS9009 range as his. Admin addresses stay separate from `owner_ips`

## 2. Consequence for report structure

Tagging a row "yours" and then headlining it as a problem is a contradiction the reader sees
immediately. The rule now enforced:

- Own traffic may appear in **Key numbers and the appendix**, where a measurement belongs (the 22.3 s
  stays visible there).
- It never becomes the **headline**, a **signal**, a **candidate row**, or a **Top action**.
- The headline became the positively stated bound: "99 % of pages spent 1.24 s or less in PHP, and the
  only request over 10 s took 22.3 s, your own VPN visit during the maintenance batch."
- Remaining actions were the two real ones: answer missing files from nginx (29 files, 24.1 PHP s) and
  move the legacy `/service/` redirects to nginx (38 dead URLs, 20.4 PHP s).

## 3. Form signal: normal path ≠ evidence

The form signal counted *any* call to the config endpoint, so the owner's own 200s and admin 401s made
it fire. It now counts only a **refused** call (4xx/5xx); a 200 config fetch is the normal path. Owner
and test traffic (`admin_ips` in the site profile, plus `claudetest`-style parameters) is excluded from
every signal's evidence. Verified on four cases: test 200 → 0, admin 401 → 0, visitor 401 → 1,
visitor 200 → 0. Knock-on: a 404 from the admin address dropped out, moving the 404 line from
39 requests / 20.9 PHP s to 38 / 20.4 across summary, candidate row and appendix.

## 4. Open gap — the findings register still counts own traffic

Finding #2 "Rare long stalls (40 s+)" in the owner's register flips to seen whenever *any* request
passes 10 s, so it still shows "1 request over 10 s, worst 22 s" — the same flaw one level deeper.
Proposed: exclude own traffic so the finding stays quiet unless a real visitor waits. **Owner asked at
the end of the run; no decision recorded.** Do not assume it was approved.

## Validation used

`bash seo/check.sh` → ALL GREEN; report rebuilt (16 pages), `VALIDATE: ALL PASSED`; PDF
`Documents/Reports/pbservices.ge/kinsta-logs/PDF/report_pbservices.ge_live_202611112253_performance.pdf`.
