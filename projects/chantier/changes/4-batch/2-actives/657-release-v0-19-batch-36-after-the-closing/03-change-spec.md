# Change Specification: release of batch-36

Short name: `release-0-19`

## Goal
Prepare the release PR for batch-36 by the project's own procedure (CONTRIBUTING.md "Release", docs/release-process.md; claims per evals/README.md "Before a release: the claims").

## Scope
- The Release driver picks the version and gives its reason in the PR.
- Release folder `docs/release-notes/<today>-vX.Y.Z/` as docs/release-process.md says; no docs diagram.
- The claims file `evals/results/claims-vX.Y.Z.md`, with the closing cost eval's result: run 13 (real-foreman, stack, frozen 5 CRs, T3 Code, passed, $10.96, audit 436/436), against run 8 and run 12, its report and JSON already in evals/results/. No new eval.
- `just release`, push, open the PR. Long check on the exact head before the version commit, as the procedure says.

## Out of scope
Merge, tag and publication: the user's, each on their word. No grant.

## Acceptance
The release PR is open on main, CI green, notes complete; `report.md` and `conversation.md` in the CR folder are current.
