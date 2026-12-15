# Change Specification: make each edit cost only the block it changes

Priority P1. Destination: running batch batch-15, after CR-613 `pr-706`.

This is part A of three. It holds lot 0 (measures and equality tests) and steps 1 to 3 of the request. Two other change requests, filed in the P1 backlog, run after it:

| Part | Folder | Content |
| --- | --- | --- |
| A | this one | Lot 0, steps 1, 2 and 3: the render, the host's work and the page patch |
| B | `comment-actions-do-not-render` | Step 4: comment actions |
| C | `edit-mode-and-diagrams-near-viewport` | Steps 7 and 6: edit mode and diagrams |

## 1. Goal

A writer or reviewer who changes one paragraph of a large document waits for that paragraph, not for the whole document.

- At 500 kB, the journeys of this part (typing in the source, committing a block) are at or under their limit.
- At 2 MB, those that are over their limit are at least halved from the study's figure, or at the limit.
- The page after an edit is the page a full render gives. Comments, diagrams, included files, math and edit mode behave as before.

The study CR-592 (public copy: `docs/performance/2026-12-11-performance-analysis.md`) showed that every edit rendered, parsed and compared the whole page. Batch-14 (CR-600 to CR-604) and pull request #706 (CR-613) have removed part of this. This change does the rest of steps 1 to 3, and only the rest.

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
| mee-Q3 | The four related inbox items are folded into the steps and closed when it ships (section 9). |
| Critic | A spec critic reads this specification: a large performance change across host and page, overlapping #706. |

### Chief of Staff, routine gaps, 2026-12-15

| Subject | Decision |
| --- | --- |
| Split | Three change requests: A, B and C, as in the table above. B and C each run after A. Each inbox item goes with the part that holds its step. |
| Targets at 2 MB | Half the study's figure, or the limit when that is higher. |
| Stop rule | Margins of 20 to 50 % by step. The before and after launches do not overlap. The Chief of Staff may adjust the margins once, after the baseline. |
| Machine time | It is the owner's to give. The Driver asks for each campaign through the Chief of Staff and waits for the answer. |
| Order with `restructure-requirements-pure-gfm-scope` (CR-101) | It goes first if it is ready when CR-613 merges, otherwise after this part. Never at the same time as this part. The same holds for the four parts of the requirement rewrite, which are chained after it: `rewrite-requirement-texts-under-the-new-` (part 1), `rewrite-requirement-texts-part-2-frontma`, `rewrite-requirement-texts-part-3-editing` and `rewrite-requirement-texts-part-4-workspa`. |
| Limit for reply, resolve, reopen and delete | 500 ms, as for Save. |
| Possible stale properties table in #706 | Passed to CR-613 by an order note. Lot 0 checks it again on the merged `main` (0.5). |

## 3. What is done and what remains

