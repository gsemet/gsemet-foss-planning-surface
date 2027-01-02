# CR-663 diagnosis: compose box and Save on the 2 MB document
Box: `new RawCopyTree` numbers the whole page on every selection read, about 157 of 182 ms.
Save: the plan memory's `touches` compares each thread above the change with every span of the threads below it
(apply 0.38 s at the 1st comment, 1.4 s at the 5th, 3.9 s at probe 200); the host also parses the Markdown twice.
Trial patches on a copy of the page bundle (replica): box 182 -> 17 ms, Save median 1930 -> 1073 ms, same selection.
Not proved:
- "Gain against the gate": real-window gains are estimates; no fixed build was measured.
- "Not split in a real window": the document write and the message transport.
- "Not attributed": `index.html:64`, `writeChannelMessage`, host reanchoring and `highlight.js` hot spots.
- "Fix 2": lazy numbering was compared only for a selection with text endpoints.

## Reproduction
In the worktree at `b25bc32e` (`just dev` done, clean tree; the campaign code is commit
`576df6b0188e495961f0ee7b2ead493d9e4366c0`). Files are in `work/debugger/`.

- `just perf-campaign --document 2m,500k --journey comment,thread --launches 3`: `before/summary.md`,
  `before/report.json`, `campaign-before.log`.
- The same with `--profile`: `before-profile/`, `campaign-profile.log`.
- Replica: `node --import ./scripts/register-myst-patches.mjs <notes>/save-split.js <worktree>`
  (`--saves 5 --start 11 --count --patch lazy,merge --verify --markdown-threads`; patches in `trial-patches.js`).
  It is the unminified page runtime in headless Chromium and the real `PreviewManager` over an in-memory store,
  with no IPC and no real write. Logs: `save-split*.log`. Machine load during the replica runs: 7 to 31 %.

## Before figures (ms, median / p95, not profiled)
| Figure | 2 MB | 500 kB |
|---|---|---|
| Comment button to compose box | 213 / 241 | 57 / 99 |
| Save to highlight | 1730 / 2296 | 322 / 788 |
| Thread: first action | 2849 / 5188 | 771 |
| Reply, Resolve, Reopen, Delete (medians) | 678, 363, 102, 1742 | 163, 96, 27, 410 |

2 MB Save per launch, comments 1 to 5: `2203 1230 1761 1581 1907`, `2193 1219 1377 1679 1802`,
`2296 1336 1537 1730 1880`. Profiled run: 2 MB box 219 / 243, Save 1690 / 2801.

Load, % before / after each launch (above 20 % marked `*`):

| Launch | not profiled | profiled |
|---|---|---|
| 2m-1 | 3 / 11 | 9 / 100* |
| 2m-2 | 2 / 23* | 25* / 19 |
| 2m-3 | 17 / 25* | 5 / 14 |
| 500k-1 | 20 / 15 | 7 / 71* |
| 500k-2 | 22* / 51* | 19 / 100* |
| 500k-3 | 12 / 38* | 24* / 41* |
| profile-2m, profile-500k | - | 23* / 92*, 36* / 34* |

Other sessions ran unit tests during the profiled run. Machine: Ryzen 7 7800X3D, 31 GB, Windows 11, VS Code 1.151.1.

## One Save split (replica, ms)
| Part | 1st comment | 2nd | 5th | median of 5 |
|---|---|---|---|---|
| click to post | 1 | 1 | 1 | 1 |
| host: `planNewThread` | 1786 | 738 | 759 | 759 |
| - `topLevelBlocks(source)`: full parse | 287 | 250 | 251 | 251 |
| - `readThreadSource`: full parse of the planned text (1st: none of the source) | 274 | 265 | 289 | 274 |
| - `renderMyst` x2, the placement check | 1028 | 74 | 71 | 78 |
| host: `classifyCreate` | 87 | 85 | 87 | 85 |
| host: write (in memory only) | ~2 | ~2 | ~2 | - |
| host: `threadsFor` | 13 | 12 | 13 | 13 |
| host total, create message to `previewThreadChange` | 1900 | 840 | 864 | 864 |
| page apply | 377 | 611 | 1366 | 840 |
| - highlight plan memory and marks (`setThreads` less `planThreads`) | 219 | 458 | 1219 | 688 |
| - `planThreads` | 78 | 77 | 76 | 77 |
| - `renumber` | 48 | 46 | 47 | 46 |
| - `followThreadChange` | 13 | 12 | 12 | 12 |
| rest up to the frame | 15 | 15 | 15 | 15 |
| total | 2293 | 1467 | 2246 | 1930 |

Hottest functions:
- host: `mystParse` (about 420 ms inclusive per later Save), unist `visit` (105 ms self), GC (54 to 166 ms),
  `plainPage` x2 (about 95), `comparable` (26), `scanSource` (24). `write` and `threadsFor` are negligible here.
- page: native `compareDocumentPosition`, 1197 ms self of the 5th apply, all from
  `precedes < overlap < touches` in `commentPlanMemory.ts`; calls per Save grow 12576, 27720, 40824, 54760, 69312.
- real window, one profiled Save: `compareDocumentPosition` 317 ms, longest `HandlePostMessage` 757 ms.

## Compose box split (replica, ms)
Box 182 (median of 5). Selection read (`selectionOf` -> `selectionBetween` -> `RawCopyTree.number`): 157.
Rest (opening the box, style, layout, frame): about 25. Self time in the read: `number`, `children`,
`data`, `hasClass`, `isPageChrome`.

