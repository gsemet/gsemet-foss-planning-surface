# A periodic wake for each Driver, set per host in chantier.yaml

Driver wake: a periodic wake for each Driver (a heartbeat of its own, per host column, in chantier.yaml), split off from timing-settings on 2026-11-17 (timing-Q6). It is a new mechanism: how a Driver is woken, what it checks, and what it costs, to be specified on its own. timing-settings keeps the steering wake, CI re-runs, the cache TTL and the read-only Timing tab.
## Evidence (2026-12-01, markdown-okf-schema-studio batch-11 retro, its point on Drivers' cache)

Added on the owner's word.

- The Drivers' spend was mostly cache writes (67 %), with 24 of 224 timed calls after the cache had expired, from waiting on workers.
- Asked by that retro: Drivers write a cache that outlives a worker's run, or wait in a way that stays within its lifetime.
- Known on Claude Code (`skills/chantier/references/hosts/claude-code.json`): a subagent's cache writes are 5-minute.
- Not measured: whether a periodic wake would cost less than the expiries it avoids.
