# State: pbservices.ge

**As of 2026-11-05**

## Running by itself

- **Daily 08:30** — Kinsta log report for the live environment.
- **Monday 08:30** — the weekly SEO brief, which merges the latest actions across reports.

## Where things stand

- Reports live under `~/Documents/Reports/pbservices.ge/`; the Kinsta run history (145 runs) was migrated
  there on 2026-11-04, with the old `~/Downloads/kinsta-logs` retired.
- The repository has a written contract (`AGENTS.md`) since 2026-11-05, the last one that had none.
- The SFTP credential is no longer tracked; the file remains on disk and is ignored by git.

## Open questions

- `pbproperty.ge` has a Search Console property and a Kinsta site but no site profile — nothing runs
  against it yet.
- The Kinsta log report and the technical SEO report can both describe crawl behaviour. A pointer was
  added so the technical report cites the log evidence instead of re-deriving it; the deeper handoff is
  deliberately deferred.
