# Answers

The user marked this item for the running batch on the board (2026-12-28).
Destination: running batch batch-16.

## Decisions of the Chief of Staff (routine, no behaviour question left)

- Build the bundles the unit tests load before they run, only when stale if the build tool allows it. State the time added to `just check` and to CI; CI must not build the same bundle twice.

## Open questions of the specification, decided by the Chief of Staff

- `just unit` rebuilds the web host bundle only when `out/embed/host/` already exists; otherwise those tests stay with the CI jobs `visual` and `equality`, as today. No new local minutes for them.
- Existing duplicate builds in CI, and a stale `out/requirements-chunks`, are out of scope.
