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

The code was read at `230f888f`. Step 2, CR-619 and other changes merge first, so the Driver reads
it again on the branch the change starts from. Line numbers below are those of `230f888f`.

## 1. Goal

Someone who changes one word of a large document causes work for the block that holds the word, not
for the whole document. The page after the edit is the page a full render gives.

Nothing new is visible: no command, setting, message to the user or card is added or changed. No
gain of speed or memory is claimed.

## 2. Order and conditions

- The change starts after step 2 (`part-a-steps-2-and-3`), CR-619, the radio fix
  (`radio-aria-owns-stale`), CR-622 and CR-630 are merged, and before CR-629.
- It never runs beside another Driver on `src/page/modules/contentMorph.ts`.
- It runs without a measured campaign. The proof is the counters of section 6. The 20 % margin on
  `commitToRender` and `just perf-campaign` are not run here: they need the owner's idle machine.

## 3. What changes

### 3.1 The delta says which blocks were added and removed

Today `applyDelta` (`src/page/modules/contentMorph.ts`) already pairs the blocks of the changed
range by a hash without line numbers, keeps the equal ones, and returns `freshElements`.

1. `applyDelta` also returns the blocks it removed.
2. `applyAcceptedPatch` (`src/page/features/contentPatch.ts`) passes the added and the removed
   blocks to `initializeContent({ restore: true })`, which gives them to the features.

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
| Comment chips | `chipToggle.apply`, which queries every `.okf-comment` today |
| Tabs | `tabs.apply` |
| Inline threads | `inlineThreads.apply` (`inlineThread.ts`) |
| Wide tables | `scroll.markWideTables` |
| Listeners of `details` | the `details` scan at the end of `initializeContent` |

CR-619 changes the edit handles, the insert points and the blank lines first. This change applies to
its result and keeps its placement near the viewport.

### 3.3 Features treated document-wide, only when a block they use changed

"Changed" means that such a block was added, removed or moved, or that the feature's own input
changed. In every other case the feature does nothing after the patch.

| Feature | What makes it run |
| --- | --- |
| Table of contents (`tocColumn.refresh`) | a heading, or a list item when the table lists them |
| Heading folds (`headingFold.apply`) | a heading, or a block of a folded section |
| Sticky headings (`updateStickyHeadings`) | a heading |
| Find (`find.refresh`) | any added or removed block, while the find bar is open |
| Incoming changes (`incomingChanges.apply`) | a marked block, or new ranges |
| Width mode (`widthMode.update`) | a wide element |
| Side by side (`sideBySide.apply`) | any added, removed or moved block, while the mode or a card is open |
| Warning banner (`warningBanner.update`) | the diagnostics of the status region; it reads no block |
| First clearance (`firstClearance.update`) | the properties table, the first block or its insert button |
| Description and frontmatter visibility | the properties table |
| Open state of `details`, saved and restored around the patch (`contentPatch.ts:54`) | a `details` |

Every feature named by the grill is in one of the two tables. Work the grill did not name is in
question 1.

### 3.4 Which comment threads are planned again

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
thread gives. The comment of `commentThreads.ts` that says the threads are placed "again from
nothing, after the content was replaced" is corrected.

### 3.5 The work that may still grow with the document

When an edit adds or removes lines, the line numbers of the blocks below it are still shifted: one
attribute write per block, with no layout read. It is the only work allowed to grow.

### 3.6 Requirements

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

A new requirement is made with `okfreq new`, as `proposed`. `@implements_req` and `@tests_req`
markers move with the code. `just requirements-update` runs, and `requirements/tiers/log.md` gets a
dated entry.

### 3.7 Changelog, pull request and inbox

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
- A file stays under 800 lines in `src/` and 1,500 in `test/`. `tableRowMove.ts` is already at 739
  and `commentThreads.ts` at 694.

## 5. Out of scope

- The measured campaign and its figures; the `perf` gate.
- Step 2, CR-617, CR-619, CR-622, CR-629, CR-630, and the stale `aria-owns` of radio buttons.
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
and in one of 1,000 blocks. It counts, over both passes of section 3.4:

