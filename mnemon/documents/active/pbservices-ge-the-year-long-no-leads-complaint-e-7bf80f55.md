---
id: "7bf80f55-85c4-4e06-a892-4c584426a34b"
title: "pbservices.ge — the year-long \"no leads\" complaint: evidence from 11 Nov 2026, the three silent failure points, and the checks that settle it"
description: "Investigation record for the recurring \"visits normal, zero leads\" complaint on pbservices.ge: what was ruled out (reachability, DNS, routes, traffic, 5xx, server load), what the evidence points to (unlogged email-only delivery, missing DKIM/DMARC and a gmail sender, 7-day submission expiry, JS-built form), and the ranked remediation list."
status: "active"
created_at: "2026-11-11T10:57:10.705Z"
updated_at: "2026-11-11T10:57:10.705Z"
content_hash: "c1963fbdc2e50d271afe0fdbb52147c744a2c51ab85b269ce873b577fa44b9de"
source_paths:
  - "~/code/pbservices"
session_ids:
  - "4e18160f-5576-41b8-93f5-8f10eab74972"
memory_body_ids:
  []
---

# pbservices.ge — why a "zero leads" day leaves no evidence

Investigation run 11 Nov 2026, 02:54–10:54 UTC window (site local UTC+4). Trigger: the recurring
complaint that the site "gets no leads" on some days while traffic looks normal. Prior records that this
one depends on and does **not** repeat: [verifying a WS Form submission end to end](7f249645-d405-43cd-a999-cec06487ffce)
(form 12 / post 748, action chain, REST submit response, WP-CLI proof queries) and
[the WS Form REST 401 root cause](6a0f7f25-3700-412b-82f7-b2bf589ec101).

**Conclusion up front:** on the day measured, nothing was broken. The form submitted, rows were saved,
emails were queued and sent. The real finding is structural: **the only proof a lead exists is an email,
and that email path is unlogged, weakly authenticated and self-erasing.** That is why a year of "no
leads" days has produced no explainable incident.

## What was ruled out (all in the 8 hours measured)

| Check | Result |
|---|---|
| Reachability, 20 countries | 19/20 returned HTTP 200 in 0.10–1.65 s; one Romania node timed out |
| DNS | Same anycast IP (162.159.135.42) from every node, TTL 300 |
| Traceroute | Single Cloudflare hop from every node — no broken route |
| Traffic continuity | Every hour carried 278–519 requests; no gap, no dead hour |
| Origin 5xx | None in the access log; error log empty after 03:31 (scanner noise only) |
| PHP / Redis / memory | PHP 8.5, Redis 7.2.5 connected and healthy, ~83 % CPU idle, ~7 GB RAM free |
| Form endpoint | 9 POSTs to `/wp-json/ws-form/v1/submit`, 6 stored; the two 403s at 08:37 were *our own* earlier test |
| Email | 16 messages today: 6 admin + 6 visitor confirmations + 4 test duplicates; last for lead #457 |
| Leads by hour (UTC) | 02–23 spread across the day; by 10:00 UTC there were 6 versus 7 (10 Nov) and 9 (9 Nov) — behind, not zero |

**Load-average trap:** `uptime` showed 16–23 on the container, but `top` showed 83 % idle, 7 GB free and
no busy PHP-FPM workers. That load belongs to the **host**, so it is *not* a pbservices.ge cause. Do not
quote a container load average as evidence of site overload on Kinsta without checking CPU idle, free
memory and the php-fpm pool count first.

**robots.txt / bot traffic note:** the access log is dominated by `robots.txt` fetches from a handful of
crawler IPs, which inflates request counts. Request count is a weak proxy for real sessions — use GA4 for
that, not the origin log.

## The three silent failure points (ranked)

1. **Email is the only delivery path, and it is unlogged.** FluentSMTP has `log_emails: no`. The mail
   queue records `sent` when WordPress hands the message off — it never sees a bounce, a spam placement
   or a provider rejection. Mail-queue backlog alerts on 5 and 9 Nov (6–8 messages waiting) show sending
   does stall sometimes. A lead can therefore die with zero trace anywhere in the stack.
2. **Sender/authentication mismatch.** The admin notification is built with
   `From: <WordPress admin gmail address>`. `pbservices.ge` publishes SPF but has **no DKIM**
   (`google._domainkey` empty) and **no DMARC**. That combination is the textbook recipe for intermittent
   spam-filing — worldwide, invisible on the server, and consistent with "some days no leads". Visitor
   confirmations already use `info@pbservices.ge` and are fine; the *admin* copy is the weak one.
3. **Submissions auto-delete after 7 days.** The form's database action carries
   `action_database_expire: delete`, `action_database_expire_duration: 7`, so the submissions table holds
   only the last week. Any lead whose email failed is erased before it can be audited. (An earlier record
   in `7f249645…` noted a retention of 3 — treat the current value as 7 and re-read the action row before
   quoting a number.)
4. **The form is not in the cached HTML.** Pages ship an empty `<form></form>`; fields are built from
   `GET /wp-json/ws-form/v1/form/12/published/` (~58 KB, uncached, 0.2–1.0 s, `ki-cf-cache-status:
   BYPASS`). If that call is slow, challenged or blocked, visitors see an empty form and no submission is
   created — while pageviews and analytics continue normally. This is the one failure mode that produces
   "traffic normal, leads zero" with no server error, and it composes with the deferred-footer/401 issue
   already documented in `6a0f7f25…`.
5. **Page weight.** ~720 KB HTML, TTFB 1.2–1.5 s from Asia. Costs conversion, cannot cause a zero day.

## The decisive check (costs nothing, settles the ambiguity)

Ask the client team to search their inbox for **"PBS Email #457"** (and #456).

- **Absent** → break is confirmed in email delivery; remediation 1 and 2 below are the fix.
- **Present** → leads are arriving and the complaint is really about the WS Form submissions list being
  emptied every 7 days.

Keeping that subject format (`PBS Email ##submit_id`) makes this check repeatable — do not change it
without telling the client how to search.

## Remediation, in order

1. Turn on FluentSMTP email logging; alert when a submission has no matching `sent` row after 15 minutes.
2. Publish DKIM for the domain (Google Workspace) and a DMARC record (`p=none` first); set the admin
   notification's From to `info@pbservices.ge` with Reply-To the lead's address.
3. Raise submission retention from 7 days to 365 — this is what makes any future audit possible.
4. Monitor two things hourly: the `published` form endpoint's latency/status, and the status codes on
   `POST /wp-json/ws-form/v1/submit` (any 403/400/5xx is a lead lost at the door).
5. Ask Kinsta about bot-protection changes: the performance report logged `updateBotProtectionLevel`
   twice on 10 Nov (13:38, 15:23), and edge bot rules can challenge form POSTs while cached pages still
   load fine.

## Boundaries of this evidence

- Only 8 hours of one day were instrumented; the 4 Nov–11 Nov figures come from the mail queue, so they
  inherit the queue's blind spot for bounces and spam placement.
- No test lead was submitted end to end from a remote country, because that emails the client's staff.
  One clearly marked test, removed afterwards, is the remaining gap if absolute proof is required.
- `#457` (South Africa, Google organic) and `#456` are real people; both were cited as proof the funnel
  is live, and neither should be quoted to the client by name without need.
