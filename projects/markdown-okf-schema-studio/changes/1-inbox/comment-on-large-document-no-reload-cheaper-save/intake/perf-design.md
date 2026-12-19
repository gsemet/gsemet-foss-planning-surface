# Design: Studio faster on large documents (for release 1.18.0)

Design advisor report, 2026-12-19. Read-only work: no tracked file changed, no commit, no push, no GitHub write.

## How the evidence was made

- Code read and measured on `main` at `abfe0530`. The campaign commit `77a1f1ea` differs from it only in `src/host-web/webPanel.ts` and `test/integration/realInput/codeRetarget.ts`.
- Campaign data: copies of `20261218-232801-77a1f1ea` and `20261219-010558-77a1f1ea` (originals untouched).
- Local measures: real VS Code window, same machine as the campaign, `node out/test/integration/perfCampaign.js --document <d> --journey <j> --launches 1 --max-wait-minutes 0`. **Every local figure is one launch** (3 to 5 samples): it shows a direction, not a campaign median.
- Prototypes: edits of the built bundles only (`out/bundle/*.js`), never of `src/`. **No test was run against a prototype.** The build outputs were rebuilt afterwards and are identical to a clean build.
- Logs and scripts: `C:\Users\gaeta\AppData\Local\Temp\claude\c7385ae675271561\14c74117-eddf-40c5-8fe6-4c16e7d6e3d8\scratchpad\` (`host-times.log`, `open-times.log`, `comment-run*.log`, `thread-run*.log`, `sim\`).

## Summary

| # | Problem | Root cause | In 1.18.0 (hours) | After |
|---|---|---|---|---|
| 1 | Save reloads the page on a 2 MB document with threads | The host waits 2 s for the page's answer, and the page needs 1.6 to 2.0 s or more to apply the update. A late answer leads to a dropped patch, then a reload | Longer wait (no reload), cheaper page plan (Save about 2.9 s to 1.9 s, measured on a prototype) | Host time before the update (0.7 to 1.5 s), growth of the page work with each Save |
| 2 | Compose box 487 ms | Opening the box numbers every node of the document, with an ancestor walk per text | Cheaper numbering (box 421-522 ms to 246-358 ms, measured on a prototype). Still over 100 ms | Read the selection without numbering the document |
| 3 | Thread journey fails | **Product bug**: a comment action that adds lines makes the text editor scroll the preview; the popover leaves the viewport with its text | Own-edit scroll guard on comment edits (journey passes, measured on a prototype) + two probe fixes | |
| 4 | Opening sometimes slow | The slow open is the first one of a window: +1.0 s, all in the host (first render 992 ms against 115-207 ms). "Complete" is 8 s of diagram drawing on the page's main thread | Nothing proven small and safe | Its own CR: earlier warm-up (owner decision), offscreen diagrams, less HTML |

## Problem 1: Save reloads the whole page (finding B)

### Root cause (measured)

1. The host arms **one 2 s timer** before it sends the update, and the only answer is sent after the page's whole work.
   - `src/session/features/threadChanges.ts:110-122`: `update.timer = setTimeout(() => this.fallBack(preview, update), CONTENT_PATCH_ACK_TIMEOUT_MS)`, armed before `send` (which first awaits `threadsFor`, 10 to 290 ms measured).
   - `src/session/features/pageLoadState.ts:114`: `CONTENT_PATCH_ACK_TIMEOUT_MS = 2_000`.
   - `src/page/features/threadChange.ts:377-378`: `setThreads(...)`, then `previewThreadChangeApplied`.
2. On 2 MB with 400 threads the page's apply is **one task of 1630 to 2005 ms**. Sampled call stacks: 7 of 9 in `querySelectorAll(EDITING)` ← `blocks` ← `expected` ← `begin` ← `placements.update` ← `setThreads` ← `applyThreadChange`.
   - `src/page/modules/commentPlanMemory.ts:147-155` `blocks()`: one whole-document `querySelectorAll` per call.
   - `:207-229` `expected(thread)`: calls `blocks()` and reads two attributes of every block, for each thread it plans again. Cost: threads × blocks.
   - `:73-78` `signatureOf` includes the anchor lines, so a save that adds lines plans again every thread below (`begin`, `:280-325`).
   - Same hot spots as the campaign profile (`querySelectorAll` 784 ms, `getAttribute` 360 ms, span reader 322 ms).
3. When the answer comes after 2 s:
   - `fallBack` (`threadChanges.ts:215-226`) puts the stage back to the old revision and renders;
   - the late `previewThreadChangeApplied` is ignored (`awaited`, `:229-235`);
   - the fallback's `previewContentPatch` is addressed to revision N while the page is already at N+1: the page drops it without a receipt (`src/core/protocol/hostToPage.ts:780-791`);
   - 2 s later `armContentPatchFallback` reloads the full document (`src/session/features/pageDocument.ts:435-446`, `:411-415`).
4. Measured on two runs: the fallback happened in 3 of 5 Saves, exactly the ones whose page task passed 2 s; the page was replaced 2000 to 2500 ms **after** the highlight. Campaign: reloads = patches in every launch with threads (3/3, 2/2, 3/3, 2/2, 3/3, 3/3), none without threads.

Timeline of one Save (2 MB, `main`): click → host 0.72 to 1.55 s → update posted → page 1.6 to 2.0 s → highlight (Save 2.5 to 3.6 s) → reload 2 to 2.5 s later. Each reload also draws the 96 diagrams again (8 s of main thread, problem 4).

### Fix options, smallest first

**1A. The host's wait covers the page's apply (host, a few lines).**
- Give the thread change its own wait for the answer, long enough for a large document, and start it when the update is posted (end of `send`), not before `threadsFor`. Proposed value: `CONTENT_PATCH_APPLY_TIMEOUT_MS` (30 s, `pageLoadState.ts:120`), the guard content patches already use for a page that works.
- Why not a receipt like content patches: the page handles the update in one synchronous task, and a message posted at its start leaves the frame only when the task ends. A receipt needs the page to yield before the work, which lets other messages run in between: more risk than this release should take.
- Gain: no dropped patch and no reload for an answer under 30 s. Not prototyped as such; supported by the measure (the two Saves answered in 1558 and 1639 ms had no patch and no reload). Save time unchanged by 1A alone.
- Risk: an update that is really lost is noticed after 30 s instead of 2 s (the new highlight is missing until then; any other edit renders at once). The host only sends to a page it knows ready (`qualifies`), so this needs a race.
- **Owner decision**: the value. SwRS-MDOKFSTUDIO-REVIEW-076 names "2 seconds" in its description and in S6.
- Touched: REVIEW-076 (description, S6, a new scenario "the page answers after 3 s: nothing is rendered or reloaded"); `test/session/threadChangeSession.test.ts`, `test/session/threadChangeRecord.test.ts`. No protocol change.

**1B. The page reads the blocks once per plan (page, pure refactor).**
- In `commentPlanMemory.ts`: `begin` already reads the open editors once (`:286`). Build the list of eligible blocks and their line spans once per `begin` and give them to `expected`, in place of one `blocks()` call per thread. Same output.
- Gain, measured on a prototype (two runs, 10 Saves):

  | | `main` | prototype 1B |
  |---|---|---|
  | page task per Save | 1630 to 2005 ms | 412 to 1172 ms |
  | Save to highlight | 2544 to 3634 ms | 1455 to 2553 ms (medians 1921 and 1922) |
  | fallbacks, reloads | 3 of 5 Saves | 0 of 10 |
  | `querySelectorAll` self time (profile, one Save) | 784 ms | 50 ms |

- Risk: low. Touched tests: `test/core/comments/placementCheckCost.test.ts` and the page plan tests of REVIEW-076; a new cost test (the count of whole-document queries per plan does not grow with the number of threads) fails on today's code. No SwRS text change.
- **1B alone is not enough**: with it the page task still grows with each Save of a launch (412, 598, 751, 1042, 1172 ms), so a longer session would pass 2 s again. 1A is the part that guarantees no reload.

**1C. Later.** Do not plan again a thread whose only change is a line shift (`lineMap` of the update). More gain, more risk.

### Not explained, not fixed

- The growth of the page task with each Save (each Save is further down the document and adds one thread; which one drives it is not known). Remaining hot spot: `compareDocumentPosition` 224 ms (`commentPlanMemory.ts:113-114`, `commentPlan.ts:377`).
- The host time before the update is posted, 0.72 to 1.55 s. Measured in Node: `planNewThread` 1207 ms on its first call, 389 ms on the second (2 MB). Not broken down in the real host.
- Even with 1A and 1B the Save stays near 1.9 s, against a limit of 500 ms.

### Proof

`--document 2m --journey comment --launches 3`, then the same on `500k`: "Full page document assignments" of `comment` = 0; Save median; the probe counter `threadChangeFallbacks` = 0 (add it to the report of the journey).

## Problem 2: compose box on 2 MB (487 ms, limit 100 ms)

### Root cause (code, profile names, linear fit; one prototype)

- `open()` (`src/page/modules/commentCompose.ts:490-497`) calls `selectionOf` (`:228-238`) → `selectionBetween` (`src/page/modules/selectionBetween.ts:23-33`) → `new RawCopyTree(domTree, content, isPageChrome)`.
- The constructor numbers **every node of the document** (`src/core/mapping/rawCopyTree.ts:42-58`, `number` at `:50`). For each text it calls `inChrome`, which walks all its ancestors and builds a probe for each (`chromeAncestor`, `:76-86`); the adapter copies child lists and attribute names (`src/page/features/rawCopy.ts:35-44`).
- The box time follows the element count: 15 728 elements → 113 ms, 24 317 → 149, 36 169 → 223, 49 339 → 340, 62 449 → 487 (campaign medians).
- Profile of one box on 2 MB: `hasClass` 92 ms, `children` 76, `attributeNames` 71, `getAttributeNames` 41, `number` 39 (self times).
- **Why 420 → 487 ms between the two campaigns: not identified.**

### Fix options, smallest first

**2A. Pass "inside chrome" down the numbering (core, pure refactor).** `number(node, next, inChrome)`: one chrome test per element, inherited by its texts, in place of one ancestor walk per text. Same result.
- Gain, measured on a prototype (one launch): box 246, 287, 327, 358, 333 ms, against 421 to 522 ms on `main` in my runs (campaign median 487). About a quarter to a third less. **Still 2.5 to 3.6 times the limit.**
- Risk: low; the module is pure and shared with the raw copy (EDIT-059). Tests: `test/core/mapping/rawCopy.test.ts`, `test/page/modules/commentCompose.test.ts`; a new cost test with a counting adapter (probe calls do not grow with depth) fails on today's code. No SwRS text change.

**2B. After 1.18.0: read the two edges without numbering the document** (ancestors of each edge, the text of its mapped frame, order by `compareDocumentPosition`). It changes the adapter of `RawCopyTree`, which the raw copy also uses. This is the fix that can reach 100 ms; gain not measured.

**2C. Not recommended: show the box first and read the selection after the paint.** The figure would fall, the freeze would only move to the first keystroke, and a render between the two reads would lose the selection.

### Proof

Same `comment` journey as problem 1: "Comment button to compose box", median and p95, on `2m` and `500k`.

## Problem 3: thread journey fails, "Resolve button outside the viewport" (finding A)

### Verdict: product bug, plus two probe weaknesses

- `--document 500k --journey thread --launches 1` alone reproduces it, so the `live` journey is not involved.
- Trace of round 1: before Reply `scrollY` 2484, highlight at top 390; at the Reply the page receives `sourceScroll` twice and scrolls to 2008; the highlight is at 866, under the 799 px viewport; the popover follows its text (REVIEW-037, `src/page/modules/commentEditorBehaviour.ts:19-32`) and Resolve is outside. Round 0 jumps 254 px and stays in view. Resolve and Reopen add no line and cause no scroll.
- Cause: the comment action edits the document and adds lines; the text editor beside the preview reports a new visible range (`src/host-vscode/activation.ts:206`); `syncEditorToPreview` posts `sourceScroll` (`src/session/features/scrollSync.ts:147-193`).
- Block edits are protected: `preview.scroll.ownEditUntil = Infinity` before the write, `Date.now() + OWN_EDIT_ECHO_MS` (750 ms) after (`src/session/features/blockEdits.ts:381-403`, EDIT-077 and EDIT-132). **Comment edits are not**: `editDocument` in `src/session/features/documentComments.ts:189-225` writes with no guard.
- A user sees it too: with the source beside the preview and scroll sync on, a Reply, a first action on a comments-file thread, or a Delete makes the preview jump.

### Fix

**3A. Comment edits set the own-edit guard (host, a few lines).** In `editDocument`, around `applyWrittenEdits`: `ownEditUntil = Infinity` before, `Date.now() + OWN_EDIT_ECHO_MS` in a `finally`, for the previews of the document.
- Measured on a prototype: the journey completes its 3 rounds on both documents and the highlight stays at top 390.
- Risk: low. An editor scroll by the user in the 750 ms after a comment action is not followed, as after a block edit today.
- Touched: EDIT-132 is scoped to the block editor's autosave: widen it or add a REVIEW scenario ("a comment action does not scroll the preview"). Test beside `test/session/toolbarReq.requirements.test.ts` (the only test of the guard): a comment edit posts no `sourceScroll`; it fails on today's code.

**3B. Probe (`test/integration/perfComplex.ts`).**
- The generated threads are comments-file threads (`test/probe/perfComplexDocument.ts:389-419`), so the journey's "Reply" measures the move of the thread into the document (REVIEW-049). Reply twice and report the first as "first action (move)", the second as "Reply".
- `threadTarget` (`:588-595`) picks `marks[index]` after the list changed: pick the thread by id.

### Figures of the journey with 3A (one launch, 3 samples, limit 500 ms)

| ms | first action (move) | Resolve | Reopen | Delete |
|---|---|---|---|---|
| 500 kB | 1057 / 444 / 678 | 93 / 103 / 88 | 26 / 26 / 28 | 436 / 427 / 151 |
| 2 MB | 5851 / 2745 / 5923 | 332 / 292 / 326 | 106 / 106 / 78 | 3991 / 4243 / 1718 |

The round-1 figures of the six failed campaign launches agree. So Resolve and Reopen are under the limit; the move and Delete on 2 MB are far over. They probably go through the same fallback and reload as problem 1: **not verified**, to measure again after CR 1.

## Problem 4: opening time ("parfois c'est un peu lent")

### Where the time goes (measured, one launch per document, wall-clock marks in the host)

| step, ms | 2 MB first open of the window | 2 MB reopen | 500 kB first open | 500 kB reopen |
|---|---|---|---|---|
| command → render asked | 68 | 62 to 82 | 68 | 44 to 48 |
| render (worker) | **992** | 115 to 207 | **549** | 69 to 79 |
| page HTML built | **230** | 41 to 59 | **106** | 14 to 21 |
| HTML assigned to the webview | 20 | 18 to 24 | 7 | 5 |
| assigned → page starts | 175 | 192 to 204 | 62 | 37 to 54 |
| page starts → first paint | not captured | 420 (1 sample) | not captured | 428 (1 sample) |
| first readable content (probe) | 1951 | 849 | 950 | 636 to 642 |

Campaign samples say the same: 2 MB first opens 1855, 1912, 2008 ms against 775 to 978 ms; 500 kB 855 to 1062 against 322 to 853.

1. **"Sometimes slow" is the first open of a window: about +1.0 s on 2 MB, all in the host.** The render thread and the MyST engine start with the first preview, not at activation (`src/host-vscode/activation.ts:231-237`; SwRS-MDOKFSTUDIO-WORK-004, verification notes: "not at activation, which a Markdown file alone triggers"). Extension host CPU: 3.0 to 3.5 s on the first open, 1.2 to 1.6 s after.
2. **The campaign's warm figure is the best case**: it reopens the same document, whose render is cached. In Node, the first render of a document with a warm engine takes 217 to 227 ms (500 kB) and 708 to 928 ms (2 MB); cold, 599 ms and 1038 to 1132 ms. So another large document opened in a warm window also pays most of the render.
3. The 2 MB p95 of 2008 ms is a first open. When no paint is recorded at its first read, the probe reports its own read time (`test/integration/perfComplex.ts:248`, `fcp ?? seen`): that was the case of both first opens here, and of one warm open reported at 1599 ms while the host had delivered the page at 372 ms. The figure is then "content readable by the probe", not a paint.
4. About 0.42 s between the page's start and its first paint, the same at 500 kB and 2 MB (one sample each). VS Code keeps a new webview frame hidden until its `load` event or a 200 ms timer.
5. The page HTML is 2.2 times the rendered content (2.20 MB for 0.98 MB; 8.73 MB for 3.94 MB). In the 500 kB page, 0.85 MB (39 %) is the document path repeated on each of 2434 blocks (`data-sphinx-preview-document`, `data-sphinx-source-file`; paths of 140 and 150 characters in this test folder).
6. **"Complete" (8 s on 2 MB) is diagram drawing on the page's main thread**: about 10 CPU-seconds of the renderer, the same cold or warm. Open profile: Layout 1593 ms in 1990 layouts, PrePaint 2087 ms, style 926 ms over 194 457 elements; then the Mermaid and PlantUML engines. `src/page/modules/diagramQueue.ts:15-16,47` (DIAG-003) draws visible diagrams first in 12 ms slices, then **all** the others; `src/page/modules/mermaidCache.ts` lives for one page load, so a reopen or a reload draws them all again. First study: without diagrams, complete was 2305 to 2634 ms on 2 MB.
7. Images: no lazy loading anywhere in `src/`. Includes and images were not measured separately.

### Options, smallest first

| | Option | Expected gain | Risk | Release |
|---|---|---|---|---|
| 4A | Start the render thread and run one small warm-up render before the first open (after activation, when idle) | Node: first render 599 → 217-227 ms (500 kB), 1038-1132 → 708-928 ms (2 MB). **Not measured in the extension host** | Memory and CPU for users who open a Markdown file and never Studio (not measured). Changes the design note of WORK-004: **owner decision** | After: small code, but needs a real-window measure |
| 4B | Probe: say when "first readable content" is not a paint | No speed gain; a figure that can be trusted | None for the product | With CR 2 (same file) if wanted |
| 4C | Write the document path once, not on every block | 39 % less page HTML in the test; time gain **an estimate**: under 0.1 s at 2 MB | 15 source files read these attributes | After |
| 4D | Keep rendered diagrams across page loads | Reopen and reload without the 8 s of drawing. Not measured | Storage size, invalidation by theme and source | After |
| 4E | Draw offscreen diagrams only near the viewport or when idle | Most of the 8 s of main thread on 2 MB. Not measured | Changes DIAG-003; search in page, print and export (a flush exists), scroll heights | After, owner decision |
| 4F | `content-visibility` on offscreen blocks; lazy images | Layout and paint during drawing. Not measured | Scroll sync and anchors rely on real heights | After, as a study |

**Nothing in problem 4 is both proven and small enough for 1.18.0.** The most useful thing 1.18.0 does for opening is CR 1: it removes the reloads after a comment Save, each of which replays the whole open.

### Proof

`--document 2m --journey open` and `500k`, 3 launches; report the first open of each launch separately from the reopens (today they are pooled, and the p95 is always the first open).

## Recommended split (3 CRs)

| Order | CR | Content | Release |
|---|---|---|---|
| 1 | **Creating a comment on a large document: no reload, cheaper Save and box** | 1A (host wait, REVIEW-076), 1B (page plan reads blocks once), 2A (cheaper numbering). All proven by the `comment` journey. If time is short, keep 1A and 1B and drop 2A | 1.18.0 |
| 2 | **A comment action does not scroll the preview** | 3A (own-edit guard, EDIT-132 or a REVIEW scenario), 3B (probe: move and Reply apart, thread by id), 4B optional. Proven by the `thread` journey | 1.18.0 |
| 3 | **Opening time and what stays over the limits** (study first) | 4A to 4F with real-window measures; 2B (selection without numbering); 1C and the residual Save time (host 0.7 to 1.5 s, growth of the page work); move and Delete on 2 MB if still over after CR 1 | After 1.18.0 |

- CR 1 and CR 2 touch different files (`threadChanges.ts`, `commentPlanMemory.ts`, `rawCopyTree.ts` against `documentComments.ts`, `perfComplex.ts`) and can run in parallel. CR 2 first makes the thread figures of CR 1 readable.
- After both: one campaign run on `2m` and `500k` with journeys `comment` and `thread`.
- Release notes: the figures to quote are the campaign medians after the merge, not the prototype figures of this document.

## What I could not verify

- No prototype was run against the test suite, and none was written in `src/`.
- 1A was not prototyped; the receipt alternative was rejected by reasoning on how the webview delivers messages, not by a test.
- Every local figure is one launch. The box prototype ran with a call-stack sampler on, which can only make it slower.
- Why the page work of a Save grows with each Save; why the box went from 420 to 487 ms; what the host does for 0.7 to 1.5 s before it posts the update.
- Whether the move and Delete figures on 2 MB (problem 3 table) fall with CR 1.
- Problem 4: the gain of every option in the real extension host; the cost of images and includes; the time from page start to first paint on a first open.
- A marker of a moved thread can be written at the end of a note's title line and is then rendered as a `<div>` inside `<p class="admonition-title">`. Seen in a simulation, not the cause of anything measured here, not examined further.
