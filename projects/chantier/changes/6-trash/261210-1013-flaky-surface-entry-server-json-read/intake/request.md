# A flaky scenario case: "one process serves the surface" reads server.json with no Windows retry

Reported by CR-579's Driver and its debugger (batch-33), relayed by the Foreman on 2026-12-04.

The scenario's `surface_entry` reads `server.json` with no Windows retry
(`scenario/run_scenario.py:2504`), so the case "one process serves the surface" can fail on timing.
The debugger found it unrelated to batch-33's stack: the first failure of the same long gate also
happened at main commit `4e5c55ff`. Proof: CR-579's `evidence/debugger-surface-board-flakes.md` and
`work/debugger/`.

Wanted: make the case stable on Windows.
