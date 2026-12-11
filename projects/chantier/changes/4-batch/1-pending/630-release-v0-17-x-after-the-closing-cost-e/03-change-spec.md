# Change Specification: release of batch-35

Short name: `release-0-17`

## Goal
Prepare the release PR for batch-35 by the project's own procedure (CONTRIBUTING.md "Release", docs/release-process.md; claims per evals/README.md "Before a release: the claims").

## Scope
- The Release driver picks the version and gives its reason in the PR.
- Release folder `docs/release-notes/<today>-vX.Y.Z/` as docs/release-process.md says; no docs diagram.
- The claims file `evals/results/claims-vX.Y.Z.md`, with the closing cost eval's result (real-foreman, stack mode, frozen 5 CRs, against run 8 and the previous closing eval; its JSON saved whatever the verdict).
- `just release`, push, open the PR. Long check on the exact head before the version commit, as the procedure says.

## Out of scope
Merge, tag and publication: the user's, each on their word. No grant.

## Acceptance
The release PR is open above CR-629's, CI green, notes complete; `report.md` and `conversation.md` in the CR folder are current.
