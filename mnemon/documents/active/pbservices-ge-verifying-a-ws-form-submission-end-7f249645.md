---
id: "7f249645-d405-43cd-a999-cec06487ffce"
title: "pbservices.ge — verifying a WS Form submission end to end (headless submit + WP-CLI checks), 11 Nov 2026"
description: "How the live WS Form (form id 12, post 748) was proven to submit, save and email: the headless-Chromium workaround for the closed slide-out submit panel, the exact REST submit response, and the WP-CLI queries that confirm submission rows, the WS Form action log and mail-queue delivery."
status: "active"
created_at: "2026-11-11T08:49:23.837Z"
updated_at: "2026-11-11T08:49:23.837Z"
content_hash: "20abe6f98606bffee4c2c1040dde9ce979ba9c967b40458fbfa5f0f121249d76"
source_paths:
  - "~/code/pbservices"
session_ids:
  - "37dcbd8f-afdb-4c29-81ad-bd49a69d918c"
memory_body_ids:
  []
---

# Verifying a WS Form submission on pbservices.ge end to end

Proof-of-life run on **11 Nov 2026** against Live (`https://pbservices.ge/ru/`). Result: the form works —
one real submission went through the whole chain (saved, both emails sent), and a genuine visitor
submission three minutes later was processed identically. Follows on from the REST-401 work in
`6a0f7f25-3700-412b-82f7-b2bf589ec101` (root cause: deferred footer config, fixed) and
`bd3390ef-6bc1-4e00-b683-8469843632a4` (the refuted edge-cache theory).

## Form identity

| Fact | Value |
|---|---|
| Form | WS Form Pro, **instance 1 / form id 12**, `post_id` **748**, locale `ru_RU`, `gmt_offset` 4 |
| Fields | 27 rendered inputs; `field_prefix` `field_` |
| Core fields | `field_225` name · `field_226` email · `field_227` phone · `field_231` message |
| Tracking fields | `channel_source` / `medium` / `campaign` / `content` / `term` / `gclid` / `fbclid` / `landing` (one hidden input each, filled client-side) |
| Submit route | `POST https://pbservices.ge/wp-json/ws-form/v1/submit` (multipart, `url_cdn: local`, plugin `ws-form-pro` 19.2.19) |

## Quirk: the submit button is unreachable headlessly

The button lives inside a closed slide-out panel, so a plain headless click does nothing and the form
reports `form_ready: false` with `field_225/226/227/231: missing`. Filling the visible DOM inputs is not
enough; the reliable route used here was to fill the fields and then invoke the instance's own submit
(`wsf_form_instances[1].submit`) from injected JS, which produces exactly the multipart POST a visitor
would. Note `wsf_form_instances` is empty on first paint — the instance only appears after the footer
config has run.

A successful submit returns HTTP 200 with
`{"hash":"…","x_wp_nonce":"…","wsf_nonce":"…","error":false,"error_validation":false,"data":{"count":1,…}}`
and the page switches to `wsf-form-loader-hide` with the confirmation message — no navigation to
`/thank-you`, so **URL unchanged is not a failure signal**.

## Checks that actually prove delivery

Run these through Kinsta WP-CLI (`kinsta.environments_wp-cli`) on site `d764a7a4-6dab-4b52-bc7a-9e6772c34fe2`,
Live environment:

1. **Submission row exists** — newest ids from the WS Form submissions table. A test entry shows up
   immediately with `date_added` in UTC and `status = publish`.
2. **WS Form action log** — the serialized `actions` column of that submission. Healthy state is one
   entry per configured action with `errors: a:0:{}`, e.g. `Message - Message added to queue`,
   `Email - Email successfully sent` (admin copy **and** visitor confirmation), plus the database action.
3. **Mail queue drained** — mail-queue rows flip `queue` → `sent`. In this run that took ~4.5 minutes
   (submitted 08:40:31 UTC, all rows `sent` by 08:45), so poll rather than declaring failure on the
   first read.
4. **Timezones differ per column** — submission `date_added` reads UTC while the mail-queue `timestamp`
   reads site-local (UTC+4). Comparing them naively makes a 4-hour gap look like a stuck queue.

## Configured action chain (form 12)

Priority order: success **message** (row 2, priority 150) → **admin email** (row 3, priority 175) →
**visitor confirmation email** (row 5, priority 175) → **save to submissions** (row 1, priority 200,
retention: delete after 3 — so old entries are deliberately self-expiring).

- Admin email: from the site admin address, to three staff addresses (rati@ / sopho@ / daria@) plus the
  owner's gmail; subject `PBS Email ##submit_id from #field(234)`; body `#email_submission`.
- Visitor email: from `info@pbservices.ge`, to `#field(226)`, reply-to `info@pbservices.ge`, subject
  "Спасибо за обращение в PB Services" (and an English variant), branded HTML template using
  `wp-content/uploads/2026/10/pbs-logo.png` with WhatsApp / Telegram / free-consultation links.

## Current state

Form is accepting live leads. Test submission **#454** (08:43-ish local fields filled with obvious TEST
markers) is still in the submissions list; deletion was offered but not confirmed. Earlier ids 451–453
were from a prior round. Emails already sent cannot be recalled.