## Leads of the specification
- "Host took 0.7 to 1.5 s before the post": confirmed (0.83 to 1.9 s).
- "Page work grows with each Save of a session": the growth is real, the cause is the position of the change.
  The campaign comments lower each time. A first Save at probe 200 applies in 3912 ms, 178 ms with the merge patch.
- "A Save that adds lines plans again every thread below": true, but `planThreads` is only 77 ms. The cost is
  testing the threads above against all of those. Removing lines from `signatureOf` (R5) is not needed.
- Compose box cause (R4): confirmed by profile.

## Parts ranked by cost, with the smallest fix

### Fix 1. Plan memory `touches` (median about 650 ms, 3.7 s at probe 200)
Place: `src/page/modules/commentPlanMemory.ts`, `touches` and the last loop of `begin()`.
Now: (threads above) x (spans of all replanned threads). Fix: sort `spans` once in document order, merge the
overlapping ones, then binary search for each span of an entry. Same answers, so the same plan: 0 differences
from the old expression in the verify runs (up to 128 answers, and 165 at probe 200).
Care: `spans` also takes the spans of removed threads (`entries.delete`), whose nodes can be detached, and the
order of a detached node is arbitrary. Keep such spans out of the sorted list (or test them pairwise) and
compare with the old expression after a removed block. Test: count `compareDocumentPosition` calls against the
number of threads, with the change in the middle of the page.

### Box fix. Lazy numbering, Fix 2 (157 ms of the 182 ms box)
Place: `src/core/mapping/rawCopyTree.ts`, constructor, `edge()`, `atExtreme()`.
Fix: number the tree only when `edge()` needs it (element points, non-text points, `mappedBeyond`); in
`atExtreme` find the first or last shown text from that end and compare by ancestor chain. Trial: box 17 ms,
same lines, text and offsets posted. The campaign drags inside text nodes, so it gains. A selection with an
element point (select all, some triple clicks) still numbers everything. The cost test must call `edge()` and
assert a non-zero count (R3), or a lazy constructor passes it trivially.

### Fix 3. Two full parses per Save (about 520 ms, one of them removable, about 250 ms)
Place: `src/core/comments/inFileSource.ts` (`topLevelBlocks`, `parseThreadSource`, `recentReads`) and
`planNewThread` in `inFilePlacement.ts`.
From the 2nd Save, the source was already parsed as the planned text of the Save before. Keep the top blocks
beside that cached read (taken from its root before `expandAsShown`) and return them for the same exact text;
call `readThreadSource(source)` first. This changes planner inputs only; the render check still guards the page.
Not trialled: a test must show the same blocks as today with in-file threads, raw SVG and footnotes.

### Not worth fixing for the gate
Cold `renderMyst` x2 on the first Save of a session (about 1 s: 1 sample in 5, it weighs on p95 only; a fix holds
renders of megabytes, R6), `plainPage` x2 (95), `classifyCreate` (85), `planThreads` (77), `renumber` (46),
`threadsFor` (13).

## Gain against the gate
Gate: 2 MB box median under 192 ms (from 213), Save median under 1557 ms (from 1730).
- Box, lazy numbering: replica 182 -> 17 ms (-91 %). Real window estimate: about 55 ms.
- Save, Fix 1: replica median 1930 -> 1073 ms (-44 %, both patches applied; the box one is outside this total).
  Subtracting the replica's apply saving of each comment from the campaign's samples gives a median near 0.8 s.
  Fix 1 alone should pass the gate.
- Save, Fix 3: about -250 ms (-14 %) on 4 of 5 samples. Margin only.
- The 500 ms limit stays out of reach: the host part alone is about 860 ms (about 600 with Fix 3).

## Threads stored in the Markdown (R2), outside the gate
`--markdown-threads`: the same 400 threads as markers and blocks, one run of 3 Saves. Host 6064, 4632, 4753 ms
(against 840 to 1900), page apply about 200 ms, box about 180 ms. In the 2nd Save `parseThreadSource` takes
3.7 s, of which `textBetween` 3.3 s: `findRetargetable` calls it for each thread, and each call runs
`scanSource` over the whole source (2.1 s self) and `findThreadComments` again through `resolveStart`.
Smallest fix: one scan and one comment map per `findRetargetable`, passed down (`inFileSource.ts`,
`inFileStart.ts`). Estimated from the profile: about 3 s less per parse; not trialled. Every read of such a
text pays it, so renders probably do too (not measured). The Foreman decides whether it belongs to this CR.

## Part 4 (thread actions)
They share `applyThreadChange` and the plan memory, so Fix 1 applies to them. Their gain was not measured.

## Not split in a real window
The replica has no real write and no transport. Its total is not below the campaign's median, so they are
probably small, but they are not measured. Marks needed for that: `performance.now()` around the document edit
in `editDocument` (`src/session/features/documentComments.ts`), around the post of `previewThreadChange`, and
on the page when the message arrives.

## Not attributed
- `index.html:64` (1160 ms, renderer) coincides with one 1161 ms `V8.InvokeApiInterruptCallbacks` task, likely
  the profiler attaching.
- `writeChannelMessage` (678 ms, host, comment journey) is Node IPC serialization; `src/` has no `process.send`.
- Host reanchoring (`vDe`, 211 ms) and `highlight.js` (209 ms) show in the real host profile, not in the
  replica's Save.

## For the "after" campaign
Use the same commands and campaign code (`576df6b0`), or state the change (R7). The base already holds
`57267628` and `5dc59291` (R1).
