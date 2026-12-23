## Summary

On a large document that already holds many review threads, a reviewer who presses Comment waits for the box, and waits again after Save for the highlight. Profiling showed one cause for each: every selection read numbered the whole page, and Save compared each thread above a change with every thread below it.

## Deliverables

```mermaid
flowchart LR
  C[Comment button] --> S[selectionBetween] --> R["RawCopyTree: reads outward from the two ends"]
  V[Save] --> H[host plans the thread] --> A[page applies] --> M["plan memory: merged spans, binary search"]
```

Median waits on a 2 MB document with 400 review threads, in a real VS Code window:

| Action, 2 MB | Before (median / p95, ms) | After (median / p95, ms) |
| --- | --- | --- |
| Comment button to compose box | 213 / 241 | 21 / 25 |
| Save to highlight | 1730 / 2296 | 936 / 2037 |

Where one Save spends its time on the previous code, 2 MB, median of 5 Saves in a headless copy of the page and host (no real write, no message transport):

| Part of one Save | ms |
| --- | --- |
| Host, comment message to page update (two full parses of the document (`mystParse`), placement check) | 864 |
| Page, highlight planning and marks (mostly `compareDocumentPosition`, from the plan memory's overlap test) | 688 |
| Page, planning the threads, renumbering, scrolling | 135 |
| Rest up to the frame | 15 |

The compose box took 182 ms in the same copy, 157 of them numbering the page.

## Blast radius

- **2**: the selection reading is shared by commenting, thread edge dragging and raw copy; a plain `git revert` restores the previous code.

Grade: 2

## Autonomous decisions

- The other large host cost, parsing the document twice on each Save (about 250 ms removable), is not changed here: it is a smaller gain, in a file outside the area this change was scoped to; it is left to a later change.
- One existing test about the cost of numbering depended on the constructor reading the page; it now asks for an end of the selection and checks a non-zero count, so it still measures something.

## Known gaps

- The 500 ms limit for Save on 2 MB is not reached (median 936 ms): the host part alone is about 860 ms in the headless copy.
- On 2 MB, three thread actions stay over 500 ms and are not fixed here; see "Thread actions" below.
- Threads stored in the Markdown itself (not in a comments file) make the host part of a Save on 2 MB take about 4.6 to 6.1 s in the headless copy; the cause is one scan of the whole source per thread. Not fixed here.
- A Markdown comment line (`% text`) can still stop the comment box from opening: on a page ending in such a line, and on a triple click on a list item or definition ending in one.
- The measuring campaign runs on Windows only.

## Thread actions still over 500 ms

On a 2 MB test document with 400 comments, timed in a real VS Code window after this change, typical times stay above half a second for three actions: the first reply to a comment kept in the separate comments file (about 2.7 s), a later reply (about 0.6 s) and deleting a comment (about 1.5 s). In their slow cases, the first reply and the deletion also redraw the preview instead of updating only what changed, and take about 1.2 to 1.8 s more than the same action without a redraw. We inferred which cases redraw, and the causes, from a copy of the preview run outside VS Code, which redraws in the same number of cases.

- The first reply redraws when a hidden comment marker must be placed inside text that is already highlighted. Proposed: withdraw that highlight before placing the marker.
- Deleting redraws when the comment sits next to a table or a boxed note. Proposed: accept such neighbours when a blank line stays between.
- A later reply spends much of its time reading the whole document again. Proposed: update the previous reading instead.

The first reply also does the same work as saving a new comment (about 0.9 s), so avoiding the redraw would not bring it under half a second. The gains of these proposals are not measured; only the fix for the first redraw was tried, in the copy, on a 500 kB document. The first reply also locates the comments of the separate file again (about 0.1 s in the copy); no change is proposed for it.

<details>
<summary>Details</summary>

## Changes

- `src/core/mapping/rawCopyTree.ts`: no numbering of the content in the constructor. An end of the selection is read by walking from its point, and document order is compared through the ancestor chains. Used by the compose box, the drag of a thread's edges and the raw copy.
- `src/page/modules/commentPlanMemory.ts`: the test "does this thread touch a changed place" sorts and merges the changed spans once, then searches them; spans of removed nodes are still compared one by one.
- Tests: cost tests that count nodes read and position comparisons, and equality tests against the previous numbering, kept as a test reference.

## Impacts

No visual change: the page shows the same thing, sooner. One behaviour difference: the comment box now opens on most pages that hold a Markdown comment line (`% text`), where it did not open before. The thread drag and raw copy read through the same code.

## Test plan

Campaign: `just perf-campaign --document 2m,500k --journey comment,thread --launches 3`, same machine (Windows 11, Ryzen 7 7800X3D), before at `b25bc32`, after at `72df02e` (carried from `50b826b`: measured before the rebases that brought in the `es-toolkit` update and the changes below this one; the later commits change no source file). All launches were measured, with no full page reload. Comment creation had no render fallback; the thread actions had two per launch, before and after alike.

| Figure, median / p95 ms | 2 MB before | 2 MB after | 500 kB before | 500 kB after |
| --- | --- | --- | --- | --- |
| Compose box | 213 / 241 | 21 / 25 | 57 / 99 | 8 / 16 |
| Save to highlight | 1730 / 2296 | 936 / 2037 | 322 / 788 | 263 / 814 |
| Thread: first action | 2849 / 5188 | 2727 / 2973 | 771 / 1433 | 472 / 820 |
| Thread: Reply | 678 / 1478 | 625 / 787 | 163 / 352 | 153 / 199 |
| Thread: Resolve | 363 / 849 | 300 / 405 | 96 / 139 | 83 / 100 |
| Thread: Reopen | 102 / 245 | 80 / 90 | 27 / 36 | 25 / 26 |
| Thread: Delete | 1742 / 2584 | 1459 / 1857 | 410 / 569 | 359 / 469 |

Machine load at the start of each launch (%):

| Launch | 2m-1 | 2m-2 | 2m-3 | 500k-1 | 500k-2 | 500k-3 |
| --- | --- | --- | --- | --- | --- | --- |
| Before | 3 | 2 | 17 | 20 | 22 (above the 20 % limit) | 12 |
| After | 3 | 2 | 2 | 7 | 3 | 3 |

- [x] New or changed tests: the cost tests fail on the previous code (nodes read, position comparisons, the comment-line case)
- [x] Requirements: a known issue added to the selection requirement, markers in the tests, `just requirements-update`
- [x] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`
- [x] Local gates: `just check` passed before the first commits; after a conflict resolution on the rebase, a full run failed on local setup (stale package, a `node` shim) and one unit test that passes alone; CI runs the whole suite
- [x] Evidence: before at `b25bc32`, after at `72df02e` (carried from `50b826b`)
- [x] Review: approved at `c4e0de3`
- [x] Verified at `c4e0de3`
- [x] CI green at `c4e0de3` (pull request checks, and a run with the real VS Code jobs, `perf` included; one visual job timed out once and passed when re-run)

</details>

## Internal references

CR-663 perf-findings-after-campaign-2026-12-19.
