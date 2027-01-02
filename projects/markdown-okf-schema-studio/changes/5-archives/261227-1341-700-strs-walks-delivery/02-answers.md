# Answers

Short name: `walks-delivery`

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

## Questions of the specification (the owner, 2026-12-25)

1. walks-delivery-Q1: **Yes**, one test may give both columns for DELIV-002, 003 and 004: it runs on the product itself.
2. walks-delivery-Q2: **Yes**, for DELIV-002 only, the test supplies the results of the GitHub jobs; the shipped workflow conditions and scripts decide whether to tag.
3. walks-delivery-Q3: **Yes**, for DELIV-001 and DELIV-005 to 007 only: copying the plugin's files stands for the install, and a stand-in replaces Copilot's SDK.

## Correction for the whole series (Griller, 2026-12-26; go of the Chief of Staff)

The walks of the series run by a script of their own, **`test:walks`, in the visual job `visual-3`** (275 s today), not in `test:breakout` of `visual` (440 s of 12 minutes before any walk). No job is added. Past three quarters of its limit, the walks are spread over the visual jobs. CR-697 (`strs-walks-trust`) creates the script; the others add their walk files. It replaces every mention of `test:breakout` or `visual` for the walks in the specification.

## Q1, canvas reply() on a resolved thread (the owner, 2026-12-27)

"Corriger dans CR-700". Fix it in CR-700 with a unit test; this amends C15 for this fix only. The PR body and the release notes name it.
