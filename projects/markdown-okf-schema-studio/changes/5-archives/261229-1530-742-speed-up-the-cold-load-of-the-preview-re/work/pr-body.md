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
- `src/host-vscode/vscodeFileSystem.ts` (new, moved out of `vscodeHost.ts`): `stat`, `readFile` and
  `readDirectory` read with Node. A missing file is
  final, except in a window with a workspace folder that is not on disk. Checks made before a read are
  unchanged.
- `src/core/render/`, `src/core/myst/confLocator.ts`, `src/session/`, `src/page/modules/diagramRuntime.ts`,
  `src/node-services/paths.ts`: the smaller costs listed above.

## Impacts

No visual change: the page is the same. **The measured gain is small**, much smaller than the 0.93 s and 11.5 times reported for
an earlier version that rendered small documents outside the render thread. `main` itself opened this
preview in 0.45 to 0.82 s here, not in the 4.71 s and 10.7 s recorded then.

Time from the opening request to the first contentful paint of the rendered document, ms, medians
(lowest to highest), a new VS Code 1.151.1 process per sample, packaged VSIX, a clone of
`pingdotgg/t3code` and its `CONTRIBUTING.md`, Windows 11, at least 8.7 GB free:

| Preview | Asked | `main` | Earlier version with direct render | This change | `main` / this change |
| --- | --- | --- | --- | --- | --- |
| Side | at window start | 646 (528 to 702) | 484 (440 to 675) | 584 (451 to 799) | 1.11 |
| Side | window at rest | 448 (302 to 980) | 254 (219 to 361) | 269 (252 to 393) | 1.67 |
| Studio tab | at window start | 816 (640 to 1237) | 723 (636 to 907) | 769 (664 to 911) | 1.06 |
| Studio tab | window at rest | 550 (462 to 620) | 515 (408 to 752) | 533 (442 to 627) | 1.03 |

Five or six samples per cell. Only the side preview at rest differs by more than the spread of the samples
suggests. The render thread is ready at about the same time on `main` and here.

## Autonomous decisions

- The render thread starts with the first preview and no earlier, so a window that never opens a preview
  pays for nothing.
- The settings file watch of the earlier version is left out: it adds a watch request instead of removing
  one.
- A simulated host is taken as enough to prove the remote and virtual workspace cases.

## Blast radius

Several features share the file reads and the preview start; a plain revert restores the previous behaviour.

Grade: 2

## Test plan

- [x] New or changed tests. With the direct render of the earlier version, a render asked before the thread
      is ready runs in the extension host, and the same test after an idle stop times out; without the early
      thread start, the three tests of the ways into a preview fail (shown at 969a23d; the earlier version is 37832cd)
- [x] Requirements: verification notes updated, markers in code and tests, `just requirements-update`
- [x] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`
- [x] Local gates: `just check` at 82d9d70, before the last rebase onto `main`: 9534 unit tests pass; one find-bar test in Chromium failed once under load and passes 6 of 6 alone; every other step passes
- [x] Review: passed at 969a23d (carried from 82d9d70 over a rebase with no conflict)
- [ ] CI green: the pull request checks pass at 969a23d; in the on-demand real-window run, one acceptance test
      (`preview-003-s1-stale`) fails, as it does on `main`

## Known gaps

- The real-window comparison of the file reads with the VS Code file API has run on Windows and Linux, not macOS.
- The remote and virtual workspaces are proven with a simulated host.

## Internal references

CR-742 (batch-16).
