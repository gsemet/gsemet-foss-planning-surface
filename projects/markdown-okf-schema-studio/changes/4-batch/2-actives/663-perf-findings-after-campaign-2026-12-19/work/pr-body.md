## Summary

On a large document that already holds many review threads, a reviewer who presses Comment waits for the box, and waits again after Save for the highlight. Profiling showed one cause for each: every selection read numbered the whole page, and Save compared each thread above a change with every thread below it.

## Deliverables

```mermaid
flowchart LR
  C[Comment button] --> S[selectionBetween] --> R["RawCopyTree: reads outward from the two ends"]
  V[Save] --> H[host plans the thread] --> A[page applies] --> M["plan memory: merged spans, binary search"]
```

Where one Save spends its time on the previous code, 2 MB, median of 5 Saves in a headless replica of the page and host (no real write, no IPC):

| Part of one Save | ms |
| --- | --- |
| Host, comment message to page update (two full parses of the document, placement check) | 864 |
| Page, highlight planning and marks | 688 |
| Page, planning the threads, renumbering, scrolling | 135 |
| Rest up to the frame | 15 |

The compose box took 182 ms in the same replica, 157 of them numbering the page.

## Changes

- `src/core/mapping/rawCopyTree.ts`: no numbering of the content in the constructor. An end of the selection is read by walking from its point, and document order is compared through the ancestor chains. Used by the compose box, the drag of a thread's edges and the raw copy.
- `src/page/modules/commentPlanMemory.ts`: the test "does this thread touch a changed place" sorts and merges the changed spans once, then searches them; spans of removed nodes are still compared one by one.
- Tests: cost tests that count nodes read and position comparisons, and equality tests against the previous numbering, kept as a test reference.

## Impacts

The page shows the same thing, sooner. One difference: the comment box now opens on pages that have a Markdown comment line (`% text`) away from the selection, where the previous code failed. Real-window figures before and after: added after the measuring run.

Actions on existing threads (first action, Reply, Delete) use the same highlight planning, so this fix reaches them; their gain has not been measured yet.

## Blast radius

- **2**: the selection reading is shared by commenting, thread edge dragging and raw copy; a plain `git revert` restores the previous code.

Grade: 2

## Autonomous decisions

- The other large host cost, parsing the document twice on each Save (about 250 ms removable), is not changed here: it is a smaller gain, in a file outside the area this change was scoped to; it is left to a later change.
- One existing test about the cost of numbering depended on the constructor reading the page; it now asks for an end of the selection and checks a non-zero count, so it still measures something.

## Known gaps

- The 500 ms limit for Save on 2 MB is not reached: the host part alone is about 860 ms.
- Threads stored in the Markdown itself (not in a comments file) make a Save on 2 MB take about 4.6 to 6.1 s in the replica; the cause is one scan of the whole source per thread. Not fixed here.
- A Markdown comment line (`% text`) can stop the comment box from opening, on the previous code too; this change removes it only when the selection does not reach such a line.
- The campaign runs on Windows only.

## Test plan

- [ ] New or changed tests (they fail on the previous code)
- [ ] Requirements: SwRS updated or added, markers in code and tests, `just requirements-update`
- [ ] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`
- [ ] Local gates
- [ ] Review
- [ ] CI green

## Internal references

CR-663 perf-findings-after-campaign-2026-12-19.
