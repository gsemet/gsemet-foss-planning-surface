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

Before, both were made once per thread. The same now holds for the marker repair that runs when the source file is saved.

| 2 MB document, 400 threads in the Markdown, three Saves | before | after |
| --- | --- | --- |
| Host, from the new comment to its preview update | 6638, 5460, 5885 ms | 2717, 1492, 1368 ms |
| Reading the threads (4 reads per Save) | 4747, 4764, 4767 ms | 771, 831, 734 ms |
| Save to highlight | 6882, 5728, 6143 ms | 2985, 1730, 1564 ms |

Measured on one machine with a replica that runs the page in headless Chromium with a store in memory, not in a VS Code window. The project's performance campaign keeps its threads in a comments file, so it does not show this gain.

## Blast radius

Reading threads from the source and repairing their markers are shared by review comments on every document that stores them in the Markdown. The change only reuses values computed from the same text, and a plain `git revert` restores the previous behaviour.

Grade: 1

## Known gaps

- About 350 ms per Save are still spent looking for line ends once per thread; this change does not touch it.
- `just preflight` does not pass on the Windows machine used: the release tests cannot read the Node shim found on `PATH`, four tests need a host bundle that the preflight run does not build, and one process test failed once under load. None of them reads a file this change edits; whether they fail without this change was not run.

<details>
<summary>Details</summary>

## Changes

- `src/core/comments/inFileSource.ts`: the retargeting step makes one scan, only when a thread needs it, and reuses the thread comments the read already holds.
- `src/core/comments/inFileStart.ts`: finding where a passage starts accepts the comments already found.
- `src/core/comments/inFileRepair.ts`: the marker repair lists the comments once for all threads; a thread that needs a repair is still checked on its own edited text.

## Impacts

No visual change: only the time taken differs.

## Test plan

- [ ] New or changed tests (they fail on the previous code)
- [ ] Local gates
- [ ] Evidence: before and after
- [ ] Review
- [ ] Verified
- [ ] CI green

</details>

## Internal references

CR-668 save-slow-with-threads-in-markdown (batch-16).