Read at `ad9405e4` (head of #706, on `abe058dd`). CR-613 may still change this code: lot 0 checks the table again on the merged `main`.

| Step of the request | Already done | Remains |
| --- | --- | --- |
| 1. Render cache on the host | #706: `src/core/render/incrementalRender.ts` caches the render of each section-sized chunk (`splitIntoRenderChunks`). | One footnote, `{ref}`, `{numref}`, `{eq}`, link definition, `(label)=`, `:name:`, `:label:` or table-of-contents marker anywhere sends the **whole** document to the full render. CR-613 may add numbered constructs and repeated headings to that list. |
| 2. Patch planned from blocks, sanitizing per block | CR-601: no parse of the finished page. #706: `incrementalSanitize.ts` sanitizes per chunk, `contentPatchDelta.ts` sends only the changed chunks. | The host still builds and compares the whole page text before it plans the delta. The properties table refresh parses the whole recorded page. A thread-only change costs the next edit its delta. The baseline of incoming changes stays whole. So does the page with diagrams of the PlantUML JAR engine, which this part leaves out (section 8). |
| 3. Page patch per block, highlights in changed blocks only | #706: `contentMorph.applyDelta` replaces only the changed range. | Every block of a changed section is replaced, not only the changed one. After each patch, about twenty page features and the placement of every comment thread run over the whole document. |
| 5. Measure only the blocks near the viewport | CR-603: `src/page/features/blockLayout.ts`. #706 batches the layout reads. | Nothing to write, in any part. Its campaign figures were never taken: lot 0 takes them. |

Step 4 is in part B, steps 6 and 7 are in part C.

## 4. Figures and targets

### Measure

`just perf-campaign` opens real VS Code windows on the owner's Windows machine, unlocked and idle. It waits for a machine load under 20 % before each launch; `--no-quiet-wait` is never used. The Driver asks for the machine time through the Chief of Staff, before each campaign.

These are all the runs, with three launches for each document:

| Run | Commit | Command | Launches |
| --- | --- | --- | --- |
| Baseline | lot 0, campaign additions only (0.1) | the command of 0.2 | 15 |
| Step 1, before and after | the commit before step 1, then step 1 | the command of step 1 | 3 + 3 |
| Step 2, before and after | the commit before step 2, then step 2 | the command of step 2 | 6 + 6 |
| Step 3, before and after | the commit before step 3, then step 3 | the command of step 3 | 9 + 9 |
| Final full run | the last commit of the branch that changes `src/` | the command of 0.2 | 15 |

That is 66 launches when the three steps run. A skipped step has no run. A step measured again after another round adds its "after" run, and `--profile` adds one launch for each document that has a journey over its limit. The request to the owner counts all of them. This specification gives no duration: `report.json` holds the seconds and the wait of each launch, and the Driver estimates the next runs from the baseline's report.

Each report is kept in the CR's `evidence/` (`summary.md`, `report.json` and `launches/`), with its commit. "Before" and "after" use the same machine, the same arguments, three launches and the same campaign code. The "before" of a step is its own command at the commit before it, never the baseline, whose arguments differ. The final full run is compared with the baseline: it fills the column "after" of the table below.

### Targets

The target is the limit at 500 kB. At 2 MB it is half the study's figure, or the limit when that is higher.

| Journey (key in `report.json`) | Moved by | Limit | Study 500 kB | Study 2 MB | Target 500 kB | Target 2 MB |
| --- | --- | --- | --- | --- | --- | --- |
| Source keystroke to preview (`keyToPreview`) | steps 1, 2 and 3 | 100 | 890 | 2983 | 100 | 1491 |
| Block commit (`commitToRender`) | step 3 | 500 | 867 | 5102 | 500 | 2551 |
| Save to highlight (`saveToHighlight`) | part B | 500 | 1605 | 5707 | 500 | 2853 |
| Edit-mode toggle (`editModeToggle`) | part C | 100 | 176 | 695 | 100 | 347 |
| Block open (`blockOpen`) | part C | 100 | 230 | 1281 | 100 | 640 |
| Comment button to compose box (`buttonToBox`) | part C | 100 | 106 | 420 | 100 | 210 |
| First readable content (`firstContent`) | part C | 2000 | 1149 | 2003 | 2000 | 2000 |
| Scroll (`wheelToFrame`) | none, must not get slower | 100 | 20 | 23 | 100 | 100 |
| Selection to Comment button (`releaseToButton`) | none, must not get slower | 100 | 10 | 17 | 100 | 100 |
| Keystroke in the preview editor (`keyToCharacter`) | none, must not get slower | 100 | 18 | 65 | 100 | 100 |

All values are medians in milliseconds. "Complete with every diagram" (`complete`: 2603 and 11122) has no limit: it is reported, with no target.

The author's figures in #706 (for example 2 MB end to end, 1938 to 154 ms) come from Node and headless Chromium. They are not comparable with this table and are never used as a baseline.

### Rule for running a step

The journey of step 1 and of step 2 is `keyToPreview`. Step 3 has two, `keyToPreview` and `commitToRender`: it runs when either misses its target. A step runs only when a journey of its own misses its target, at 500 kB or at 2 MB, in the last measure. Otherwise it is skipped and the report gives the figures that justify it. Step 1 is judged on the document `references` alone. Lot 0 always runs and always ships, whatever happens to the steps: parts B and C need it.

### Stop rule

A step is done when both conditions hold on the document and journey named in the step:

1. The pooled median drops by at least the margin of the step.
2. The slowest of the three "after" launch medians is below the fastest of the three "before" launch medians. This keeps noise from passing for a gain.

The Chief of Staff may adjust the margins once, after the baseline and before the first step. The report then gives both values.

A step that misses its margin after its rounds is **reported, not merged as done**: its commits leave the branch, and the report gives the figure, its profile (`--profile`) and the step that would move it. Where a step meets its margin but the journey still misses its target, the report states the figure and the step that moves it.

When the steps that ran meet their margins and a target of this part is still missed, this part ships with its figures, and a follow-up change request is filed for the missed target.

A step also fails when another journey gets slower: its pooled median rises by more than 10 % and the launches do not overlap. The command of each step therefore includes the journeys of the rows "must not get slower" that the step can affect. The final full run applies the same rule to every journey, against the baseline.

## 5. What changes

One pull request, one commit per step, so that a step can be measured and withdrawn alone.

### Lot 0. Measure first, and prove equality

**0.1 Campaign additions.** They are committed first, before any product change, so that "before" and "after" run the same campaign code. They also serve parts B and C. Files: `test/integration/perfComplex.ts`, `perfCampaign.ts`, `perfCampaignReport.ts`, `test/probe/perfComplexDocument.ts`; tests in `test/build/perfCampaign.test.ts` and `test/build/perfComplexDocument.test.ts`.

- A document `references` (500 kB mix, plus a footnote, a labelled section, a `{ref}`, a link definition and a numbered figure in each tenth section). It is asked by name and added to the table in the file header. The five existing documents keep their SHA-256.
- A journey `thread`: the time from the click on Reply, Resolve, Reopen and Delete to the change shown, each with a limit of 500 ms, as for Save.
- The leaving toggle reported apart: key `editModeLeave`, the last value of the `type` journey, after three commits. Today it is lost in the median of `editModeToggle`.
- An option `--profile-commits <n>` (default 1, as today), passed to `type` in `profiles()`. Today the profile run makes one commit and cannot reproduce the long toggle.

The "Performance campaign" section of `CONTRIBUTING.md` describes them.

**0.2 Baseline.** On `main` with CR-613 plus 0.1 only:

```text
just perf-campaign --document 500k,2m,comments,diagrams,references
```

The report compares it with section 4, marks each of steps 1 to 3 "runs" or "skipped", and checks the table of section 3 against the merged code. If CR-613's `evidence/` holds an "after" campaign, it is quoted beside this baseline, never in its place, because its campaign code differs.

**0.3 Equality of the final page.** One corpus, shared by two tests, in a new `test/page/editEqualityCorpus.ts`:

- `test/page/editEqualityInChromium.test.ts`: the preview page as the VS Code panel shows it;
- `test/host-web/editEqualityInChromium.test.ts`: the same through `createStudio`, with the helpers of `test/host-web/hostPage.ts` and `mode: "readwrite"`, the only mode with edit mode.

Both are added to the `test:breakout` list of `package.json`, which CI already runs with `STUDIO_REQUIRE_CHROMIUM=1`. No CI job is added.

For each document and each edit, the page that took the edit is compared with a page freshly loaded with the new text: the HTML of `#sphinx-myst-preview-content` (reuse `contentOf` and `firstDifference` of `test/page/threadChangeHelpers.ts`), the comment highlights (thread, text and position), the diagnostics shown, and the edit handles with edit mode on. The test uses warm caches: edits follow one another without clearing them.

Each document is over 16,384 characters and 120 lines, so that the incremental path can run:

| Document | Holds |
| --- | --- |
| Blocks | Headings (repeated titles included), paragraphs, nested, task and radio lists, quotes, tables, code, admonitions, grids, tab sets, definition lists, aligned figures, raw HTML, runs of blank lines |
| References | Footnotes, labels, `{ref}`, `{numref}`, `{eq}`, link definitions, a table of contents, numbered figures, tables and equations. One variant of the document for each construct, because a single construct that keeps the full render sends the whole document to it |
| Included files | Two `{include}`, one with a heading; the edit is made above, below and in the included file |
| Diagnostics | A missing image and an unknown directive, above and below the edit |
| Math | Inline and display math, two styles |
| Comments | Threads stored in the Markdown of the document (`okf:comment-start` markers), so that both hosts read the same ones: on a paragraph, in a table cell, in a list, resolved, orphaned, and two threads on a quote that occurs twice |
| Diagrams | Mermaid, PlantUML (built-in engine), Vega-Lite, draw.io |
| Shipped files | `docs/how-we-test.md` (no reference construct) and `docs/user/review-comments.md` (footnote syntax inside code, which the detector counts as a footnote today), read at the head under test |

Edits: replace a word; insert and delete a line; insert and delete a block; split and join a paragraph; add and remove a heading; change the frontmatter; add and remove one construct of "References"; each in the first, a middle and the last section. After each family, undo brings back the first page.

Each case states which path must be taken, incremental or full render, and fails when the other one was: a silent full render would make the comparison empty.

- The cases of "References", and the edits that add one of its constructs to another document, are committed by lot 0 as "full render expected", which is what the code does then. The commit of step 1 changes the expectation, construct by construct, for those it moves to the incremental path.
- The cases of "Shipped files" write no expectation by hand, because these files change: the test computes it from the detector, `splitIntoRenderChunks`, on the text under test (`undefined` means full render).
- Every other case has its expected path written in the corpus.

The proof that the test can fail is kept in `evidence/`: one deliberate defect per step, with the red output, not committed.

**0.4 Counters.** Time is too noisy for a unit test, so each step also has a count that must not grow with the document. The test makes the same one-word edit in a document of 250 blocks and in one of 1,000 blocks, and compares the counts. They are named in each step.

**0.5 Properties table.** Found by reading, not run: `patchPropertiesTable` (`src/session/features/frontmatter.ts`) updates the recorded page but not its `propertiesTableHtml`, which `planContentPatchDelta` compares. A later render whose table equals the old value could then send a delta that leaves the newer table on the page. CR-613 has an order to test it and fix it if it is real.

On the merged `main`, lot 0 looks for the test CR-613 added and runs it. If there is none, it adds one to `test/session/`: refresh the properties table, then render a text whose table equals the old value, and compare the table shown with the one of a full render. If that test is red, the defect is fixed in this part, in a commit of its own after the baseline, even when step 2 is skipped.

### Step 1. One reference no longer costs the whole document

Files: `src/core/render/incrementalRender.ts`, `mystRenderer.ts`, and the cache key of `src/core/security/incrementalSanitize.ts` if needed.

- `splitIntoRenderChunks` no longer returns `undefined` for a whole document because of one of these constructs, taken in this order: labels and references (`(label)=`, `:name:`, `:label:`, `{ref}`, `{numref}`, `{eq}`), link definitions, constructs numbered across the document and repeated headings (if CR-613 sent them to the full render), footnotes, table-of-contents markers.
- What a chunk takes from the rest of the document (definitions, label targets, the counts before it) is computed once per render and passed to its render. Its digest is part of the cache key of the chunks that use it, and only of those.
- A construct whose case in the "References" document is not equal keeps the full render, and its case keeps "full render expected". The others change to "incremental path expected" in this step's commit. The pull request lists the constructs that keep the full render.
- Unclosed constructs and the include budget keep the full render.

Counter: the characters given to the chunk renderer for a one-word edit, at 250 and at 1,000 blocks: equal within 10 %.
Margin: `keyToPreview` on `references`, at least **50 %**. Command, before and after: `just perf-campaign --document references --journey open,type,live`.
This step's target is the 500 kB target of section 4, applied to `references`.

### Step 2. The host handles only what changed

Files: `src/session/features/rendering.ts` (`updatePreview`), `src/session/webview.ts`, `src/core/preview/contentPatch.ts`, `contentPatchDelta.ts`, `src/core/frontmatter/propertiesTable.ts`, `src/session/features/frontmatter.ts`, `threadChanges.ts`, `baselineDiff.ts`.

- `updatePreview` plans the delta first, from the chunks and the key of the page shell. `planContentPatch`, which reads the two whole pages, runs only when there is no delta.
- The text of the whole page is built only when something reads it: a load of the panel, a full patch, an export. The record of the page keeps its parts (shell, properties table, chunks).
- `replacePropertiesTableEdits` finds the table from the description of the record (it is the first child of the content) instead of parsing the page. It parses only a page without a description. The record's `propertiesTableHtml` follows the new table.
- After a thread-only change, the next edit gets a delta again: the record is brought to the new text instead of staying `outdated`.
- The baseline of the incoming changes (`baselineDiff.ts`) goes through the chunks, and takes the content from the parts of the page instead of `extractMainContent`.
- Not changed: the page with diagrams of the PlantUML JAR engine, which stays planned by parse (section 8).

Counters: in a document rendered by chunks, page parses per keystroke and per frontmatter refresh are **0** (`src/core/preview/pageParseCounter.ts`, extended to the frontmatter parse it leaves out today).

- `countPageParse` keeps its meaning: one parse of a whole page, or of the whole content. Its call in `rewriteSphinxHtmlChunks` (`incrementalSanitize.ts`) does not follow that meaning today: it counts 1 for each render, even when one chunk is parsed. It now counts 1 only when every chunk is parsed, as on the first render, and 0 when at least one comes from the cache.
- A small document is not rendered by chunks and still costs one parse, in the sanitizer. The tests that expect 1 (E3 and R3 in `test/host/lifeReq.requirements.test.ts`) keep 1.

Characters posted to the page for a one-word edit, at 250 and at 1,000 blocks: equal within 10 %.
Margin: `keyToPreview` on `2m`, at least **20 %**. Command, before and after: `just perf-campaign --document 500k,2m --journey open,type,live`.

### Step 3. The page touches only the changed blocks

Files: `src/page/modules/contentMorph.ts`, `src/page/features/contentPatch.ts` (`applyAcceptedPatch`, `initializeContent`), `src/page/modules/commentPlan.ts`, `commentPlacements.ts`, `commentThreads.ts`, and the features `initializeContent` calls.

- Inside the changed range, `applyDelta` keeps the blocks whose content is equal and replaces the others. It compares by a hash of the block without its line numbers, not by the `outerHTML` of every node of the page.
- `applyDelta` returns the blocks added and removed. `initializeContent({ restore: true })` passes them to the features, which treat these blocks only: edit handles, insert points, blank lines, link hints, figure sizes, colours, images, tabs, inline threads, wide tables, `details`.
- What depends on the whole document (table of contents, heading folds, sticky headings, find, incoming changes, width mode) runs only when a block it uses was added, removed or moved.
- Comment highlights: a thread is planned again only when its block changed, when it was not placed, or when a changed block holds or held its quote. The others keep their marks.
- When lines are added or removed, the line numbers of the blocks below are still shifted: this is one attribute write per block, with no layout read. It is the only work allowed to grow with the document.

Counter, in Chromium, with edit mode on and 100 threads: elements added, removed or changed (`MutationObserver`) and elements whose geometry is read, for a one-word edit, at 250 and at 1,000 blocks: equal within 10 %. For an added line, the line and block attributes of kept blocks are left out of the count.
Margin: `commitToRender` on `2m`, at least **20 %**. Command, before and after: `just perf-campaign --document 500k,2m,comments --journey open,scroll,select,comment,type,live`.

## 6. Rules

- **Order.** This part starts on a `main` that holds CR-613. It never runs at the same time as `restructure-requirements-pure-gfm-scope`, which renumbers about 1,260 files, nor as one of the four `rewrite-requirement-texts-*` items chained after it: see section 2.
- **Requirements.** Read `requirements/guidelines/requirements.guidelines.md` and `project.guidelines.md` first. The behaviour that changes is in `SwRS-MDOKFSTUDIO-LIFE-069` (content patch), `LIFE-119` (reading anchor and measured zone), `REVIEW-223` and `REVIEW-224` (elements restyled and changed by a comment), and `TABLE-127` (handles kept by a patch). Each is read against the new code and corrected where it differs. The equality of 0.3 gets one scenario in `LIFE-069`. New requirements are made with `okfreq new`, `proposed`. New files get `@implements_req` and `@tests_req` markers at the code concerned. Then `just requirements-update` and an entry in `requirements/tiers/log.md`. If `restructure-requirements-pure-gfm-scope` merged first, these identifiers are looked up in its renumbering.
- **Tests.** Each counter test fails on the code before its step; the red output is kept in `evidence/`. No existing test is weakened.
- **Security.** The equality tests of CR-613 between the incremental and the full sanitizer stay green, and gain the constructs of step 1. `just security-scan` is green.
- **Limits.** No maximum of `PERF_KPIS` (`test/shared/perfKpi.ts`) is raised. No dependency is added. Files stay at 800 lines in `src/` and 1500 in `test/`.
- **Changelog.** One `perf:` line, with the measured before and after figures of `just perf-campaign`, never those of a test.
- **Writing skill.** No rendered syntax changes, so `skills/` is not touched.

## 7. Evidence

| # | What | Proof |
| --- | --- | --- |
| 1 | Baseline and choice of the steps | Report of 0.2 and its table "runs / skipped" |
| 2 | Gain of each step | Before and after campaign reports, with the two conditions of the stop rule computed from `launches/*.json` |
| 3 | Goal | The table of section 4 with a column "after" from the final full run, for 500 kB and 2 MB. Each missed target has its figure and the step or part that moves it; a missed target of this part also has its follow-up change request |
| 4 | Same page as a full render | The two `editEqualityInChromium` tests, green, with the red output of one deliberate defect per step. The measured duration of each of the two in `test:breakout`, and of the `visual` job that runs them, from a CI run at the final head. The job's budget is half of its `timeout-minutes` of 15 (rule 11 of `ci.guidelines.md`). Above it, the e2e groups are shared out again between the four parts (`VISUAL_PARTS` in `test/visual/capture.py`) to lighten part 1; the timeout is not raised and no case is removed |
| 5 | Cost follows the block | The counter tests, red before and green after |
| 6 | Properties table | The test of 0.5, green, with its output on the merged `main` before any fix |
| 7 | Nothing else moved | `just check`, `just requirements-lint`, `just security-scan`, `just preflight`. No visual reference image changed |
| 8 | Real VS Code | `gh workflow run ci.yml --ref <branch> -f heavy=true` at the final head: integration, acceptance, stress and perf green, with the URL of the run |

### Hosts and settings

Each line is proven, not deduced from another.

| Case | VS Code | Web host |
| --- | --- | --- |
| Edit, edit mode off and on | `test/page/` equality test, heavy CI, campaign | `test/host-web/` equality test |
| PlantUML, built-in engine (default) | equality test, campaign | `test/host-web/` equality test |
| PlantUML, JAR engine | existing integration tests stay green; no figure (section 8) | not available in this host |
| Incremental updates off (`incrementalUpdates`) | existing tests stay green | existing tests stay green |

**What cannot be proven before a run.** The campaign figures need the owner's machine, unlocked and idle: no CI job measures these documents. The campaign does not measure the web host, which gets the equality and the counters only. The heavy jobs run only on dispatch.

## 8. Out of scope

- Comment actions (part B), edit mode and diagrams (part C), beyond the measures and tests of lot 0.
- A new CI job, or a change to the `perf` gate.
- The PlantUML JAR engine: a page with its diagrams is still parsed at each keystroke. The engine is off by default and the campaign cannot measure it, so no figure is promised.
- Storage of the threads in the file.
- `docs/performance/2026-12-11-performance-analysis.md`: it is a dated record and stays as it is.
- The release and its notes, and the renumbering of the requirements (`restructure-requirements-pure-gfm-scope`).

## 9. Inbox item folded in

`make-a-page-patch-cost-follow-the-change` (step 3) is closed when this part ships, with a link to its pull request. If step 3 is skipped or misses its margin, it is closed with the figure that says why.

The three other items of the request (`open-a-block-and-toggle-edit-mode-under-`, `draw-diagrams-when-they-come-near-the-vi`, `find-why-leaving-edit-mode-can-take-14-t`) are closed by part C.
