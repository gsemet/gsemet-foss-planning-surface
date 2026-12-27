# Change Specification: Release v0.20.0

## Goal

Prepare release v0.20.0 for the user to review and merge: everything on `main` since v0.19.0 and the
CRs of batch-37 under it in the stack.

## Procedure

`CONTRIBUTING.md`, "Release", and `docs/release-process.md`; the claims file
`evals/results/claims-v0.20.0.md` as `evals/README.md`, "Before a release: the claims", says.

## Decisions

- Version: v0.20.0 (`just release minor`).
- No docs diagram in the notes.
- The batch's closing cost eval (`AGENTS.md`) is started by the Chief of Staff; the claims it does
  not bring to the test are listed as such, never marked proven.
- The user merges. Nothing is tagged or published without their word.

## Evidence

- **C1**: The release folder, the claims file and the version commit are in the release PR, CI green.
- **C2**: The notes cover the changes since v0.19.0, for a reader who does not know the features.
