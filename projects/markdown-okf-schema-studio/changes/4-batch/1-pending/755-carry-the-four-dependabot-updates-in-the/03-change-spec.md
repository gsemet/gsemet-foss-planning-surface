# Carry the four Dependabot updates in the batch stack

## Goal

One pull request on a `chantier/*` branch carries the updates of #915, #916, #917 and #918; the Dependabot pull requests are closed as superseded once it is merged.

## What changes

- The same version bumps as the four pull requests, lock files updated with the project's tools (no hand edit).
- #917 breaks unit tests: find and fix the cause. No test is skipped, removed or weakened; a package that cannot be updated without that is left out and reported.
- Changelog line only for a shipped dependency.

## Evidence

- C1: each bump of the four pull requests is in the diff, or named as left out with the reason.
- C2: `just check` passes on the rebased head and the pull request CI is green.
