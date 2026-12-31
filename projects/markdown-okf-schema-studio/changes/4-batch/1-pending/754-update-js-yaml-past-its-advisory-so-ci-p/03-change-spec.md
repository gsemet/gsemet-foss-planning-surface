# Update js-yaml past GHSA-2xrw-5p2q-h55j

## Goal

`just ci-static` and `just ci-security` pass their audit again on `main`.

## What changes

- Lock files only, where possible: `js-yaml` 4.3.2 becomes 4.3.3 or later within `^4.1.0` (root, and `examples/embed-vite/` if its audit reports it).
- One changelog line under `## Unreleased` (a shipped dependency).
- No source change, no other dependency upgrade.

## Evidence

- C1: `npm ls js-yaml` shows no version in the advisory's range; the audit passes.
- C2: `just check` passes on the rebased head and the pull request CI is green.
