# The page touches only the blocks an edit changed

This is step 3 of the plan of CR-614, as a change request of its own. Step 2 is the change request
`part-a-steps-2-and-3`.

Words used here:

- **Document rendered by chunks**: a document of at least 16,384 characters and 120 lines, with no
  construct that forces a full render. `splitIntoRenderChunks` decides.
- **Delta**: the part of the `previewContentPatch` message that holds only the changed chunks.
  Without a delta, the message holds the whole content in `contentHtml`.
- **Added, removed and kept blocks**: after a delta, the elements the page inserted, the ones it
  took out, and the ones it left in place.
- **Moved block**: a kept block whose order or line number changed. A block that only slid down the
  screen, because a block above it grew, has not moved.
- **Changed block**: a block that was added, removed or moved.
- **Insertion bar**: the bar with a "+" after a block in edit mode, with the move buttons of that
  block.

The code was read at `230f888f`, and the line numbers below are those of that commit. Step 2, CR-619
and other changes merge first, so the Driver reads the code again on the branch the change starts
from.

## 1. Goal

Someone who changes one word of a large document causes work for the block that holds the word, not
for the whole document. The page after the edit is the page a full render gives.

Nothing new is visible: no command, setting, message to the user or card is added or changed. No
gain of speed or memory is claimed.

## 2. Order and conditions

- The change starts after all of these are merged: CR-626, step 2 (`part-a-steps-2-and-3`, which
  itself runs after CR-624), CR-619, the radio fix (CR-631, `radio-aria-owns-stale`), CR-622 and
  CR-630. It comes before CR-629.
- It never runs at the same time as CR-624, nor beside another Driver on
  `src/page/modules/contentMorph.ts`.
- It runs without a measured campaign. The proof is the counters of section 6. The 20 % margin on
  `commitToRender` and `just perf-campaign` are not run here: they need the owner's idle machine.

## 3. What changes

### 3.1 The delta says which blocks were added, removed and moved

Today `applyDelta` (`src/page/modules/contentMorph.ts`) already pairs the blocks of the changed
range by a hash without line numbers, keeps the equal ones, and returns `freshElements`.

1. `applyDelta` also returns the blocks it removed, and tells which kept blocks moved.
2. `applyAcceptedPatch` (`src/page/features/contentPatch.ts`) passes this to
   `initializeContent({ restore: true })`, which gives it to the features.

The first load and a patch with the whole content (no delta) still treat the whole document.

### 3.2 Features treated for the changed blocks only

Unless the table says more, the feature treats the added and removed blocks and no other.

| Feature | Where | Blocks treated |
| --- | --- | --- |
| Insertion bars | `insertPoints.refreshInsertPoints` | added and removed blocks, their direct neighbours, and every moved block |
| Handles of table rows and list items | `tableRowMove.ts`, `listItemMove.ts`, called by `applyEditMode` | the same |
| Link follow hints | `syncLinkFollowHints`, which queries every link today | added and removed |
| Blank lines | `blankLines.refresh` (called twice per patch in edit mode today) | added and removed; see question 2 for the moved ones |
| Link hints, and the scan of the links before the patch | `linkHints`, `contentPatch.ts:60` | added and removed; see below |
| Link navigation | `linkNavigation.rescan`, which queries every link today | added and removed |
| Code copy | `codeCopy.refresh`, which visits every `pre` today | added and removed |
| Figure sizes, span colours, images | `applyFigureSizes`, `applySpanColors`, the `img` scan | added and removed |
| Tabs | `tabs.apply` | added and removed; see 3.4 for the sets below them |
| Inline threads | `inlineThreads.apply` (`inlineThread.ts`) | added and removed |
| Wide tables | `scroll.markWideTables`, as called by `initializeContent` | added and removed |
| Listeners of `details` | the `details` scan at the end of `initializeContent` | added and removed |