| Counter | How |
| --- | --- |
| Elements added, removed or changed | `MutationObserver`, as in `test/page/contentPatchDeltaInChromium.test.ts:104` |
| Elements whose geometry is read | overridden `getBoundingClientRect` and `getClientRects`, as in `test/page/longPageInChromium.test.ts:79-87`, with the other layout reads the features use (`scrollWidth`, `clientWidth`) |
| Queries of the whole document | overridden query methods of the document and of the content element (see question 3) |

- The first two counters are equal within 10 % between the two sizes.
- For an edit that adds a line, the line and block attributes of the kept blocks are left out of the
  count.
- Each counter test fails on the code before this step. The red output is kept in `evidence/`.
- A counter that is already equal before this step is reported with its figures. It is never made
  red on purpose: the test of section 6.3 is then the red proof.

The test is named in `test:breakout` (`package.json:486`), which the CI job `visual` runs with
`STUDIO_REQUIRE_CHROMIUM=1`.

### 6.3 Threads planned again

A page test says which threads are planned again after an edit, for each case of section 3.4 and for
both passes. `test/page/modules/commentThreadsUpdate.test.ts` is the place to start from.

### 6.4 Duration of the CI job

On `main` at `230f888f` (run 49773002561), the job `visual` took 6 min 11 s. Rule 11 of
`.agents/guidelines/ci.guidelines.md` sets a timeout of about twice the healthy duration, 15 minutes
for this job, and never raises it to make a slow run pass. The Driver measures the job again at the
final head and reports both figures.

### 6.5 Hosts and settings

| Case | VS Code | Web (`createStudio`) |
| --- | --- | --- |
| Edit mode off | `test/page/` equality test, heavy CI | `test/host-web/` equality test |
| Edit mode on | `test/page/` equality test, heavy CI | `test/host-web/` equality test |
| Built-in PlantUML | `test/page/` equality test, heavy CI | `test/host-web/` equality test |
| PlantUML JAR | existing integration tests | not available |
| `incrementalUpdates` off | existing tests | existing tests |

### 6.6 Gates

- `just check`, `just requirements-lint`, `just security-scan` and `just preflight` are green.
- No visual reference image changed.
- `gh workflow run ci.yml --ref <branch> -f heavy=true` is green at the final head. Its URL is in
  the evidence.

## 7. Questions for the Chief of Staff

The answers do not settle these points. Each comes with a recommendation, which is not a decision.

1. **Where does the work that the grill did not name go?** This work also covers the whole document
   after a patch:
   - `syncAlignedFloat`, when the delta does not carry `hasAlignedFloat`;
   - the block list that `scroll.measure` rebuilds (`blockLayout.ts`);
   - the queries of `details` in `scroll.restoreState` and `stateSnapshot`;
   - the listeners of `contentReplaced`: the line marker and the diagram renderers;
   - `stabilizeLayout`, which runs when the height of the content changes, and measures the sticky
     headings, wide tables, width mode and table of contents again.

   Recommended: put the first four in the table of 3.3. Leave `stabilizeLayout` as it is, name it as
   a known limit, and count with a one-word edit that does not change the height.
2. **What happens to the state kept by position when blocks are added above?** An open chip is
   remembered by its line, the chosen tab by the position of its set, and an open `details` by its
   index. Treating only the added blocks can change what the reader sees: today an open chip closes
   when its line moves. Recommended: keep today's visible result exactly, because the goal promises
   no visible change.
3. **What does the query counter count, and what is its limit?** The 10 % limit is stated for the
   first two counters only. The number of calls does not grow with the document, so it would prove
   nothing. Recommended: count the elements these queries return, with the same 10 % limit. This
   needs question 1 settled, since any query left document-wide makes the counter grow.
4. **May the check of the kept blocks in `applyDelta` still grow?** It loops over the blocks before
   and after the changed range to check that they are still in the page. It writes nothing and reads
   no layout, but 3.5 allows only the line shift to grow. Recommended: accept it as a second named
   exception.
5. **Does "moved" include a block that only slid down the page?** If a block above grows by one line
   of text, every heading below changes its place on the screen but not in the document.
   Recommended: "moved" means a change of order or of line number. The place on the screen is the
   work of `stabilizeLayout`, as in question 1.
