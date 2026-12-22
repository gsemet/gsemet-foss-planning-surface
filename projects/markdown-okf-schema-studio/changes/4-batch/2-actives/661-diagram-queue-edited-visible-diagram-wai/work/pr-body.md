## Summary

A writer who edited a diagram on screen waited until every offscreen diagram already queued had been
drawn before seeing the new picture. Separately, if the step that prepares a drawing (reading the
theme, loading the engine) failed, the queue started itself again without end.

## Deliverables

The next diagram is now chosen among all waiting requests, not only the oldest one:

```mermaid
flowchart TD
  A[A drawing ends] --> B{A diagram near the viewport waits?}
  B -- yes --> C[Draw it, newest request first]
  B -- no --> D[Draw the next one of the oldest request]
```

When the preparation step fails, the waiting diagrams are dropped, the error is reported once, and the
next request is tried normally.

## Changes

- `src/page/modules/diagramQueue.ts`: viewport-first choice across requests; a request given as a
  function is read before the next choice; a diagram in two requests stays observed until the last
  one is done; a failing preparation drops the waiting requests.
- Requirement `SwRS-MDOKFSTUDIO-DIAG-003`, requirements log and changelog.

## Impacts

No visual change: the pictures are the same, only their order differs.

## Blast radius

The queue is shared by Mermaid, PlantUML, Vega, draw.io and Excalidraw. A plain `git revert` restores
the previous behaviour.

Grade: 2

## Known gaps

- A function given to the queue that throws still makes the queue retry without end. It is recorded
  as a known issue in the requirement.

## Test plan

- [ ] New or changed tests (they fail on the previous code)
- [ ] Requirements: SwRS updated or added, markers in code and tests, `just requirements-update`
- [ ] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`
- [ ] Local gates:
- [ ] Review
- [ ] CI green

🤖 Generated with [Claude Code](https://claude.com/claude-code)
