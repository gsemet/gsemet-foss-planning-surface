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

The code was read at `230f888f`, and the line numbers below are those of that commit. Step 2, CR-619
and other changes merge first, so the Driver reads the code again on the branch the change starts
from.

## 1. Goal

Someone who changes one word of a large document causes work for the block that holds the word, not
for the whole document. The page after the edit is the page a full render gives.

Nothing new is visible: no command, setting, message to the user or card is added or changed. No
gain of speed or memory is claimed.

## 2. Order and conditions

- The change starts after step 2 (`part-a-steps-2-and-3`), CR-619, the radio fix (CR-631,
  `radio-aria-owns-stale`), CR-622 and CR-630 are merged, and before CR-629.
- It never runs beside another Driver on `src/page/modules/contentMorph.ts`.
- It runs without a measured campaign. The proof is the counters of section 6. The 20 % margin on
  `commitToRender` and `just perf-campaign` are not run here: they need the owner's idle machine.

## 3. What changes

### 3.1 The delta says which blocks were added and removed

Today `applyDelta` (`src/page/modules/contentMorph.ts`) already pairs the blocks of the changed
range by a hash without line numbers, keeps the equal ones, and returns `freshElements`.

1. `applyDelta` also returns the blocks it removed, and tells whether kept blocks moved.
2. `applyAcceptedPatch` (`src/page/features/contentPatch.ts`) passes this to
   `initializeContent({ restore: true })`, which gives it to the features.

The first load and a patch with the whole content (no delta) still treat the whole document.

### 3.2 Features treated for the added and removed blocks only

| Feature | Where |
| --- | --- |
| Edit handles: table rows, list items, link follow hints | `applyEditMode`, `tableRowMove.ts`, `listItemMove.ts`, `syncLinkFollowHints` |
| Insert points | `insertPoints.refreshInsertPoints` |
| Blank lines | `blankLines.refresh` (called twice per patch in edit mode today) |
| Link hints, and the scan of the links before the patch | `contentPatch.ts:60`, `linkHints` |
| Link navigation | `linkNavigation.rescan`, which queries every link of the document today |
| Code copy | `codeCopy.refresh`, which visits every `pre` today |
| Figure sizes, span colours, images | `applyFigureSizes`, `applySpanColors`, the `img` scan |
| Tabs | `tabs.apply`; see 3.4 for the sets below an added or removed set |
| Inline threads | `inlineThreads.apply` (`inlineThread.ts`) |
| Wide tables | `scroll.markWideTables`, as called by `initializeContent` |
| Listeners of `details` | the `details` scan at the end of `initializeContent` |

CR-619 changes the edit handles, the insert points and the blank lines first. This change applies to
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
| Incoming changes (`incomingChanges.apply`) | a marked block, or new ranges |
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

A thread is planned again only when one of these is true:

- its block changed;
- it was not placed;
- a changed block holds its quote, or held it.

The rule applies to **both** passes that follow an edit:

1. `commentThreads.apply`, called by `initializeContent`. Today it places every thread again from
   nothing.
2. The thread list posted after the patch. After each patch, `onReady` clears `comments.posted` and
   schedules the comments (`rendering.ts:653-655`), and the page then plans every thread again
   (`commentPlacements.ts:348`).

`planThreads` (`src/page/modules/commentPlan.ts`) gives a text to one thread before the next, so
threads that share a block depend on each other. The result must stay the one that planning every
thread gives. `planThreads` also reads every `[data-line]` element first (`readBlocks`): planning the
threads of one changed block must stay within the limit on queries of section 6.2. The comment of
`commentThreads.ts` that says the threads are placed "again from nothing, after the content was
replaced" is corrected.

### 3.6 The work that may still grow with the document

Two exceptions are accepted for an edit of one word or of a few lines:

1. **The line shift.** When an edit adds or removes lines, the line numbers of the blocks below it
   are shifted: one attribute write per block, with no layout read.
2. **The check of the kept blocks in `applyDelta`.** It loops over the blocks before and after the
   changed range to check that they are still in the page. It writes nothing and reads no layout.

When lines are added or removed, the blocks below have moved, so the features of 3.3 that use one of
them run on the whole document.

**Known limit.** `stabilizeLayout` (`src/page/features/scrollCore.ts`) stays as it is. It runs when
the height of the content changes, and measures the wide tables, the width mode, the sticky headings
and the table of contents again. An edit that changes the height of the page still pays for it. The
pull request body names this limit.

### 3.7 Requirements

The Driver reads `requirements/guidelines/requirements.guidelines.md` and
`requirements/guidelines/project.guidelines.md` first, and looks up every id in the current tree,
never from memory. All ids below start with `SwRS-MDOKFSTUDIO-`.

