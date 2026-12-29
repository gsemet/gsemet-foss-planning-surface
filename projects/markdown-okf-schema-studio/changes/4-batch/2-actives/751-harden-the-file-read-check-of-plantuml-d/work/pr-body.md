## Summary

A PlantUML diagram drawn with your own JAR or command is checked, before any process starts, for the files it may read. This hardens the file-read check: where it cannot follow what a diagram would read, the diagram is refused. The built-in engine is not concerned.

## Deliverables

```mermaid
flowchart LR
  R[PlantUML renderer] --> C[file-read check]
  C --> F[first reading: the earlier check]
  C --> S[second reading: only adds refusals]
  F --> J[one judgement of each target]
  S --> J
```

## Changes

- The check is split into modules under `src/core/render/`; the earlier logic is moved, not changed.
- A second reading runs after it and can only refuse more. The existing messages and bounds are reused.
- `SwRS-MDOKFSTUDIO-DIAG-048`, the security evidence page and the PlantUML user page are updated.

## Impacts

No visual change. With your own JAR or command, some diagrams that were drawn are now refused, including some harmless ones that compute what they read.

## Blast radius

Local to the PlantUML file-read check for a custom JAR or command; a plain `git revert` restores the previous behaviour.

Grade: 1

## Test plan

- [ ] New or changed tests (they fail on the previous code)
- [ ] Requirements: SwRS updated, markers in code and tests, `just requirements-update`
- [ ] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`
- [ ] Local gates: `just check`
- [ ] Review
- [ ] CI green

## Known gaps

- One case is not closed by a check of the diagram's text and stays a known limit of the file-read check.
- Some cases are not confirmed with the PlantUML JAR on a Windows host; they are refused as a precaution.
- macOS was not run.
