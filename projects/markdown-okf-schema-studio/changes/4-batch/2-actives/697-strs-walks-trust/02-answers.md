# Answers

Short name: `walks-trust`

Decisions of the parent item's grill (its `02-answers.md`, 2026-11-26 to 2026-12-25), which hold here:
- Every declared path, both columns; a StRS that cannot be tested takes a waiver shown under both, each one agreed by the owner, one by one. Being slow or expensive is no reason.
- One change per product scope (strs-acceptance-Q1).
- A path that goes through the host gets its "Tested by" from the simulated bench running the real host logic in memory (Q2).
- Existing partial tests are completed or merged into whole walks first; new tests only for the gaps; SwRS markers kept (Q3).
- CI unchanged: acceptance and integration run on pushes to `main` and on demand (Q4).
- The strict marker rule is unchanged (2026-11-26).

Destination: running batch batch-16.
Spec critic: no (tests and requirement markers).

## Questions of the specification (the owner, 2026-12-25)

1. walks-trust-Q1: **The waiver shows at the final switch only** (last change of the series); nothing temporary now. Replaces strs-acceptance-Q6's "in the first change".
2. walks-trust-Q2: **Yes, one test may carry both markers when the product is the built VSIX**: one real install and package gives both columns.
3. walks-trust-Q3: **TRUST-005 S2 gets its "Tested by" from a test that reads the packaged VSIX** (name and icon), an exception to the strict marker rule limited to this path; the real view is walked by the acceptance test.

The specification already follows these three answers: its questions are closed.

## Correction for the whole series (Griller, 2026-12-26; go of the Chief of Staff)

The walks of the series run by a script of their own, **`test:walks`, in the visual job `visual-3`** (275 s today), not in `test:breakout` of `visual` (440 s of 12 minutes before any walk). No job is added. Past three quarters of its limit, the walks are spread over the visual jobs. CR-697 (`strs-walks-trust`) creates the script; the others add their walk files. It replaces every mention of `test:breakout` or `visual` for the walks in the specification.
