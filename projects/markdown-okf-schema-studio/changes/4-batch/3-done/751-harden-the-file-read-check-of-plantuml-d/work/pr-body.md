## Summary

A PlantUML diagram drawn with your own JAR or command is checked, before any process starts, for the files it may read. This hardens the file-read check: where it finds something it cannot follow, the diagram is refused. It remains a check of the diagram's text, not a sandbox. The built-in engine is not concerned.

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

- The check is split into modules under `src/core/render/`; the earlier logic is moved; what it accepts and refuses does not change.
- A second reading runs after it and can only refuse more. It follows the way PlantUML reads a diagram's lines, and reuses the existing messages and bounds.
- A local copy of a library that builds names while it runs is still drawn.
- A very long line in a diagram no longer stalls the preview while the check runs, including in one older pattern of the check.
- `SwRS-MDOKFSTUDIO-DIAG-048`, the security evidence page and the PlantUML user page are updated.

## Impacts

No visual change: only which diagrams are drawn or refused changes, with the existing messages. With your own JAR or command, some diagrams that were drawn are now refused, including some harmless ones that compute what they read; write the path out in full.

## Blast radius

Local to the PlantUML file-read check for a custom JAR or command; a plain `git revert` restores the previous behaviour.

Grade: 1

## Test plan

- [x] New or changed tests (they fail on the previous code)
- [x] Requirements: SwRS updated, markers in code and tests, `just requirements-update`
- [x] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`
- [x] Local gates: `just check` passes on 403fc525b (run before the last rebase, same tree)
- [x] Review: approved at 403fc525b (carried from c61606aa5, same files)
- [x] CI green on 403fc525b (real VS Code jobs not run on a pull request)

## Human decisions

- Every other known case is handled by refusing what the check cannot follow, even if some harmless diagrams are refused.
- The fix is published as a normal pull request with its tests.
- Cases that a Windows host cannot settle are refused as a precaution.
- One known case, a read that a diagram assembles from text while it runs, stays a known limit for this release and is handled separately.

## Known gaps

- A read that a diagram assembles from text while it runs is not covered by a check of the diagram's text.
- The check is not proof that no other form exists.
- Some cases are not confirmed with the PlantUML JAR on a Windows host; they are refused as a precaution.
- macOS was not run; on Linux only the tests in CI ran, not the PlantUML JAR.

## Internal references

CR-751, batch-16.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