**Bars and handles.** A bar depends on the block above it and on the blocks before and after that
one, because its move buttons use them. It also holds a line number. That is why the neighbours and
the moved blocks are treated too. A table handle copies the line of its table, so it follows the
table when the table moves. For a block that only moved, the new line number is written on the bar or
the handle that exists, as part of the line shift of section 3.6.

**Link hints.** Today a link added by an edit shows its hint at once when another link of the
document has the same target, because the page reads the hints of every link before the patch. That
stays true without the scan: the page keeps a record of the known hints by target. A test covers it
(section 6.5).

CR-619 changes the edit handles, the insertion bars and the blank lines first. This change applies to
its result and keeps its placement near the viewport.

### 3.3 Features treated document-wide, only when a block they use changed

Each feature runs only when a block it uses was added, removed or moved, or when its own input
changed. In every other case it does nothing after the patch.

| Feature | What makes it run |
| --- | --- |
| Table of contents (`tocColumn.refresh`) | a heading, or a list item when the table lists them |
| Heading folds (`headingFold.apply`) | a heading, or a block of a folded section |
| Sticky headings (`updateStickyHeadings`) | a heading |
| Find (`find.refresh`) | any block, while the find bar is open |
| Incoming changes (`apply` and `setRanges` in `src/page/modules/incomingChanges.ts`) | a marked block, or ranges that differ from the last ones; see below |
| Width mode (`widthMode.update`) | a wide element |
| Side by side (`sideBySide.apply`) | any block, while the mode or a card is open |
| Warning banner (`warningBanner.update`) | the diagnostics of the status region; it reads no block |
| First clearance (`firstClearance.update`) | the properties table, the first block or its insert button |
| Description and frontmatter visibility | the properties table |
| Comment chips (`chipToggle.apply`), which query every `.okf-comment` today | a comment chip |
| Aligned floats (`syncAlignedFloat`), when the delta does not carry `hasAlignedFloat` | an image, a figure or a table |
| Block list that `scroll.measure` rebuilds (`rebuild` in `src/page/features/blockLayout.ts`) | a mapped block; see below |
| Open `details`: saved before the patch (`contentPatch.ts:54`), put back by `scroll.restoreState`, and listed by `scroll.stateSnapshot` | a `details` added, removed or moved, or one the reader opened or closed |
| Listeners of `contentReplaced` | see the next table |

| Listener of `contentReplaced` | What makes it run |
| --- | --- |
| Line marker (`lineMarker.ts`) | the block of the marked line |
| Diagram renderers, told by `rendererBridge.ts`: `mermaidPreview.ts`, `plantumlPreview.ts`, `vegaPreview.ts`, `diagramRuntime.ts`, and the chart tooltip (`chartTooltip.ts`) | a diagram or a chart |
| Controls of a read-only Studio (`unavailable.refresh` in `studioMode.ts`) | a write control, while the Studio is read-only |

Three pieces of work already run only on a condition. They are listed so that nothing is left out.
Their code does not change, and the edit of the counter test triggers none of them.

| Work | Its condition today |
| --- | --- |
| Update glow (`motion.glow`) | the message carries `updatedRanges`: a change from outside the preview, an undo or a redo |
| Focus given back to a radio option (`keepRadioFocus`, `restoreRadioFocus`) | a radio option had the focus |
| Block selection and block moves resumed after the patch | one was pending |

**Incoming changes.** After a patch the host posts `previewIncomingChanges` again, and today
`setRanges` always marks the whole document again. When the ranges and the removed lines equal the
last ones and no marked block changed, the message does nothing: no query, no write, no layout read.

**The block list.** A one-word edit always replaces a mapped block, so this feature runs after every
edit. Today it then queries every mapped block of the document. The limit on queries of section 6.2
does not allow that: after a one-word edit, the list is brought up to date from the added and removed
blocks, without a new query of the document.

### 3.4 State kept by position

The result the reader sees today stays exactly the same, also when blocks are added above:

