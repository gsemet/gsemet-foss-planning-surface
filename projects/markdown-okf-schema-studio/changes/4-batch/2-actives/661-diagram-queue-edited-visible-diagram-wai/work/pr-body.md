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
- `test/page/modules/diagramQueue.test.ts`: nine new tests, seven of which fail on the previous code.
- Requirement `SwRS-MDOKFSTUDIO-DIAG-003`, requirements log and changelog.

## Impacts

No visual change: the pictures are the same, only their order differs.

Time from editing a diagram on screen to its new picture, in a real VS Code window on a 2 MB document
with 24 diagrams of each of four kinds, while offscreen diagrams of the same kind were still waiting
(five launches per case, one machine, one run, measured before `b25bc32` and after `9f11fa7`):

| Diagram | Before, median | After, median |
| --- | --- | --- |
| Mermaid | 2.9 s | 1.6 s |
| PlantUML (built-in engine) | 4.3 s | 2.1 s |

## Blast radius

The queue is shared by Mermaid, PlantUML, Vega, draw.io and Excalidraw. A plain `git revert` restores
the previous behaviour.

Grade: 2

## Known gaps

- A function given to the queue that throws still makes the queue retry without end. It is recorded
  as a known issue in the requirement.
- A few offscreen diagrams can still be drawn between the edit and the moment the browser reports the
  edited one visible (two or three in the timing above).
- On Windows, the local `just preflight` unit step hangs after its clean step, in a browser test that
  needs a built host page, unrelated to this change. The unit tests were run without the browser; CI
  runs them in full.
- CI is red at `161b26b` in one step only, `npm audit`: a new high advisory on the `es-toolkit`
  dependency, which this PR does not touch. The dependency bump is in #779; this PR stays a draft
  until that is merged and CI is green.

## Test plan

- [x] New or changed tests (they fail on the previous code)
- [x] Requirements: SwRS updated or added, markers in code and tests, `just requirements-update`
- [x] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`
- [x] Local gates: `just preflight` at `9f11fa7`, static steps and security pass; its unit step hangs on this machine (see Known gaps)
- [x] Review: independent review passed, committed as `161b26b`
- [ ] CI green

🤖 Generated with [Claude Code](https://claude.com/claude-code)
