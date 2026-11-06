# Active Context — fralenuvole

**2026-11-06**

## Where it stands

- The plugin is a page/object cache with an admin interface: cache groups, a rewriter, a cache warmer,
  Polylang and GeoDirectory integration, and diagnostics.
- The last work, 2026-10-24 → 29, was cache hardening: invalidation hooks, TTL audit, batched purges,
  cold-cache optimisations, and an admin "Clear Alloptions Cache" replacing the hard reset.
- No release is pending. The plugin lives in its own repository and mirrors into the site tree.

## Open

- Nothing blocking. The changelog moved to `progress.md`; architecture rules are in
  `systemPatterns.md` and the plugin's own `docs/ARCHITECTURE.md`.
