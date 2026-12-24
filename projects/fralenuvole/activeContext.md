# Active Context — fralenuvole

**2026-12-24**

## Where it stands

- **Uncommitted local RUM beacon & Admin Bar environment switcher updates (`2026-12-24`, `./check.sh` & `phpcs` green):**
  - Added `utm_content` and `utm_term` capture (80 chars max) to RUM beacon (`rum.php`, `rum-receiver.php`, `docs/CORE-DEBUGGER.md`, `tests/invariants/rum-contract-test.php`). Downstream parser wired in `automations/website-analysis`.
  - Implemented 1:1 environment switcher in `core/environment/class-environment-manager.php`: root button preserves exact `REQUEST_URI` across both frontend and admin screens (`post.php?post=...`, `edit.php?post_type=...`), with clean dropdown containing only sibling network domains. Verified in `tests/invariants/environment-test.php` (19 assertions) and `docs/CORE-ENVIRONMENT.md`.
- **Uncommitted local ACPT option sanitizer + `W2-43` CTA cluster (`2026-12-23`, `./check.sh` & `phpcs` green):**
  - Added `frl_thirdparty_acpt_option_to_english()` in `modules/thirdparty/thirdparty.php` + `FRL_ACPT_UNTRANSLATED_OPTIONS` in `modules/thirdparty/config-constants-thirdparty.php`.
  - Added `close-business` cluster in `config/environment/post-cta/pbs.php`. Categories `close-business` (`1185`, EN) and `zakrytie-biznesa` (`1187`, RU) created and Polylang-linked.
- **Previously committed (`2026-12-22`, `737eaf1` / `ef0cea1`, `./check.sh` & `phpcs` green):**
  - Folded real-module batch into `tests/phone-pattern-gate-test.php` (64/64 passing).
  - Reorganized `tests/invariants/` into 13 subsystem files, preserving all 554+ invariant assertions.
  - Updated `AGENTS.md` and `tests/invariants/README.md`.
- **Previously committed (`2026-12-17`..`2026-12-21`, `./check.sh` green):**
  - Rewriter taxonomy-base-removal, channel-tracking `reference_id` fallback, featured-image preload, and `Offer.name` schema.
- **Feature inventory:** full current subsystem/module state is up to date in `progress.md`.

## Open

- Verify/deploy local commits to staging/live when desired.
- Deferred activation/doc items remain parked in `~/code/knowledge/BACKLOG.md`.
