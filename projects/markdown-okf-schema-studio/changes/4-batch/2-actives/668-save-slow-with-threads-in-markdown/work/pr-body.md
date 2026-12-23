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

| 2 MB document, 400 threads in the Markdown, three Saves | before | after |
| --- | --- | --- |
| Host, from the new comment to its preview update | 7699, 6321, 6790 ms | 3101, 1617, 1613 ms |
| Reading the threads (4 reads per Save) | 5575, 5494, 5996 ms | 903, 861, 862 ms |
| Save to highlight | 8014, 6580, 7061 ms | 3350, 1894, 1859 ms |

Measured on one machine with a replica that runs the page in headless Chromium with a store in memory, not in a VS Code window. The project's performance campaign keeps its threads in a comments file, so it does not show this gain. These figures were taken before the branch was moved onto the other unreleased comment speed-up, which also shortens Save: they compare this change with and without, on the same base, without that speed-up.

## Blast radius

Reading threads from the source and repairing their markers are shared by review comments on every document that stores them in the Markdown. The change only reuses values computed from the same text, and a plain `git revert` restores the previous behaviour.

Grade: 1

## Known gaps

- The marker repair still makes one full check per thread for a start marker already in place at the start of a heading, after a footnote mark or after a task box; only markers in the middle of a line, alone above a paragraph line, or around a whole block are covered.
- About 400 ms per Save are still spent looking for line ends once per thread; this change does not touch it.
- `just preflight` was not run whole at the pushed head. On the Windows machine used, an earlier run failed: the release tests cannot read the Node shim found on `PATH`, and four tests lacked a host bundle the preflight run does not build. `just check` passed with the version manager's Node on these commits before they were moved onto the current base, and CI runs the static and security targets of preflight.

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

- [ ] New or changed tests (they fail on the previous code)
- [ ] Local gates: `fnm exec -- just check` passed on these commits before they were moved onto the current base
- [ ] Evidence: before and after
- [ ] Review
- [ ] Verified
- [ ] CI green

</details>

## Internal references

CR-668 save-slow-with-threads-in-markdown (batch-16).
