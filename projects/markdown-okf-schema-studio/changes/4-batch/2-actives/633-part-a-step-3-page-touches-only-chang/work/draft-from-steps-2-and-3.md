# An edit costs what it changes, in the host and in the page

Follow-up of CR-614, which shipped lot 0 (equality tests) and step 1 (the render) in PR #710. This change delivers step 2 (the host) and step 3 (the page). Everything needed from CR-614's specification is repeated here.

Place in the stack: after CR-619 (edit mode and diagrams near the viewport), before CR-629 (move a text comment's edges).

The code was read at `230f888f`. CR-617 and CR-619 change part of it first: read the files again on the branch this change starts from.

## 1. Goal

Someone who changes one word of a large document causes work for the block that holds the word, not for the whole document. The page after the edit is the page a full render gives: comments, diagrams, included files, math and edit mode behave as before.

Nothing new is visible to the user. No speed or memory gain is claimed, because none is measured here.

Two terms used below:

- **Document rendered by chunks**: at least 16,384 characters and 120 lines, with no construct that keeps the full render (footnotes and table of contents markers are two of those). `splitIntoRenderChunks` decides.
- **Delta**: the part of a `previewContentPatch` message that holds only the changed chunks. Without it the message holds the whole content in `contentHtml`.

## 2. Decisions

### Owner, 2026-12-16

| Subject | Decision |
| --- | --- |
| How to run the steps (Part-A-Q1) | Both steps are done, without a measured campaign. The counters of section 5 are the proof. Each counter test fails on the code before its step, and the red output is kept in `evidence/`. |
| What is not enforced (Part-A-Q1) | CR-614's rule "run a step only when a journey misses its target", and its 20 % margins. `just perf-campaign` needs the owner's idle machine and is not run in this change. |
| Place in the stack (Part-A-Q2) | After CR-619, before CR-629. |

### Chief of Staff

| Subject | Decision |
| --- | --- |
| Changelog | The line says what changed, with the pull request number. It makes no speed or memory claim. The campaign figures are a follow-up for the owner's machine slot. |
| Pull request body | It says that the 20 % margins are unverified and lists the campaign commands to run later (section 6). |
| Stale `aria-owns` on radio groups | A separate change request, `radio-aria-owns-stale`. |
| Requirements | Identifiers are looked up in the current `requirements/` tree, never from memory. Section 4 gives them as found at `230f888f`. |
| Parallel work | Never at the same time as another Driver on `src/session/features/rendering.ts`, `contentMorph.ts` or `contentPatch.ts`. |

## 3. What changes

### 3.1 Step 2: the host handles only what changed

| File | Today | After |
| --- | --- | --- |
| `src/session/features/rendering.ts` (`updatePreview`) | `planContentPatch` plans the full patch first, on the whole page. `planContentPatchDelta` runs after it, and its result replaces the full content. | The delta is planned first, from the chunks and the shell key. `planContentPatch` runs only when there is no delta. |
| `src/core/preview/contentPatchDelta.ts` | It does not compare the shell key: the full plan did it before. | It refuses a delta when the shell keys differ (`PageDescription.key`), or when either page has no true description. |
| `src/session/webview.ts` | The record of the page holds the whole page as one text, built at each render. | The record keeps its parts: shell, properties table, chunks. The whole text is built only when something reads it: a panel load, a full patch, an export. |
| `src/core/frontmatter/propertiesTable.ts` (`replacePropertiesTableEdits`) | It parses the whole recorded page to find the properties table. | It finds the table from the record's description: the table is the first child of the content. Only a page without a description is parsed. |
| `src/session/features/frontmatter.ts` (`patchPropertiesTable`) | It replaces the table in the whole text. It already updates `propertiesTableHtml`. | It replaces the table part of the record. `propertiesTableHtml` still follows the new table. |
| `src/session/features/threadChanges.ts` (`applied`) | After a thread-only change the record is marked `outdated`, so the next edit posts the whole content. | The record is brought to the new text, so the next edit gets a delta again. |
| `src/session/features/baselineDiff.ts` | It builds a whole page, then `extractMainContent` parses it. | It goes through the chunks and takes the content from the page's parts. |

Conditions that stay:

- Every guard of `updatePreview` stays: `incrementalUpdates`, same document identity and path, page with a stage, nonce, runtime context, resource roots, and diagnostics that fit a patch.
- The other readers of the recorded page keep their result: `pageDocument.ts`, `plantUml.ts`, `pageMessages.ts`, `sessionFactory.ts` and `testHooks.ts`.
- Until the record is brought to the new text, a load of it still renders the current text first (`renderOutdatedRecord`).
- A page with diagrams of the PlantUML JAR engine has no description and is still planned by a parse.

**Parse counter** (`src/core/preview/pageParseCounter.ts`):

- `countPageParse` keeps its meaning: one parse of a whole page or of its whole content.
- It also counts the parse of `replacePropertiesTableEdits`, left out today.
- `rewriteSphinxHtmlChunks` (`src/core/security/incrementalSanitize.ts`) counts one parse at every render today. It will count one only when every chunk is parsed (first render), and none when at least one chunk comes from the cache.
- The header comment, which says that a keystroke pays one parse, is corrected.
- A small document still costs one parse. Tests E3 and R3 of `test/host/lifeReq.requirements.test.ts` keep 1.

### 3.2 Step 3: the page touches only the changed blocks

**Already done, kept as it is.** `applyDelta` in `src/page/modules/contentMorph.ts` pairs the blocks of the changed range by a hash without line numbers, keeps the equal ones, and returns the new ones as `freshElements`. It does not hash the rest of the page.

**What remains:**

1. `applyDelta` also returns the blocks it removed.
2. `applyAcceptedPatch` in `src/page/features/contentPatch.ts` passes the added and removed blocks to `initializeContent({ restore: true })`, which gives them to the features. Today only the link hints use the added blocks; about twenty features run on the whole document.
3. These features treat only the added and removed blocks: edit handles, insert points, blank lines, link hints, figure sizes, colours, images, tabs, inline threads, wide tables and `details`.
4. These run only when a block they use was added, removed or moved: table of contents, heading folds, sticky headings, find, incoming changes and width mode.
5. Comment highlights (`commentPlan.ts`, `commentPlacements.ts`, `commentThreads.ts`): `planThreads` places every thread again today. A thread is planned again only when its block changed, when it was not placed, or when a changed block holds or held its quote.

When lines are added or removed, the line numbers of the blocks below are still shifted: one attribute write per block, with no layout read. It is the only work allowed to grow with the document.

The first load, and a patch that carries the whole content, still treat the whole document.

CR-619 changes the edit handles, insert points and blank lines before this change. Point 3 applies to its result and keeps its placement near the viewport.

## 4. Rules

- **Equality first.** The tests that compare the incremental and the full sanitizer, and the edited page with a freshly loaded page, stay green. No existing test is weakened.
- **Limits.** No maximum of `PERF_KPIS` (`test/shared/perfKpi.ts`) is raised. No dependency is added. A file stays within 800 lines in `src/` and 1,500 in `test/`.
- **Skill.** `skills/` is not touched: no rendered syntax changes.
- **Requirements.** Read `requirements/guidelines/requirements.guidelines.md` and `project.guidelines.md` first. Read each requirement below against the new code and correct it where it differs. New ones are made with `okfreq new`, as `proposed`. Markers move with the code. Then run `just requirements-update` and add an entry to `requirements/tiers/log.md`.

| Old identifier | At `230f888f` | Subject |
| --- | --- | --- |
| LIFE-069 | `SwRS-MDOKFSTUDIO-WORK-015` | A render updates the page in place |
| LIFE-119 | `SwRS-MDOKFSTUDIO-WORK-020` | The reading anchor survives updates |
| REVIEW-223 | `SwRS-MDOKFSTUDIO-REVIEW-043` | Elements restyled when a comment is saved |
| REVIEW-224 | `SwRS-MDOKFSTUDIO-REVIEW-044` | Only the threads that differ change. Its known issue says that a content patch places every thread again. |
| TABLE-127 | `SwRS-MDOKFSTUDIO-TABLE-027` | A patch keeps the move handles of kept tables |

The code changed here also carries `SwRS-MDOKFSTUDIO-REVIEW-076` (thread-only change) and `SwRS-MDOKFSTUDIO-FM-002` (refresh of the properties table): read them too.

## 5. Evidence

Every test reads the shipped code at the head under test, never a copy. For each counter test, `evidence/` holds the red output on the code before its step and the green output after it.

| # | What is proved | How |
| --- | --- | --- |
| 1 | No page parse per keystroke, and none per frontmatter refresh, in a document rendered by chunks | Counter test on `parsedPageCount`, expecting 0 for each. The red run for the refresh uses the old code with its parse counted, since today's counter leaves it out. |
| 2 | Characters posted for a one-word edit do not follow the document's size | Counter test at 250 and 1,000 blocks: equal within 10 %. See questions 1 and 2. |
| 3 | Page work for a one-word edit does not follow the document's size | Counter test in Chromium, edit mode on, 100 threads, at 250 and 1,000 blocks. Two counts, each equal within 10 %: elements added, removed or changed (`MutationObserver`), and elements whose geometry is read. For an added line, the line and block attributes of kept blocks are left out. |
| 4 | A delta is refused when the shell differs | Unit test of the delta planner |
| 5 | An edit after a thread-only change gets a delta, and a reload then shows the current text | Host test |
| 6 | Only the threads named in 3.2, point 5, are planned again | Page test. Counter 3 does not see this work: planning reads text, not geometry. |
| 7 | An edited page equals a freshly loaded page | Both `editEqualityInChromium` tests green. One deliberate defect per step makes them red; the output is kept and the defect is not committed. |
| 8 | Nothing else moved | `just check`, `just requirements-lint`, `just security-scan` and `just preflight` green. No visual reference image changed. |
| 9 | Real VS Code windows | `gh workflow run ci.yml --ref <branch> -f heavy=true` at the final head, with the run's URL |

**Reading the equality tests.** 45 of their cases are marked `todo` since PR #710 (stale `aria-owns`, and edits after which the Studio reloads the page). A `todo` case hides any other failure, so it proves nothing here. The deliberate defects must turn an ordinary case red.

**Where the Chromium counter test runs.** It must be named in a script that a visual job runs with Chromium required. No CI job is added. At `ea86851` the four visual jobs took 5 min 44 s, 11 min 41 s, 10 min 3 s and 13 min 36 s, for a limit of 15 minutes. The first one, which runs `test:breakout`, has the most room.

**Hosts and settings:**

| Case | VS Code | Web host |
| --- | --- | --- |
| Edit, edit mode off | `test/page/` equality test, heavy CI | `test/host-web/` equality test |
| Edit, edit mode on | `test/page/` equality test, heavy CI | `test/host-web/` equality test |
| Built-in PlantUML | `test/page/` equality test | `test/host-web/` equality test |
| PlantUML JAR engine | Existing integration tests | Not available |
| `incrementalUpdates` off | Existing tests | Existing tests |

## 6. Campaign to run later

The pull request body lists these commands and says that the margins are unverified. They are for the owner's machine slot.

| Step | Command | Margin of CR-614 |
| --- | --- | --- |
| 2 | `just perf-campaign --document 500k,2m --journey open,type,live` | 20 % on `keyToPreview`, document `2m` |
| 3 | `just perf-campaign --document 500k,2m,comments --journey open,scroll,select,comment,type,live` | 20 % on `commitToRender`, document `2m` |

## 7. Out of scope

- The performance campaign and any figure from it.
- The stale `aria-owns` defect (`radio-aria-owns-stale`).
- Comment actions (CR-617), edit mode and diagrams near the viewport (CR-619), and moving a comment's edges (CR-629).
- The cut points of the chunks. Adding lines in the first section still moves every later cut, so the whole content is posted. This limit existed before PR #710.
- The constructs that keep the full render, and the PlantUML JAR engine.
- Thread storage in the file, `docs/performance/2026-12-11-performance-analysis.md`, a new CI job, a change of the `perf` gate, and the release.

## 8. Questions for the Chief of Staff

1. **Which messages does "characters posted" count?** After every render the host also posts the document's whole source text (`previewSourceText`, from `postSourceText`). That message grows with the document, so a count of all messages cannot be equal within 10 %. Recommended: count only `previewContentPatch`, and name the source text as a known limit. The alternative adds that message to this change.
2. **Which edit must be red before step 2 for "characters posted"?** On today's code a one-word edit already gets a delta, so by reading, its test would already be green and could not give the red output the owner asked for. The edit that follows a thread-only change does post the whole content today. Recommended: use that edit for the red proof, and keep the plain edit as a guard that is green before and after.
3. **What if a count of evidence 3 is already equal before step 3?** The current code already keeps equal blocks and the comment marks still in the page, and nobody has run this counter. Recommended: the Driver reports the figures and evidence 6 serves as the red proof of step 3. The test is not bent to fail.
4. **May this change run beside the requirement rewrites?** CR-614 and the intake of this change forbid it. Part-A-Q2 places this change only against CR-619 and CR-629. CR-621 and CR-626 are active; CR-622, CR-624 and CR-630 are pending. Recommended: keep the ban, at least for the rewrites that touch the requirements of section 4.
5. **Is the inbox item `make-a-page-patch-cost-follow-the-change` closed when this ships?** CR-614 said that step 3 closes it. The answers of this change do not say so. Recommended: yes.
