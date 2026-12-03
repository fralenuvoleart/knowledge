---
id: "c462cab8-8b7c-4026-a40e-5b14e6881424"
title: "pbservices.ge lead investigation — final correction: achievable systemic fix (drop JS-free form) + comprehensiveness gaps from Claude"
description: ""
status: "active"
created_at: "2026-11-15T14:45:03.542Z"
updated_at: "2026-11-15T14:45:03.542Z"
content_hash: "e990ecf8ceaeb24ff691248bb61db3a31598e1fb944f2fb03367a113f5206eb0"
source_paths:
  - "~/code/knowledge/projects/pbservices/lead-investigation/dsh-investigation.md"
session_ids:
  - "8cb5af5c-0a23-4ba6-908b-3b40df360736"
memory_body_ids:
  []
---

# pbservices.ge lead investigation — final correction layer (15 Nov 2026)

Refines the "final layer" in `e93e212e-f012-42b3-be87-033117e0e85f`. Two changes landed after
that document was written: the systemic-fix list was corrected, and the report was made comprehensive
against Claude's investigation. Artifact: `~/code/knowledge/projects/pbservices/lead-investigation/dsh-investigation.md`.

## Correction 1 — "form must work without JavaScript" is NOT viable

The owner rejected item #1 of the earlier fix list ("server-rendered form + HTML fallback") as not
realistically viable. It was removed. The systemic fix is now achievable changes that move the failure
off the visitor's JS without rewriting the form:

- **Send the conversion signal from the server** (small PHP change in the submit handler, e.g.
  `wp_remote_post` / server-to-server) — cannot be throttled or stalled by page scripts, and it repairs
  the Yandex 118620449 tracking failure.
- **Load the form/menu scripts early + fix the WS Form defer bug** (un-defer jQuery, serve
  `ws_form_settings` as a real file).
- **Cut page weight** (the ~722 KB critical path).
- **Serve Russia's scripts outside Cloudflare** (or merge them) so the throttle cannot blank the form.

Section 3's header now says the form is "built and counted by JavaScript that can stall" — the fix is to
make that JS load early and move the signal to the server, not to rewrite the form.

## Correction 2 — comprehensiveness gaps from Claude's investigation, added

Five items previously missing from the DSH report were folded in, in the report's own style:

1. **Monday board vs webform split** — the board shows a bigger drop than the webform: 31.7 → 21.6 all
   items (−32%), because hand-entered WhatsApp/Telegram contacts (4.7/weekday) stopped on 23 Oct. The
   webform itself fell only 19.5 → 14.4, so the dashboard overstates the webform loss.
2. **Judge weeks, not days** — a normal week is 69–114 webform leads (average 86).
3. **Google Ads loses 11–23% impressions to budget** — part of the fewer clicks is budget, not demand.
4. **Cloudflare "Challenge bots"** — VPN/datacenter visitors see challenge pages; an unmeasured possible
   explanation for "errors" that cannot be confirmed or ruled out.
5. **15 Nov production change** — Autoptimize "Also defer inline JS" was turned off, which likely already
   fixes the WS Form defer bug; re-measure to confirm.

The WhatsApp/Telegram item and the all-Monday-leads vs webform split remain out of the report's
webform-only scope by design.