| State | How it is remembered today |
| --- | --- |
| Open comment chips | by line and rank on that line: an open chip closes when its line changes |
| Chosen tabs | by the position of the tab set in the document, and by sync group |
| Open `details` | by index in the document; a kept `details` also keeps its own state |

When an edit changes the line or the position of kept chips, tab sets or `details`, the page gives
them the state today's code gives them. Treating only the added blocks must not change it.

### 3.5 Which comment threads are planned again

To plan a thread is to find its place in the page. A thread is planned again only when one of these
is true:

- its block changed;
- it was not placed;
- a changed block holds its quote, or held it;
- its posted anchor, its target or its orphaned state differs from the last plan;
- a thread that shares its text was added, removed or planned again;
- it is written in the document, and any block between its two markers changed (`between` in
  `commentPlan.ts`).

The rule applies to **both** passes that follow an edit:

1. `commentThreads.apply`, called by `initializeContent`. Today it plans every thread again, and
   keeps the marks of the kept blocks.
2. The thread list posted after the patch. After each patch, `onReady` clears `comments.posted` and
   schedules the comments (`rendering.ts:653-655`), and the page then plans every thread again
   (`commentPlacements.ts:348`).

`planThreads` (`src/page/modules/commentPlan.ts`) gives a text to one thread before the next, so
threads that share a text depend on each other. The result must stay the one that planning every
thread gives.

Two functions of that file read the whole document today, whatever the number of threads to plan:

- `readBlocks` queries every `[data-line]` element;
- `readContent` walks every node of the content, for the threads written in the document.

Planning the threads of one changed block must stay within the limits of section 6.2, so neither may
read the whole document after a one-word edit.

The comments of `commentThreads.ts` that say a patch removes what the page holds and places every
thread again are corrected.

### 3.6 The work that may still grow with the document

Two exceptions are accepted for an edit of one word or of a few lines:

1. **The line shift.** When an edit adds or removes lines, the line numbers of the blocks below it
   are shifted, with those of their insertion bars and handles. These are attribute writes, with no
   layout read.
2. **The check of the kept blocks in `applyDelta`.** It loops over the blocks before and after the
   changed range to check that they are still in the page. It writes nothing and reads no layout.

When lines are added or removed, the blocks below have moved. The features of 3.3 that use one of
them then run on the whole document, and the threads whose posted anchor moved are planned again.

**Known limit.** `stabilizeLayout` (`src/page/features/scrollCore.ts`) stays as it is. It runs when
the height of the content changes, and measures the wide tables, the width mode, the sticky headings
and the table of contents again. An edit that changes the height of the page still pays for it. The
pull request body names this limit.

### 3.7 Requirements

The Driver reads `requirements/guidelines/requirements.guidelines.md` and
`requirements/guidelines/project.guidelines.md` first, and looks up every id in the current tree,
never from memory.

**Requirements to read:** every requirement marked (`@implements_req`) in the files of sections 3.2
and 3.3, found in the tree at the starting head, as CR-619 does. The Driver reads each one and
corrects what differs. The requirements below are read as well. Their ids start with
`SwRS-MDOKFSTUDIO-`.

| Requirement | What to do |
| --- | --- |
| `REVIEW-044` (only the threads that differ change) | Correct its two known issues. The first (each update searches the blocks of every thread) is removed by this change. The second (a patch removes every comment element and places every thread again) is already outdated text: the marks of the kept blocks stay |
| `REVIEW-009` (a quote is highlighted once in its block, or a badge) | Must stay true; correct if it differs |
| `REVIEW-046` (a new thread is written around its passage) | Same |
| `REVIEW-047` (a thread of the document is anchored, or orphaned with its reason) | Same |
| `MDEXT-005`, with scenario S4 that CR-631 adds | Same |

A new requirement is made with `okfreq new`, as `proposed`. `@implements_req` and `@tests_req`
markers move with the code. `just requirements-update` runs, and `requirements/tiers/log.md` gets a
dated entry.

