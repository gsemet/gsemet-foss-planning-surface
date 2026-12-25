# Answers

Short name: `walks-diagrams`

Decisions of the parent item's grill (its `02-answers.md`, 2026-11-26 to 2026-12-25), which hold here:
- Every declared path, both columns; a StRS that cannot be tested takes a waiver shown under both, each one agreed by the owner, one by one. Being slow or expensive is no reason.
- One change per product scope (strs-acceptance-Q1).
- A path that goes through the host gets its "Tested by" from the simulated bench running the real host logic in memory (Q2).
- Existing partial tests are completed or merged into whole walks first; new tests only for the gaps; SwRS markers kept (Q3).
- CI unchanged: acceptance and integration run on pushes to `main` and on demand (Q4).
- The strict marker rule is unchanged (2026-11-26).

Destination: running batch batch-16.
Spec critic: no (tests and requirement markers).

From the grill of `strs-walks-trust` (the owner, 2026-12-25), whose specification defines the shared bench `test/walks/`; read it:
- One test may carry both markers when the product under test is the built package itself (walks-trust-Q2).
- The waiver shows at the final coverage-mode switch, not before (walks-trust-Q1).
- Any other exception to the strict marker rule is a question to the owner.

## Questions of the specification (2026-12-25), settled by the Griller, told to the owner

1. walks-diagrams-Q1: the `acceptance (diagrams)` job takes PlantUML from the **Ubuntu `plantuml` package**, as the `visual` job does; no download, no constitution exception. The coder checks the JAR's path on a runner.
2. walks-diagrams-Q2: **removing an engine's file to reach "the engine is missing" is within the strict marker rule**: it sets the state the path names, on a throwaway copy; every step after it goes through the product.
