---
id: "7f249645-d405-43cd-a999-cec06487ffce"
title: "pbservices.ge — verifying a WS Form submission end to end (webhook, SSH WP-CLI & Form 12 config, updated 14 Dec 2026)"
description: "End-to-end WS Form (form id 12) verification reference: REST submit & headless invocation, async WP-Cron webhook to Integrately -> Monday/Respond.io (never email), 7-day wp_wsf_submit expiry vs permanent wp_wsf_form_stat, FluentSMTP force_from_email, E164 phone & Hide Form When Shown settings, and SSH WP-CLI check."
status: "active"
created_at: "2026-11-11T08:49:23.837Z"
updated_at: "2026-12-14T09:08:05.103Z"
content_hash: "f7c07c931bd8d7fe10e04c078a8ab9862830c4d635ace514655c118f04072ce9"
source_paths:
  - "~/code/pbservices"
session_ids:
  - "37dcbd8f-afdb-4c29-81ad-bd49a69d918c"
memory_body_ids:
  []
---

# Verifying a WS Form submission on pbservices.ge end to end

Reference updated **14 Dec 2026** (originally verified **11 Nov 2026** against Live `https://pbservices.ge/`). For full historical & current lead-investigation ground truth, read ONLY `~/code/knowledge/projects/pbservices/lead-investigation/HANDOFF.md`.

## Form identity & live configuration (`2026-12-14`)

| Fact | Value |
|---|---|
| Form | WS Form Pro, **instance 1 / form id 12**, `post_id` **748**, `gmt_offset` 4 |
| Core fields | `field_225` name (req) · `field_226` email (req) · `field_227` phone (opt, `intl_tel_input`, `Initial Country = GE`, `Validate Number = on`, `Return Format = E164`) · `field_231` message |
| Tracking fields | Hidden attribution inputs populated on page load by `fralenuvole/assets/js/public-channel-tracking.js` (`populateFormFields()`, which also dispatches synthetic `input` events — do not treat GA4 `form_start` as human typing; use trusted `fralenuvole` RUM `event.isTrusted`) |
| Submit route | `POST https://pbservices.ge/wp-json/ws-form/v1/submit` (multipart REST submit) |

## Quirk: headless submit & confirmation UI

When testing inside the closed slide-out popup panel, a plain headless click on the hidden trigger does nothing. Fill the fields and invoke `wsf_form_instances[1].submit` after the footer config initializes.

A successful submit returns HTTP 200 with `{"error":false,"error_validation":false,...}`, hides the form (`Hide Form When Shown` / `action_message_form_hide = on` enabled `2026-12-14` on both Weekday & Weekend `Show Message` actions to prevent mobile repeat taps), and renders the confirmation message in-place without navigating to `/thank-you`.

## End-to-end delivery path & verification checks (over SSH, NOT Kinsta MCP)

*Note: Kinsta MCP `environments_wp-cli` returns 404; run read-only WP-CLI / MySQL checks over SSH (`ssh -p 51137 pbservicesge@89.168.108.245`, webroot `/www/pbservicesge_706/public`).*

1. **Primary CRM delivery (Webhook, never email):** `fralenuvole` (`webhooks-wsform.php`) dispatches an async WP-Cron webhook directly to **Integrately**, which creates/updates the lead in **Monday.com** (Board `18392721321`, `countryShortName: ""` by API design) and **Respond.io** (space `449441`; `phone-validation.php` blanks invalid prefixes so Respond.io never drops a contact).
2. **WS Form DB tables:** `wp_wsf_form_stat` stores permanent daily `(count_view, count_save, count_submit)` totals (`Monday_WF ÷ count_submit` steady at ~83–85%). `wp_wsf_submit` stores full submission payloads in UTC and **auto-deletes after 7 days** (`action_database_expire_duration = 7`).
3. **Team & visitor emails:** Separate from Monday/Respond.io webhook delivery. **FluentSMTP** (`force_from_email = yes`, Google Workspace) intentionally rewrites WordPress `admin_email` (`francesco.csto@gmail.com`) to authenticated `info@pbservices.ge` / `elene@pbservices.ge` on team alerts (`PBS Email ##submit_id`), alongside branded visitor confirmation emails (`fralenuvole v5.8.6` `@@include@@`/`@@cta@@`).