### 3.8 Changelog, pull request and inbox

- The changelog line says what changed, with the pull request number. It makes no claim of speed or
  memory.
- The pull request body says that the 20 % margin on `commitToRender` (document `2m`) is not
  verified, and gives the command to run later:
  `just perf-campaign --document 500k,2m,comments --journey open,scroll,select,comment,type,live`.
- The Chief of Staff closes the inbox item `make-a-page-patch-cost-follow-the-change` with a link to
  this pull request. It comes from finding 5 of the study CR-592: `contentMorph.replace` reads the
  `outerHTML` of every incoming node, and the highlights are placed again over the whole page.

## 4. Rules for the change

- Equality comes first: the page after a delta equals the page of a full render. No existing test is
  weakened.
- No maximum of `PERF_KPIS` (`test/shared/perfKpi.ts`) is raised.
- No dependency is added. `skills/` does not change.
- A file stays under 800 lines in `src/` and 1,500 in `test/`. `src/page/features/tableRowMove.ts` is
  already at 739 and `src/page/modules/commentThreads.ts` at 694.

## 5. Out of scope

- The measured campaign and its figures; the `perf` gate.
- Any change to `stabilizeLayout`.
- Any change to the update glow, the radio focus, and the block selection and moves resumed after a
  patch.
- Any change to what the reader sees of open chips, chosen tabs and open `details`.
- Step 2, CR-617, CR-619, CR-622, CR-624, CR-626, CR-629, CR-630 and CR-631.
- Where the chunks are cut: adding lines in the first section still moves the later cuts, and the
  whole content is then posted.
- Documents with a construct that forces a full render.
- The PlantUML JAR, and the storage of threads in the file.
- `docs/performance/2026-12-11-performance-analysis.md`.
- A new CI job, and a release.

## 6. Evidence

Each check reads the files of the head under test, never a copy.

### 6.1 Equality

- Both `editEqualityInChromium` tests (`test/page/` and `test/host-web/`) are green.
- One deliberate defect makes an ordinary case red. The output is kept in `evidence/`, and the
  defect is not committed. The case is not one of the cases still marked `todo` at the starting head,
  because a `todo` hides a failure.

### 6.2 Counters

A test in Chromium changes one word in a document of 250 blocks and in one of 1,000 blocks, with edit
mode on and 100 threads. The edit:

- does not change the height of the page, and the test checks that;
- is in a block that holds a thread, so that planning is part of the count;
- is in a block with no incoming-change mark, and triggers none of the conditional work of 3.3.

The count covers the patch and the two messages that follow it: the thread list (second pass of
section 3.5) and `previewIncomingChanges` with the same ranges as before.

| Counter | How |
| --- | --- |
| Elements added, removed or changed | `MutationObserver`, as in `test/page/contentPatchDeltaInChromium.test.ts:104` |
| Elements whose geometry is read | overridden `getBoundingClientRect` and `getClientRects`, as in `test/page/longPageInChromium.test.ts:79-87`, with `scrollWidth`, `clientWidth`, `offsetWidth`, `offsetHeight` and `offsetLeft`. That test leaves the headings out; this one counts them |
| Elements returned by queries | query methods overridden on the document and on `Element.prototype`, so that a query made from any element counts; the sum of the elements they return, not the number of calls |
| Nodes the planning of threads visits | the nodes walked by `commentPlan.ts`, `readContent` included; a walk is not a query, so the line above does not see it |

| Edit | Limit between 250 and 1,000 blocks |
| --- | --- |
| One word | each counter equal within 10 % |
| One line added | elements added, removed or changed equal within 10 %, without the line and block attributes of the kept blocks, their bars and their handles. The other counters are reported, with no limit |

- Each counter test fails on the code before this step. The red output is kept in `evidence/`.
- A counter that is already equal before this step is reported with its figures. It is never made
  red on purpose: the test of section 6.3 is then the red proof.

