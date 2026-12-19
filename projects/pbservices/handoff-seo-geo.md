# Handoff — Remaining SEO & GEO Backlog (`pbservices.ge` EN)

**As of:** 2026-12-19
**Live Tracker (Google Sheet):** `1AWvV2TcWOV33EZOkvPc_VLA9BWWDPeB1ogC-lX10fjk` (tabs: `SEO Tasks`, `GEO Tasks`, `SEO KPIs`, `Scored Posts`, `Optimized Posts`)

## Completed Baseline (Do Not Redo)
- **SEO Tasks (`19/21` Done, `90.5%`) & GEO Tasks (`6/8` Fixed):**
  - Core 3-week EN sprint (`13/13`), Waves 1–3 (`W1–W4`, `P2`, 10 service pages), `P3`/`G01` transparent ACPT pricing across 25 EN services (`2026-12-17`), and `G06` (`2026-12-18`) are **all live and verified**.
  - **New Homepage Draft (`/homestory/`) Reviewed & Ready (`2026-12-19`):** Storytelling, 4-step journey (12 core services), Founder Q&A (white section + warm quote/accordion with 3 crawlable temporary answers), named team reviews, consultation block, and 4 commercial Featured Articles are all visually and functionally verified. **Pre-launch items:** remove `noindex`, set live SEO title/meta, replace 3 placeholder Q&A videos with Rati's final recordings, set headings/`strong` to `font-weight: 500–600` (avoid `700` faux-bold on `400–600` variable fonts), optionally make full "Who we support" cards clickable & soften 4-step scroll-reveal delay, and annotate launch date in GA4/GSC.

## Remaining Open Backlog (Pick Next)
1. **`G07` (`GEO Tasks` — `Open`, Recommended Next):** Ungated "PB Services vs. Big Four / Relocation Firms" comparison & 3 vertical audience hubs (IT/Nomads, SMEs, Investors) — will also serve as natural destinations for the new homepage's "Who we support" cards.
2. **`O1` (`SEO Tasks` — `Open`) + `G05` (`GEO Tasks` — `Open`):** Off-Site Authority (+15 GBP reviews + 10 placements targeting `forbes.ge`, `marketer.ge`, `taxravens.com`, `biznesebi.ge`, `luma.com`, `substack.com`) + client-archetype review snippets on W1–W4 service pages.
3. **`P1` (`SEO Tasks` — `Open`, optional/skippable):** Extra Work Permit legal/fee tables (waiting on legal sign-off).

## Non-Negotiable Execution Rules
- **Human, zero-bloat English:** Run `/humanize` (0 em dashes, 0 semicolons, straight quotes, varied rhythm, no repetition) and a fresh-context live-vs-staging check before live promotion; zero unexplained acronyms; Zero-New-YMYL (verified live facts only).
- **Service page hero & FAQs:** `post_excerpt` renders as `<h2 class="hero-excerpt">` on service pages (keep ≤1 line, ~8–12 words); add service FAQs in ACPT (`service-faqs_service-faq`), never duplicated in body HTML.
- **Greenshift & live cache discipline:** Use `~/code/automations/.agents/skills/seo-post-optimize/scripts/wp_remote.py` on staging first; verify 100% `gsbp-*` ID parity against live before promotion (never overwrite `_gspb_post_css` when adding zero Greenshift blocks); backup live first; separate `wp eval-file -` per page (meta first, `wp_update_post` last) so Kinsta purges only that page — **never flush sitewide cache**. Verify HTTP 200, `0` staging URLs, balanced `{`/`}` CSS braces, and update Sheet.

## Key Files & First Step in Fresh Session
- **Context:** `~/code/knowledge/FACTS.md`, `~/code/knowledge/projects/pbservices/activeContext.md`, `~/code/automations/.agents/skills/data-engine/references/geo-rules.md`.
- **First step:** Start **`G07`** (confirm blog posts vs. standalone pages, audit existing URLs to avoid overlap, and draft the 4 ungated guides for approval before editing staging).
