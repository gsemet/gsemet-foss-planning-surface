# Change Specification: make each edit cost only the block it changes

Priority P1. Destination: running batch batch-15, after CR-613 `pr-706`.

Points marked **(proposal)** are not decisions of the owner. They are the spec-writer's, for the spec critic to check and the Chief of Staff to settle.

## 1. Goal

A writer or reviewer who changes one paragraph of a large document waits for that paragraph, not for the whole document.

- At 500 kB, every journey of the performance campaign is at or under its limit.
- At 2 MB, every journey over its limit is at least halved.
- The page after an edit is the page a full render gives. Comments, diagrams, included files, math and edit mode behave as before.

The study CR-592 (public copy: `docs/performance/2026-12-11-performance-analysis.md`) showed that every edit rendered, parsed and compared the whole page. Batch-14 (CR-600 to CR-604) and pull request #706 (CR-613) have removed part of this. This change does the rest, and only the rest.

## 2. Decisions

### Owner, 2026-12-12

| Subject | Decision |
| --- | --- |
| Priority | P1. |
| Form | Each step is checkable by a command (figures, test names, files), with no judgment left to the coder. Several change requests in an ordered series are accepted, steps 1 to 3 first. |
| Start | After CR-603 and CR-604 (both merged). It takes what they leave. |
| Left to the spec-writer, checked by the critic | The corpus of the equality test, the stop-rule margins, the split into change requests. Routine gaps are decided by the Chief of Staff. |
| Who runs it | *Replaced on 2026-12-15 by mee-Q2*: the owner, outside batch-14, in Antigravity with `gemini-4-neon`. |

### Owner, 2026-12-15

| Id | Decision |
| --- | --- |
| mee-Q1 | Runs after #706 (CR-613) merges, on a `main` that holds it. It takes only the steps #706 leaves, read from the code of #706's head and the measures of CR-613. Each step is measured before and after. |
| mee-Q2 | Run by batch-15 with the usual models, after CR-613. |
| mee-Q3 | The four related inbox items are folded into the steps below and closed when it ships (section 9). |
| Critic | A spec critic reads this specification: a large performance change across host and page, overlapping #706. |

## 3. What is done and what remains