The Driver adds the test file in two places, which must agree:

- `test:breakout` in `package.json` (line 486), which the CI job `visual` runs with
  `STUDIO_REQUIRE_CHROMIUM=1`;
- `test/build/test_workflows.py` (lines 380-386), which holds the exact list of the files of
  `test:breakout` and fails when the two differ.

### 6.3 Threads planned again

A page test says which threads are planned again after an edit, for each case of section 3.5 and for
both passes. It counts the threads planned, not the marks replaced: the marks of the kept blocks
already stay today, so counting them would prove nothing. It fails on the code before this step, and
the red output is kept in `evidence/`. `test/page/modules/commentThreadsUpdate.test.ts` is the place
to start from.

### 6.4 State kept by position

One test per kind of state of section 3.4, each with blocks added above it: open chips, chosen tabs,
open `details`. Each test is green on the code before this step and after it, which proves that the
visible result did not change. `test/page/modules/chipToggle.test.ts` and `tabs.test.ts` are the
places to start from.

### 6.5 Bars, handles, link hints and incoming changes

- After a block is added, removed or moved, the bars and the handles of its neighbours and of the
  blocks below act on the right blocks and lines.
- A link added by an edit, to a target another link already has, shows the known hint at once.
- `previewIncomingChanges` with the same ranges does nothing when no marked block changed. With other
  ranges, or after a marked block changed, the marks are those of a full render.

### 6.6 Duration of the CI job

Rule 11 of `.agents/guidelines/ci.guidelines.md` sets a timeout of about twice the healthy duration,
and never raises it to make a slow run pass. The job `visual` has 15 minutes, so a healthy run stays
under about **7 min 30 s**.

On `main` at `230f888f` (run 49773002561), the job took 6 min 11 s. CR-631 and step 2 add Chromium
tests to it first, so that figure will be old. The Driver measures the job at the starting head and
at the final head, and reports both against the 7 min 30 s line. When the final head is over it, the
Driver reports it to the Chief of Staff and does not raise the timeout.

### 6.7 Hosts and settings

| Case | VS Code | Web (`createStudio`) |
| --- | --- | --- |
| Edit mode off | `test/page/` equality test, heavy CI | `test/host-web/` equality test |
| Edit mode on | `test/page/` equality test, heavy CI | `test/host-web/` equality test |
| Built-in PlantUML | `test/page/` equality test, heavy CI | `test/host-web/` equality test |
| PlantUML JAR | existing integration tests | not available |
| `incrementalUpdates` off | existing tests | existing tests |

### 6.8 Gates

- `just check`, `just requirements-lint`, `just security-scan` and `just preflight` are green.
- No visual reference image changed.
- `gh workflow run ci.yml --ref <branch> -f heavy=true` is green at the final head. Its URL is in
  the evidence.

## 7. Questions for the Chief of Staff

All earlier questions are answered and applied above. Writing the answers down showed two new points.
Each comes with a recommendation, which is not a decision.

1. **May an edit in a block that carries an incoming-change mark still cost the whole document?** In a
   Git repository, a block that differs from the last commit is marked. So from the second edit of a
   paragraph on, the edited block is marked, and by the rule of 3.3 the marks are then made again
   with a query of the whole document. The counter test does not see it, because its edit is in a
   block with no mark.
   Recommended: accept it for this step, and name it in 3.6 and in the pull request body as a second
   known limit. The other way is to mark only the changed blocks when the ranges are the same, with a
   counter test on a marked block.
2. **Do the blank-line blocks below an added line keep their element?** The decision on bars and
   handles does not name them. Today `blankLines.refresh` finds a blank-line block by its line
   number, so when a line is added above, blocks below can be made again. The number of elements added
   and removed then grows with the document, which breaks the 10 % limit of 6.2 for an added line.
   Recommended: treat them like the bars. The existing block takes its new line number, as part of
   the line shift of 3.6.