| Requirement | What to do |
| --- | --- |
| `REVIEW-044` (only the threads that differ change) | Correct two known issues this change removes: each update searches the blocks of every thread; a patch removes every comment element and places every thread again |
| `REVIEW-009` (a quote is highlighted once in its block, or a badge) | Read; must stay true; correct if it differs |
| `REVIEW-046` (a new thread is written around its passage) | Same |
| `REVIEW-047` (a thread of the document is anchored, or orphaned with its reason) | Same |
| `WORK-015` (a render updates the page in place), `WORK-020`, `REVIEW-043`, `TABLE-027` | Read; correct what differs |
| `REVIEW-026`, `REVIEW-059`, `REVIEW-060`, `REVIEW-061`, `REVIEW-070`, `REVIEW-071`, `REVIEW-076`, `PREVIEW-023`, `PREVIEW-024`, `PREVIEW-054`, `GFM-010`, `FM-005`, `FM-019`, `MYST-023` | Carried by code this change touches: read; correct what differs |
| `WORK-033`, `WORK-034`, `WORK-035` (line marker), `DIAG-009` (diagrams after a patch), `EMBED-021` (read-only controls) | Carried by the listeners of `contentReplaced`: read; correct what differs |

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
- Any change to what the reader sees of open chips, chosen tabs and open `details`.
- Step 2, CR-617, CR-619, CR-622, CR-629, CR-630 and CR-631.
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
  defect is not committed. The case must not be a `todo`: 45 cases are `todo` since pull request
  #710, and a `todo` hides a failure.

### 6.2 Counters

A test in Chromium, with edit mode on and 100 threads, changes one word in a document of 250 blocks
and in one of 1,000 blocks. The edit does not change the height of the page, and the test checks
that. The edited block holds a thread, so that planning is part of the count. The test counts, over
both passes of section 3.5:

| Counter | How |
| --- | --- |
| Elements added, removed or changed | `MutationObserver`, as in `test/page/contentPatchDeltaInChromium.test.ts:104` |
| Elements whose geometry is read | overridden `getBoundingClientRect` and `getClientRects`, as in `test/page/longPageInChromium.test.ts:79-87`, with the other layout reads the features use (`scrollWidth`, `clientWidth`). That test leaves the headings out; this one counts them |
| Elements returned by queries | overridden query methods of the document and of the content element; the sum of the elements they return, not the number of calls |

- Each of the three counters is equal within 10 % between the two sizes.
- For an edit that adds a line, the line and block attributes of the kept blocks are left out of the
  count. Question 1 asks which limit applies to that edit.
- Each counter test fails on the code before this step. The red output is kept in `evidence/`.
- A counter that is already equal before this step is reported with its figures. It is never made
  red on purpose: the test of section 6.3 is then the red proof.

The test is named in `test:breakout` (`package.json:486`), which the CI job `visual` runs with
`STUDIO_REQUIRE_CHROMIUM=1`.

### 6.3 Threads planned again

A page test says which threads are planned again after an edit, for each case of section 3.5 and for
both passes. `test/page/modules/commentThreadsUpdate.test.ts` is the place to start from.

### 6.4 State kept by position

One test per kind of state of section 3.4, each with blocks added above it: open chips, chosen tabs,
open `details`. Each test is green on the code before this step and after it, which proves that the
visible result did not change. `test/page/modules/chipToggle.test.ts` and `tabs.test.ts` are the
places to start from.

### 6.5 Duration of the CI job

On `main` at `230f888f` (run 49773002561), the job `visual` took 6 min 11 s. Rule 11 of
`.agents/guidelines/ci.guidelines.md` sets a timeout of about twice the healthy duration, 15 minutes
for this job, and never raises it to make a slow run pass. The Driver measures the job again at the
final head and reports both figures.

### 6.6 Hosts and settings

| Case | VS Code | Web (`createStudio`) |
| --- | --- | --- |
| Edit mode off | `test/page/` equality test, heavy CI | `test/host-web/` equality test |
| Edit mode on | `test/page/` equality test, heavy CI | `test/host-web/` equality test |
| Built-in PlantUML | `test/page/` equality test, heavy CI | `test/host-web/` equality test |
| PlantUML JAR | existing integration tests | not available |
| `incrementalUpdates` off | existing tests | existing tests |

### 6.7 Gates

- `just check`, `just requirements-lint`, `just security-scan` and `just preflight` are green.
- No visual reference image changed.
- `gh workflow run ci.yml --ref <branch> -f heavy=true` is green at the final head. Its URL is in
  the evidence.

## 7. Questions for the Chief of Staff

The five questions of the previous version are answered and applied above. Two points remain. Each
comes with a recommendation, which is not a decision.

1. **Which limit applies to an edit that adds a line?** The owner's 10 % limit is for a one-word
   edit. CR-614 also counts an added line, without the line and block attributes of the kept blocks.
   But an added line moves every block below it, so by the definition of "moved" the table of
   contents, the sticky headings and others run on the whole document, and their counts may grow.
   Recommended: hold the added line to 10 % for the elements added, removed or changed only, and
   report its other two counts without a limit.
2. **Where does the work that already runs only on a condition go?** The grill did not name it, and
   each item queries the whole document when it runs:
   - `motion.glow`, only when the message carries `updatedRanges` (a change from outside the preview,
     an undo or a redo);
   - the focus given back to a radio option (`keepRadioFocus`), only when one had the focus;
   - the block selection and block moves resumed after the patch, only when one was pending.

   Recommended: add them to the table of 3.3 with these conditions and leave their code unchanged.
   The counter test then uses a patch that meets none of them.