Read at `ad9405e4` (head of #706, on `abe058dd`). CR-613 may still change this code: section 5, lot 0 checks the table again on the merged `main`.

| Step of the request | Already done | Remains |
| --- | --- | --- |
| 1. Render cache on the host | #706: `src/core/render/incrementalRender.ts` caches the render of each section-sized chunk (`splitIntoRenderChunks`). | One footnote, `{ref}`, `{numref}`, `{eq}`, link definition, `(label)=`, `:name:`, `:label:` or table-of-contents marker anywhere sends the **whole** document to the full render. CR-613 may add numbered constructs and repeated headings to that list. |
| 2. Patch planned from blocks, sanitizing per block | CR-601: no parse of the finished page. #706: `incrementalSanitize.ts` sanitizes per chunk, `contentPatchDelta.ts` sends only the changed chunks. | The host still builds and compares the whole page text before it plans the delta. The properties table refresh parses the whole recorded page. A thread-only change costs the next edit its delta. The baseline of incoming changes and the JAR PlantUML page stay whole. |
| 3. Page patch per block, highlights in changed blocks only | #706: `contentMorph.applyDelta` replaces only the changed range. | Every block of a changed section is replaced, not only the changed one. After each patch, about twenty page features and the placement of every comment thread run over the whole document. |
| 4. Comment actions post thread data only | CR-602: create, reply, resolve, reopen and delete, included files allowed. | A creation renders the document when a `conf.py` enables MyST extensions. A diagnostic on or below the first changed line also forces a render. |
| 5. Measure only the blocks near the viewport | CR-603: `src/page/features/blockLayout.ts`. #706 batches the layout reads. | Nothing to write. Its campaign figures were never taken: lot 0 takes them. |
| 6. Draw diagrams near the viewport | #706: `src/page/modules/diagramQueue.ts` draws near the viewport first, then the others in short slices. | Nothing to write unless the figures of lot 0 say so (step 6 below). |
| 7. Edit mode | CR-604: the hover restyle and the rebuild of table handles. | The toggle and the opening of a block still refresh every handle of the page. The toggles of 14 to 32 s are not explained. |

Three statements of the request are out of date: step 5 is done, the restyle of step 7 is done, and included files no longer block thread-only changes.

## 4. Figures and targets

### Measure

`just perf-campaign` opens real VS Code windows on the owner's Windows machine, unlocked and idle. It waits for a machine load under 20 % before each launch; `--no-quiet-wait` is never used. A whole campaign takes about one hour.

Each report is kept in the CR's `evidence/` (`summary.md`, `report.json` and `launches/`), with its commit. "Before" and "after" use the same machine, the same arguments, three launches and the same campaign code.

### Targets

Rule **(proposal)**: the target is the limit at 500 kB. At 2 MB it is half the study's figure, or the limit when that is higher.

| Journey (key in `report.json`) | Limit | Study 500 kB | Study 2 MB | Target 500 kB | Target 2 MB |
| --- | --- | --- | --- | --- | --- |
| First readable content (`firstContent`) | 2000 | 1149 | 2003 | 2000 | 2000 |
| Scroll (`wheelToFrame`) | 100 | 20 | 23 | 100 | 100 |
| Selection to Comment button (`releaseToButton`) | 100 | 10 | 17 | 100 | 100 |
| Comment button to compose box (`buttonToBox`) | 100 | 106 | 420 | 100 | 210 |
| Save to highlight (`saveToHighlight`) | 500 | 1605 | 5707 | 500 | 2853 |
| Edit-mode toggle (`editModeToggle`) | 100 | 176 | 695 | 100 | 347 |
| Block open (`blockOpen`) | 100 | 230 | 1281 | 100 | 640 |
| Keystroke in the preview editor (`keyToCharacter`) | 100 | 18 | 65 | 100 | 100 |
| Block commit (`commitToRender`) | 500 | 867 | 5102 | 500 | 2551 |
| Source keystroke to preview (`keyToPreview`) | 100 | 890 | 2983 | 100 | 1491 |

All values are medians in milliseconds. "Complete with every diagram" (`complete`: 2603 and 11122) has no limit: it is reported, with no target.

The author's figures in #706 (for example 2 MB end to end, 1938 to 154 ms) come from Node and headless Chromium. They are not comparable with this table and are never used as a baseline.

### Rule for running a step

A step of section 5 runs only when one of its journeys misses its target in the last measure. If all its journeys are at target, the step is skipped and the report gives the figures that justify it. Step 4 runs on the same rule, with the figures of this repository, whose `sphinx/conf.py` enables MyST extensions. Lot 0 and the equality tests always run.

### Stop rule **(proposal)**

A step is done when both conditions hold on the document and journey named in the step:

1. The pooled median drops by at least the margin of the step.
2. The slowest of the three "after" launch medians is below the fastest of the three "before" launch medians. This keeps noise from passing for a gain.

A step that misses its margin after its rounds is **reported, not merged as done**: its commits leave the branch, and the report gives the figure, its profile (`--profile`) and the step that would move it. Where a step meets its margin but the journey still misses its target, the report states the figure and the step that moves it.

A step also fails when another journey gets slower: its pooled median rises by more than 10 % and the launches do not overlap.

## 5. What changes

### Split **(proposal)**

| Part | Content | Order |
| --- | --- | --- |
| A, this CR | Lot 0, steps 1, 2 and 3 | first |
| B, a second CR | Step 4, comments | after A |
| C, a third CR | Steps 7 and 6, edit mode and diagrams | after A, independent of B |

Each part is one pull request with its own before and after figures. The "before" of B and C is a `main` that holds A. One commit per step, so that a step can be measured and withdrawn alone.

### Lot 0. Measure first, and prove equality

**0.1 Campaign additions.** They are committed first, before any product change, so that "before" and "after" run the same campaign code. Files: `test/integration/perfComplex.ts`, `perfCampaign.ts`, `perfCampaignReport.ts`, `test/probe/perfComplexDocument.ts`; tests in `test/build/perfCampaign.test.ts` and `test/build/perfComplexDocument.test.ts`.

- A document `references` (500 kB mix, plus a footnote, a labelled section, a `{ref}`, a link definition and a numbered figure in each tenth section). It is asked by name and added to the table in the file header. The five existing documents keep their SHA-256.
- A journey `thread`: the time from the click on Reply, Resolve, Reopen and Delete to the change shown, each with a limit of 500 ms, as for Save **(proposal)**.
- The leaving toggle reported apart: key `editModeLeave`, the last value of the `type` journey, after three commits. Today it is lost in the median of `editModeToggle`.
- An option `--profile-commits <n>` (default 1, as today), passed to `type` in `profiles()`. Today the profile run makes one commit and cannot reproduce the long toggle.

The "Performance campaign" section of `CONTRIBUTING.md` describes them.

**0.2 Baseline.** On `main` with CR-613 plus 0.1 only:

```text
just perf-campaign --document 500k,2m,comments,diagrams,references
```

The report compares it with section 4, marks each step "runs" or "skipped", and checks the table of section 3 against the merged code. If CR-613's `evidence/` holds an "after" campaign, it is quoted beside this baseline, never in its place, because its campaign code differs.

**0.3 Equality of the final page.** One corpus, shared by two tests, in a new `test/page/editEqualityCorpus.ts`:

- `test/page/editEqualityInChromium.test.ts`: the preview page as the VS Code panel shows it;
- `test/host-web/editEqualityInChromium.test.ts`: the same through `createStudio`, with the helpers of `test/host-web/hostPage.ts`.

Both are added to the `test:breakout` list of `package.json`, which CI already runs with `STUDIO_REQUIRE_CHROMIUM=1`. No CI job is added.

For each document and each edit, the page that took the edit is compared with a page freshly loaded with the new text: the HTML of `#sphinx-myst-preview-content` (reuse `contentOf` and `firstDifference` of `test/page/threadChangeHelpers.ts`), the comment highlights (thread, text and position), the diagnostics shown, and the edit handles with edit mode on. The test uses warm caches: edits follow one another without clearing them.

Documents **(proposal)**, each over 16,384 characters and 120 lines, so that the incremental path can run:

| Document | Holds |
| --- | --- |
| Blocks | Headings (repeated titles included), paragraphs, nested, task and radio lists, quotes, tables, code, admonitions, grids, tab sets, definition lists, aligned figures, raw HTML, runs of blank lines |
| References | Footnotes, labels, `{ref}`, `{numref}`, `{eq}`, link definitions, a table of contents, numbered figures, tables and equations |
| Included files | Two `{include}`, one with a heading; the edit is made above, below and in the included file |
| Diagnostics | A missing image and an unknown directive, above and below the edit |
| Math | Inline and display math, two styles |
| Comments | Threads on a paragraph, in a table cell, in a list, resolved, orphaned, and two threads on a quote that occurs twice |
| Diagrams | Mermaid, PlantUML (built-in engine), Vega-Lite, draw.io |
| Shipped files | `docs/how-we-test.md` (no reference construct) and `docs/user/review-comments.md` (reference constructs), read at the head under test |

Edits: replace a word; insert and delete a line; insert and delete a block; split and join a paragraph; add and remove a heading; change the frontmatter; add and remove one construct of "References"; each in the first, a middle and the last section. After each family, undo brings back the first page.

Each case states whether the incremental path must be taken, and fails when it was not: a silent full render would make the comparison empty. The proof that the test can fail is kept in `evidence/`: one deliberate defect per step, with the red output, not committed.

**0.4 Counters.** Time is too noisy for a unit test, so each step also has a count that must not grow with the document. The test makes the same one-word edit in a document of 250 blocks and in one of 1,000 blocks, and compares the counts. They are named in each step.

### Step 1. One reference no longer costs the whole document

Files: `src/core/render/incrementalRender.ts`, `mystRenderer.ts`, and the cache key of `src/core/security/incrementalSanitize.ts` if needed.

- `splitIntoRenderChunks` no longer returns `undefined` for a whole document because of one of these constructs, taken in this order: labels and references (`(label)=`, `:name:`, `:label:`, `{ref}`, `{numref}`, `{eq}`), link definitions, constructs numbered across the document and repeated headings (if CR-613 sent them to the full render), footnotes, table-of-contents markers.
- What a chunk takes from the rest of the document (definitions, label targets, the counts before it) is computed once per render and passed to its render. Its digest is part of the cache key of the chunks that use it, and only of those.
- A construct whose case in the "References" document is not equal keeps the full render. The pull request lists these constructs.
- Unclosed constructs and the include budget keep the full render.

Counter: the characters given to the chunk renderer for a one-word edit, at 250 and at 1,000 blocks: equal within 10 %.
Margin: `keyToPreview` on `references`, at least **50 %**. Command: `just perf-campaign --document references --journey live,type`.
This step's target is the 500 kB target of section 4, applied to `references`.

### Step 2. The host handles only what changed

Files: `src/session/features/rendering.ts` (`updatePreview`), `src/session/webview.ts`, `src/core/preview/contentPatch.ts`, `contentPatchDelta.ts`, `src/core/frontmatter/propertiesTable.ts`, `src/session/features/frontmatter.ts`, `threadChanges.ts`, `baselineDiff.ts`.

- `updatePreview` plans the delta first, from the chunks and the key of the page shell. `planContentPatch`, which reads the two whole pages, runs only when there is no delta.
- The text of the whole page is built only when something reads it: a load of the panel, a full patch, an export. The record of the page keeps its parts (shell, properties table, chunks).
- `replacePropertiesTableEdits` finds the table from the description of the record (it is the first child of the content) instead of parsing the page. It parses only a page without a description. The record's `propertiesTableHtml` follows the new table, which `patchPropertiesTable` does not do today.
- After a thread-only change, the next edit gets a delta again: the record is brought to the new text instead of staying `outdated`.
- The baseline of the incoming changes (`baselineDiff.ts`) goes through the chunks, and takes the content from the parts of the page instead of `extractMainContent`.
- Not changed: the page with diagrams of the PlantUML JAR engine, which stays planned by parse. The report gives its figure.

Counters: page parses per keystroke and per frontmatter refresh are **0** (`src/core/preview/pageParseCounter.ts`, extended to the frontmatter parse it leaves out today). Characters posted to the page for a one-word edit, at 250 and at 1,000 blocks: equal within 10 %.
Margin: `keyToPreview` on `2m`, at least **20 %**. Command: `just perf-campaign --document 500k,2m --journey live,type`.

### Step 3. The page touches only the changed blocks

Files: `src/page/modules/contentMorph.ts`, `src/page/features/contentPatch.ts` (`applyAcceptedPatch`, `initializeContent`), `src/page/modules/commentPlan.ts`, `commentPlacements.ts`, `commentThreads.ts`, and the features `initializeContent` calls.

- Inside the changed range, `applyDelta` keeps the blocks whose content is equal and replaces the others. It compares by a hash of the block without its line numbers, not by the `outerHTML` of every node of the page.
- `applyDelta` returns the blocks added and removed. `initializeContent({ restore: true })` passes them to the features, which treat these blocks only: edit handles, insert points, blank lines, link hints, figure sizes, colours, images, tabs, inline threads, wide tables, `details`.
- What depends on the whole document (table of contents, heading folds, sticky headings, find, incoming changes, width mode) runs only when a block it uses was added, removed or moved.
- Comment highlights: a thread is planned again only when its block changed, when it was not placed, or when a changed block holds or held its quote. The others keep their marks.
- When lines are added or removed, the line numbers of the blocks below are still shifted: this is one attribute write per block, with no layout read. It is the only work allowed to grow with the document.

Counter, in Chromium, with edit mode on and 100 threads: elements added, removed or changed (`MutationObserver`) and elements whose geometry is read, for a one-word edit, at 250 and at 1,000 blocks: equal within 10 %. For an added line, the line and block attributes of kept blocks are left out of the count.
Margin: `commitToRender` on `2m`, at least **20 %**. Command: `just perf-campaign --document 500k,2m,comments --journey live,type,comment`.

### Step 4. Comment actions do not render the document

Files: `src/session/features/threadChanges.ts`, `src/core/comments/inFilePlacement.ts`, and the callers of `planNewThread` (`src/session/features/comments.ts`, `imageComments.ts`, `src/core/comments/inFileMove.ts`).

- The placement check of a new comment renders with what the shown page was rendered with: the MyST extensions of the `conf.py`, the included files and the source path. The check `enabledMystExtensionsFor` in `send()` is then removed, and a creation under such a `conf.py` is applied in place.
- The check no longer renders the whole document twice: both renders use the chunk cache of #706.
- `diagnosticsStay` no longer refuses a diagnostic on or below the first changed line. Its line is shifted with the text, in the status region of the page and in the Problems panel. A diagnostic **inside** the lines the action writes still renders.
- Reply, resolve, reopen and delete are measured by the journey `thread`. Their code changes only if a figure misses its limit.
- These cases keep the render: a whole-list selection, a raw HTML table, the move of an orphan, a delete next to a list, quote or code block, a marker that touches list text, undo and redo, inline thread chips, a hidden panel, a refusal of the page.

Counter: renders per action are **0** for the five actions, with and without a `conf.py` that enables extensions, with a diagnostic above and below (`test/session/threadChangeSession.test.ts`).
Equality: `test/page/threadChangeInChromium.test.ts` gains the creation with extensions on and the shifted diagnostic, and the comments document of 0.3 proves the same in the web host.
Margin: `saveToHighlight` on `2m`, at least **40 %**. Command: `just perf-campaign --document 500k,2m,comments --journey comment,thread`. (CR-602 measured 4111 ms with the `conf.py` of this repository and 1578 ms without it.)

### Step 7. Edit mode

Files: `src/page/features/editMode.ts` (`applyEditMode`, `openMappedEditor`), `tableRowMove.ts`, `listItemMove.ts`, `insertPoints.ts`, `blankLines.ts`, `blockEditor.ts`.

**7.1 Explain the long toggle, before any change.** The toggles of 13.9 and 32.2 s were measured before CR-600, which removed a page reload after a commit. They may be gone.

1. Read `editModeLeave` in the baseline: three launches on `2m`.
2. If no launch exceeds 1000 ms, run once more with `--launches 5 --document 2m --journey type`. If none exceeds it, the point is closed as not reproduced, with the eight figures.
3. Otherwise run `--profile --profile-commits 3` and name, from the profile, the function that holds the time. A test that fails on the current code reproduces the cause; the fix comes after it.

**7.2 Toggle and block open.**

- Entering or leaving edit mode writes the mode attribute and shows or hides the handles by CSS. The handles of a block are built when the block comes near the viewport (the zone of `blockLayout.ts`), and stay until the block changes.
- A keyboard user reaches the same handles in the same order as today. If a handle must exist for this, it is built for its block when the focus reaches it.
- Opening a block prepares the editor of that block only.

Counter, in Chromium: elements added or changed by a toggle and by a block open, at 250 and at 1,000 blocks: equal within 10 %.
Margins on `2m`: `editModeToggle` and `blockOpen`, at least **30 %** each. Command: `just perf-campaign --document 500k,2m --journey type`.
Last condition: no `editModeLeave` over 1000 ms in the "after" launches.

### Step 6. Diagrams

#706 already draws near the viewport first. It still draws every diagram in the end, so that an export, a print or a search is complete, and this change keeps that.

The step runs only if `buttonToBox` or `firstContent` misses its target on `diagrams` or `2m`. File: `src/page/modules/diagramQueue.ts`. The only change is then that the drawing of far diagrams pauses while the reader acts (pointer, key, open compose box or editor) and resumes after. `studio:flush-diagrams` and `beforeprint` still draw everything at once.

Counter: no far diagram starts between a click on Comment and the compose box (`test/page/modules/diagramQueue.test.ts`).
Margin: `buttonToBox` on `diagrams`, at least **30 %**. Command: `just perf-campaign --document diagrams --journey open,comment`.

## 6. Rules for every part

- **Requirements.** Read `requirements/guidelines/requirements.guidelines.md` and `project.guidelines.md` first. The behaviour that changes is in `SwRS-MDOKFSTUDIO-LIFE-069` (content patch), `LIFE-119` (measured zone), `REVIEW-257` (thread-only changes), `REVIEW-223` and `REVIEW-224`, `DIAG-009`, `BLOCK-290` and `TABLE-127`. Each is read against the new code and corrected where it differs. The equality of 0.3 gets one scenario in `LIFE-069`. New requirements are made with `okfreq new`, `proposed`. New files get `@implements_req` and `@tests_req` markers at the code concerned. Then `just requirements-update` and an entry in `requirements/tiers/log.md`.
- **Tests.** Each counter test fails on the code before its step; the red output is kept in `evidence/`. No existing test is weakened.
- **Security.** The equality tests of CR-613 between the incremental and the full sanitizer stay green, and gain the constructs of step 1. `just security-scan` is green.
- **Limits.** No maximum of `PERF_KPIS` (`test/shared/perfKpi.ts`) is raised. No dependency is added. Files stay at 800 lines in `src/` and 1500 in `test/`: `tableRowMove.ts` (739) and `blockEditor.ts` (693) have little room.
- **Changelog.** One `perf:` line per part, with the measured before and after figures of `just perf-campaign`, never those of a test.
- **Writing skill.** No rendered syntax changes, so `skills/` is not touched.

## 7. Evidence

| # | What | Proof |
| --- | --- | --- |
| 1 | Baseline and choice of the steps | Report of 0.2 and its table "runs / skipped" |
| 2 | Gain of each step | Before and after campaign reports, with the two conditions of the stop rule computed from `launches/*.json` |
| 3 | Goal | The table of section 4 with a column "after", for 500 kB and 2 MB. Each missed target has its figure and the step that moves it |
| 4 | Same page as a full render | The two `editEqualityInChromium` tests, green, with the red output of one deliberate defect per step |
| 5 | Cost follows the block | The counter tests, red before and green after |
| 6 | Nothing else moved | `just check`, `just requirements-lint`, `just security-scan`, `just preflight`. No visual reference image changed |
| 7 | Real VS Code | `gh workflow run ci.yml --ref <branch> -f heavy=true` at the final head: integration, acceptance, stress and perf green, with the URL of the run |

### Hosts and settings

Each line is proven, not deduced from another.

| Case | VS Code | Web host |
| --- | --- | --- |
| Edit, edit mode off and on | `test/page/` equality test, heavy CI, campaign | `test/host-web/` equality test |
| Comment actions, no `conf.py` | `threadChangeInChromium`, session test | `test/host-web/` equality test |
| Comment actions, `conf.py` with extensions | session test, campaign in this repository | `test/host-web/` equality test if this host reads a `conf.py`; otherwise the report says so, with the code that shows it |
| PlantUML, built-in engine (default) | equality test, campaign | `test/host-web/` equality test |
| PlantUML, JAR engine | existing integration tests; figure reported | not available in this host |
| Incremental updates off (`incrementalUpdates`) | existing tests stay green | existing tests stay green |

**What cannot be proven before a run.** The campaign figures need the owner's machine, unlocked and idle: no CI job measures these documents. The campaign does not measure the web host, which gets the equality and the counters only. The heavy jobs run only on dispatch.

## 8. Out of scope

- A new CI job, or a change to the `perf` gate.
- Leaving diagrams undrawn.
- The incremental path for the PlantUML JAR engine.
- The comment actions listed as "keep the render" in step 4.
- Storage of the threads in the file.
- `docs/performance/2026-12-11-performance-analysis.md`: it is a dated record and stays as it is.
- The release and its notes, and the renumbering of the requirements (CR-101).

## 9. Inbox items folded in

They are closed when the part that holds them ships, with a link to its pull request. If their step is skipped or misses its margin, they are closed with the figure that says why.

| Inbox item | Step | Part |
| --- | --- | --- |
| `make-a-page-patch-cost-follow-the-change` | 3 | A |
| `draw-diagrams-when-they-come-near-the-vi` | 6, mostly done by #706 | C |
| `open-a-block-and-toggle-edit-mode-under-` | 7.2 | C |
| `find-why-leaving-edit-mode-can-take-14-t` | 7.1 | C |

## 10. Questions for the Chief of Staff

1. **Split.** Three change requests (A, then B and C), or one with the steps as rounds? Recommended: three. A alone already covers host and page, and one pull request of everything could not be reviewed or withdrawn step by step. B and C then need their own CR folders.
2. **Targets at 2 MB.** Is "half the study's figure, or the limit when that is higher" right? The study's figures predate batch-14 and #706. Recommended: yes. They are the figures the request was written from; halving again from a faster `main` would ask for more than it wanted.
3. **Margins and noise rule.** 50 % (step 1), 20 % (2 and 3), 40 % (4), 30 % (6 and 7), and launches that do not overlap. No figure after CR-603, CR-604 and #706 exists yet, so a margin may prove too high for a step whose journey is already fast. Recommended: keep them, and let the Chief of Staff adjust them once, after the baseline and before the first step.
4. **Machine time.** When may the campaign use the owner's machine? Count about an hour for the baseline and up to an hour for each step that runs.
5. **Order with CR-101.** It renumbers about 1,260 files right after CR-613, and this change edits requirements and markers. Recommended: CR-101 first if it is ready to merge when CR-613 lands, otherwise after part A; never both at once.
6. **A limit for reply, resolve, reopen and delete.** The study set none. Recommended: 500 ms, as for Save.
7. **A possible defect in #706, to pass to CR-613.** Found by reading, not run. `patchPropertiesTable` (`src/session/features/frontmatter.ts`) updates the recorded page but not its `propertiesTableHtml`, which `planContentPatchDelta` compares. A later render whose table equals the old value could then send a delta that leaves the newer table on the page. Should CR-613 test it? Otherwise step 2 corrects it, if that step runs.
