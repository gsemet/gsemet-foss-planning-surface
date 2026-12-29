## Summary

In a large workspace, a reader who opens the first Studio preview of a window waits a long time before the
document appears. This removes several causes of that wait. Every render still runs in the background
render thread, so a render that hangs can still be stopped.

## Deliverables

```mermaid
flowchart LR
  open["First preview of a window"] --> warm["Start the render thread first"]
  warm --> prep["Engine, watchers, panel"]
  prep --> wait["A render asked before the thread is ready waits for it"]
  wait --> page["Document painted"]
```

| Before | After |
| --- | --- |
| The thread started with the other services | It is the first thing the first preview does |
| Inline code alone loaded the code highlighter | Only a code block loads it |
| Files were read through the VS Code file API | Read by Node; VS Code is asked when Node cannot serve the path |
| The first render waited for the typing delay and the column lock | It does not |
| The pending page was written at each phase | Written once |

The same page, the same edits and the same file access rules.

## Changes

- `src/host-vscode/activation.ts`: the render thread is started first on the three ways into a preview; the
  column lock no longer delays the first render, and a failed lock is still reported.
- `src/host-vscode/vscodeHost.ts`: `stat`, `readFile` and `readDirectory` read with Node. A missing file is
  final, except in a window with a workspace folder that is not on disk. Checks made before a read are
  unchanged.
- `src/core/render/`, `src/core/myst/confLocator.ts`, `src/session/`, `src/page/modules/diagramRuntime.ts`,
  `src/node-services/paths.ts`: the smaller costs listed above.

## Impacts

No visual change. The first preview opens sooner. The measured figures are below.

The first-preview times are not measured yet.

## Blast radius

Several features share the file reads and the preview start; a plain revert restores the previous behaviour.

Grade: 2

## Test plan

- [x] New or changed tests (they fail on the previous code)
- [x] Requirements: verification notes updated, markers in code and tests, `just requirements-update`
- [x] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`
- [x] Local gates: `just check`, run before the last rebase onto `main`: 9534 unit tests pass; one find-bar test in Chromium failed once under load and passes 6 of 6 alone; every other step passes
- [x] Review: passed at 969a23d (carried from 82d9d70 over a rebase with no conflict)
- [ ] CI green

## Internal references

CR-742 (batch-16).
