# Active Context — automations

**2026-11-27**

## Where it stands

- **7 active skills** in `.agents/skills/`: `website-analysis`, `seo-analysis`, `marketing-analysis`, `seo-post-optimize`, `report-engine`, `report-export`, `web-to-pdf` (13 legacy `seo-*` skills retired 2026-11-25).
- **Shared report stack:** `report-engine` (plugin contract `ReportPlugin`, `runner.build()`, `analytics.py`, `anomalies.py`, `register.py`, `credentials.py`, `style_rules.py`, `prose_review.py`) + `report-export` (`report.typ` dashboard theme, `report_blocks.py`, strict R1–R14 `readability.py`, `export_pdf.py --strict`, per-site `send_email.py`).
- **Unified naming:** `report_<site>_<env>_<skill>_<YYYYMMDD>.<ext>` (`pbservices.ge` is the only profiled site).
- **Gate:** run `bash check.sh --changed` by hand after edits (`core.hooksPath` deliberately unset); full `bash check.sh` when touching `check.sh` or shared `config/`.
- **Recent completed work** (through 2026-11-26: `seo-analysis`, engine analytics unification, RUM unfinished methodology + v2 46-column beacon wiring, parallel Step-1 I/O & `--brief`) is archived in `progress.md`.

## Open

- **Completed (2026-11-27):** `website-analysis` headline anti-fatigue & human-voice gate (`specs/website-analysis-headline-antifatigue.md`) and per-site operational KB (`specs/website-analysis-site-knowledge.md` → `~/code/knowledge/sites/pbservices.ge.md` + `-log.md`, `probe_urls` moved to `pbservices.ge.json`); `bash check.sh --changed` ALL GREEN.
- **Uncommitted/verify:** confirm `bash check.sh` on latest working tree before committing.
- **API keys:** rotation declined by owner (2026-11-02); keys live in `~/.config/automations/credentials.env` (risk accepted — do not re-raise unless exposure changes).
- **Deferred items** (BigQuery GSC export, DataForSEO/Bright Data/GBP, Q1 CWV vs CrUX, Apps Script): tracked in `~/code/knowledge/BACKLOG.md`.
