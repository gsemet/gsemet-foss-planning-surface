## Summary

A reviewer who keeps the comment threads in the Markdown file itself waits several seconds after pressing Save on a comment in a large document with many threads. Reading the threads scanned the whole document again for each thread. One scan and one list of the thread comments now serve all of them, so Save is faster. Nothing else changes: same page, same threads, same bytes written.

## Deliverables

```mermaid
flowchart LR
  R[read the threads of a source] --> S[one scan of the document]
  R --> L[one list of its thread comments]
  S --> T[every thread]
  L --> T
```

Before, both were made once per thread. The marker repair that runs when the source file is saved now shares them too, so its cost no longer grows with the threads for a marker in the middle of a line, alone above a paragraph line, or around a whole block (see Known gaps for the others).

| 2 MB document, 400 threads in the Markdown, six Saves on each side | before (`cba22ef`) | after (`b003be3`) |
| --- | --- | --- |
| Save to highlight, median | 5046 ms | 1531 ms |

Measured on one machine with a replica that runs the page in headless Chromium with a store in memory, not in a VS Code window. The project's performance campaign keeps its threads in a comments file, so it does not show this gain.

## Blast radius

Reading threads from the source and repairing their markers are shared by review comments on every document that stores them in the Markdown. The change only reuses values computed from the same text, and a plain `git revert` restores the previous behaviour.

Grade: 1

## Known gaps

- **To fix before merge:** the line this change adds to `CHANGELOG.md` still says 1894 ms, was 7061 ms. Those figures were measured on an older base without another unreleased speed-up that `main` now holds. The figures on the current base are the ones in the table above.
- The marker repair still makes one full check per thread for a start marker already in place at the start of a heading, after a footnote mark or after a task box; only markers in the middle of a line, alone above a paragraph line, or around a whole block are covered.
- Time per Save is still spent looking for line ends once per thread; this change does not touch it.
- `just preflight` was not run whole at the pushed head. On the Windows machine used, an earlier run failed: the release tests cannot read the Node shim found on `PATH`, and four tests lacked a host bundle the preflight run does not build. CI runs the static and security targets of preflight.

<details>
<summary>Details</summary>

## Changes

- `src/core/comments/inFileSource.ts`: the retargeting step makes one scan, only when a thread needs it, and reuses the thread comments the read already holds.
- `src/core/comments/inFileStart.ts`: finding where a passage starts accepts the comments already found.
- `src/core/comments/inFileRepair.ts`: the marker repair lists the comments once for all threads; a thread whose place has to be checked is still checked on its own edited text.

## Impacts

No visual change: only the time taken differs.

The two new cost tests count work, not time. Run against the three source files of the base, both fail:

```
read, 40 threads against 2:           scans 40 against 2, comment listings 41 against 3
marker repair, 40 threads against 2:  scans 1 against 1,  comment listings 40 against 2
```

## Test plan

- [x] New or changed tests (they fail on the previous code): at `b003be3` against `cba22ef`
- [x] Local gates: `fnm exec -- just check` passed on these commits before they were moved onto the current base
- [x] Evidence: before at `cba22ef`, after at `b003be3`
- [x] Review: approved; the commits moved since by rebase only, their changes unchanged
- [ ] Verified: the code is verified at `b003be3`; the figures in the changelog line are not (see Known gaps)
- [x] CI green at `b003be3`

</details>

## Internal references

CR-668 save-slow-with-threads-in-markdown (batch-16).
