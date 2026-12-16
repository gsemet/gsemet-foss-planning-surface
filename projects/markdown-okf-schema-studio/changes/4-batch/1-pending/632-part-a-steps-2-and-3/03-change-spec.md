# An edit costs the host only what it changes

This change is step 2 of part A, the host side. It follows CR-614, which shipped the equality tests
(lot 0) and the render by chunks (step 1) in PR #710. Step 3, the page side, is a separate change
request: `part-a-step-3-page-touches-only-chang`.

The code was read at `230f888f`. Seven changes merge first (section 2, "Order") and modify part of
it: read the files again on the branch this change starts from. Line numbers below are those of
`230f888f`.

## 1. Goal

Someone changes one word of a large document. The extension host then works on the block that holds
the word, and no longer on the whole document. This also holds right after a comment. The preview
shows exactly what a full render would show. No gain in speed or memory is claimed.

One visible defect is fixed on the way: after a comment, an edit that brings a block back to its
former lines can leave a wrong line number on that block, and a later edit then writes at that line.

Terms used below:

- **Document rendered by chunks**: a document of at least 16,384 characters and 120 lines, without a
  construct that keeps the full render (footnotes and TOC markers, for example).
  `splitIntoRenderChunks` in `src/core/render/incrementalRender.ts` decides. Any other document is
  called small below.
- **Delta**: the part of the `previewContentPatch` message that holds only the changed chunks.
  Without a delta, the message carries the whole content in `contentHtml`.
- **Shell**: the page around the content.
- **Description**: where the content is in the page text, and the key of the shell
  (`PageDescription`). Pages with PlantUML JAR diagrams have none.
- **Record**: the host's copy of what the page shows (`preview.webview`), kept to compare with the
  next render.
- **Outdated record**: a record marked as older than the page, because the page took a change that
  the record did not.
- **Thread-only change**: a comment action that the page applies in place, without a render.

## 2. Decisions

### Owner, 2026-12-16

| Question | Decision |
| --- | --- |
| Part-A-Q1: what proves the change | Counters, without a measured campaign. Page parses per keystroke and per frontmatter refresh are 0 in a document rendered by chunks. The characters posted are equal within 10 % at 250 and at 1,000 blocks. Each counter test fails on the code before its step, and the red output is kept in `evidence/`. The "Rule for running a step" and the 20 % margins are not enforced. `just perf-campaign` needs the owner's idle machine and is not run in this change. |
| Part-A-Q2: order | After CR-619 (part C) and before CR-629. |

The owner's counters of elements touched in the page belong to step 3.

### Chief of Staff

| Subject | Decision |
| --- | --- |
| Changelog | The line says what changed, with the PR number. It makes no speed or memory claim. |
| Campaign | The figures are a follow-up for the owner's machine slot. The PR body says that the 20 % margins are unverified, and lists the campaign command (section 6). |
| Stale `aria-owns` | Separate change request: the radio fix (CR-631, `radio-aria-owns-stale`). |
| Requirement ids | Looked up in the current `requirements/` tree, never from memory. |
| Parallel work | Never at the same time as another Driver on `src/session/features/rendering.ts`, `contentMorph.ts` or `contentPatch.ts`. |
| Order | After CR-617, CR-619, the radio fix (CR-631), CR-622, CR-630, CR-626 and CR-624. Before step 3 and CR-629. CR-622, CR-630, CR-626 and CR-624 rewrite requirements or tests this change reads or corrects. |
| Characters posted | Only `previewContentPatch` is counted. The source text (`previewSourceText`, posted by `postSourceText` after each render) is a known limit. |
| Red proof for the characters posted | The edit that follows a thread-only change: it posts the whole content today. A plain one-word edit already posts a delta, so its test stays as a guard. |
| Place of the comment and the edit | In the counter test they are in chunks far apart. |
| A counter that is already green | Reported as such, never made red on purpose. |
| Edit after a comment | After a comment is created or deleted on whole blocks, the next edit gets a delta that the page accepts. This is proved in Chromium for creation and for deletion, with no page load. The page fix it needs is part of this change. |
| Renumbered blocks | The page's record covers all the blocks whose lines a comment moves, not only those beside the marker. This folds the inbox item `stale-record-after-comment-change`, which the Chief of Staff closes when this change ships. |
| Record after a comment | The record is brought to the new text with no render at the comment action (`REVIEW-076`: 0 renders per action). A recreated webview and a settings change still show the comment, each with a test. |
| Diagnostics after a comment | The record's status region and its diagnostics follow the update too. |
| Small documents | The record follows on every page that has a description, small documents included. |
| Fallback | Accepted: an update that cannot be applied exactly to the record leaves it marked outdated, and the paths of today apply. The comment cases of the evidence may not use it. |
| Content checks | When an unchanged part holds `nonce=` or `<script`, or the whole content exceeds 20 MiB, the page is still loaded (`SwRS-MDOKFSTUDIO-WORK-016`, S2). The check is kept per chunk and tested. |
| JAR pages without a description | The shells are compared by the parse, as today. The delta is still sent when they are equal. |
| Two more counters | Per keystroke, 0 whole-page texts are built and 0 full plans are run. The baseline of a chunked document parses no whole page. Each is red before the step. |
| Order test | The order "delta first, full plan only without one" is proved by the shipped code, through a named host test and the web host test (section 5). No test holds a copy of the decision. |
| Cuts of the chunks | A known limit, with its figures (section 7). Stable cuts are not part of this change. They are filed as an inbox item after it ships. |
| CI time | The measured duration of the jobs that run the new tests is reported against rule 11 of `ci.guidelines.md`. |
| Split | Steps 2 and 3 are two change requests, with one commit per step. The Chief of Staff cut `01-intent.md` down to step 2. |
| Inbox item `make-a-page-patch-cost-follow-the-change` | Closed by step 3. This change does not close it. |

## 3. What changes

### The delta is planned first

`src/session/features/rendering.ts`, `showPreview` (`updatePreview` only serialises the calls):

- Today `planContentPatch` parses both whole pages, then `planContentPatchDelta` looks for a delta.
- After the change, the delta is planned first, from the chunks and the key of the shell.
  `planContentPatch` runs only when there is no delta. When neither is possible, the page is loaded.
- `setPageStatus`, which also works on the whole page text today, no longer builds that text on this
  path.
- All the guards of `showPreview` stay: `incrementalUpdates`, same identity and path, a page with a
  stage, nonce, runtime context, resource roots, and diagnostics that fit.

### The delta checks every part

`src/core/preview/contentPatchDelta.ts`:

- Two described shells are compared by `PageDescription.key`. Without a description (JAR diagrams),
  they are compared by the parse, as today, and the delta is still sent when they are equal.
- The content check covers every part: kept chunks, changed chunks, properties table and blank runs.
  It refuses `nonce=`, `<script` and a total above 20 MiB (`MAX_PATCH_CONTENT_LENGTH`). The result is
  remembered per chunk, so a kept chunk is not read again.
- Today `isPatchableFragment` checks only the replaced part, and `contentIsPatchable` in
  `contentPatch.ts` checks the whole. Without this point, planning the delta first would lose the
  second check.

### The record keeps parts

`src/session/webview.ts`, `buildPreviewWebviewHtml`:

- The record keeps the shell, the properties table, the chunks and the blank runs. The whole text is
  built only when something reads it: a panel load, a full patch or an export. The content of a small
  document is a single part.
- Today the whole text is built at every render: in `page`, in `description.html`, and in
  `parts.content`, which `rewriteSphinxHtmlChunks` joins.
- The other readers of the record get the same result as today: `pageDocument.ts`, `plantUml.ts`,
  `pageMessages.ts`, `sessionFactory.ts` and `src/host-vscode/testHooks.ts`.

### The frontmatter refresh

- `src/core/frontmatter/propertiesTable.ts`, `replacePropertiesTableEdits`: the table is found from
  the record's description (first child of the content). Only a page without a description is parsed.
- `src/session/features/frontmatter.ts`, `patchPropertiesTable`: replaces the table part of the
  record, and `propertiesTableHtml` follows.

### The record after a comment

`src/session/features/threadChanges.ts`, `applied`:

- Today it marks the record outdated. After the change it applies to the record the same
  `ThreadChangeUpdate` that the page took (`lineMap`, `blankRuns`, `remove`, `add`), with no render.
  This is done on every page with a description, small documents included.
- The update renumbers the lines in the HTML, the identifiers made from them and the `startLine` of
  the chunks. It adds and removes the marker elements, and updates the blank runs. It also updates
  the top-level element counts, because the marker of a whole block is a top-level element.
- The status region of the record and its diagnostics (`webview.diagnostics`) follow too. CR-617
  merges first: it applies a comment in place when a diagnostic stands below it, and shifts that
  diagnostic in the page and in the Problems panel. The record must hold the same shifted lines, or a
  later load shows the old ones. Read CR-617's merged code on `main`, not its worktree. The text of
  the status region is written by `src/core/preview/previewStatus.ts`.
- A chunk the update changed gets another key, so it is never taken for an unchanged one.
- The revision in the boot context follows. Otherwise a reloaded page would report the old one.
- Helpers to reuse, in `src/core/comments/`: `threadChangeLines.ts`, `threadChangeUpdate.ts`,
  `threadHtmlScan.ts` and `threadCreateChange.ts`.
- An update that cannot be applied exactly to the record leaves it marked outdated, and the paths of
  today then apply. The comment cases of section 5 must not take this way out.

Places that read the outdated mark, to check one by one: `webview.ts`,
`src/session/features/pageDocument.ts` (`assignWebviewHtml`, `renderOutdatedRecord`,
`noteOutdatedReload`), `plantUml.ts`, `threadChanges.ts`, `hostEvents.ts` and `contentPatchDelta.ts`.
Two of them need a change:

- **Recreated webview** (`src/session/features/pageDocument.ts`, called from
  `src/session/pageMessages.ts`). VS Code loads the HTML of the last assignment, which is older than
  the comment. The host must load the current record, with a fresh nonce and no render.
- **Settings change** (`src/session/hostEvents.ts`). Today an outdated record leads to
  `refreshPreviewDocument`, and any other record to `updatePreview` with the last good render. That
  render is older than the comment, so showing it would remove the comment. The host must detect that
  the last good render is older than the text shown, and render the current text in that case.

### The page records what a comment changed

`src/page/modules/contentMorph.ts` keeps two records of the content that came from the host:
`hostElements`, the list of the top-level elements, and `sources`, the key and the line position of
each block. `src/page/features/threadChange.ts` changes the page without updating either of them.
This has two effects today:

- **Markers.** A marker added or removed at the top level makes `hostElements` wrong. The next delta
  would be refused ("Surgical content patch delta did not match the loaded page."), and the page
  loaded.
- **Renumbered blocks.** `renumber` (`threadChange.ts:207`) moves the line numbers of every block
  below the comment, but their recorded position stays the old one. When an edit then brings a block
  back to its former lines, the recorded position equals the new one, so the page does not rewrite
  `data-line`. The block keeps a wrong line, and an edit of it writes at that line. This is the inbox
  item `stale-record-after-comment-change`.

The fix: `contentMorph.ts` offers a function that brings both records to the new state, and
`threadChange.ts` calls it after it applied an update. The function covers:

- `hostElements`, in document order and without the elements the page added for itself;
- the recorded position of **all** the blocks `renumber` moved;
- the recorded key of a block whose identifiers were renumbered (`IDENTIFIER_ATTRIBUTES` in
  `threadChangeLines.ts`: radio groups and tabs). A key left as it was causes the same defect on
  these identifiers. CR-631 renumbers keys in `applyDelta`: reuse its code.

Before fixing the second effect, the Driver reproduces the defect in the Studio and says so in the PR
body, with the steps.

### The baseline of the side-by-side diff

`src/session/features/baselineDiff.ts`, `renderBaselineContent`: it passes the chunks and the blank
runs of the render, and takes the content from the parts. Today it builds the whole page, then
extracts the content from it. The refusals stay (too large, `nonce=`, `<script`). A document not
rendered by chunks works as today.

### The counters

`src/core/preview/pageParseCounter.ts`:

- `countPageParse` keeps its meaning. It also counts the parse of `replacePropertiesTableEdits`,
  which its comment says is left out today.
- `rewriteSphinxHtmlChunks` (`src/core/security/incrementalSanitize.ts`) counts one parse at every
  render today. After the change it counts one only when every chunk is parsed, and none when at
  least one chunk comes from the cache.
- Two counts are added: whole-page texts built, and full plans run.
- The header comment ("a keystroke pays one parse") is corrected. A small document still costs one
  parse, so tests E3 and R3 of `test/host/lifeReq.requirements.test.ts` keep 1.

## 4. Rules

- Equality comes first: the incremental sanitizer equals the full one, and an edited page equals a
  freshly loaded one.
- No existing test is weakened. Only these assertions change:

| File and line at `230f888f` | Today | After | Reason |
| --- | --- | --- | --- |
| `test/session/threadChangeSession.test.ts:156` | The record is outdated after the page confirms the change | The record is not outdated and holds the new text | The record follows the comment |
| `test/session/threadChangeSession.test.ts:255` | The record is outdated after the page took a change away | The record is not outdated | Same reason |
| `test/session/threadChangeSession.test.ts:264` | A render was asked before the next load; 1 render | The record is loaded with the comment; 0 renders | There is nothing left to render |
| `test/build/test_workflows.py:380-386` | Exact list of the files of `test:breakout` | The list has the new Chromium file | The suite gains a file; the list must match `package.json` (line 486) |

- The fixture of `threadChangeSession.test.ts` is a bare page without a description, so its record
  could not follow. It gets a real record, as a render builds it. The names of the two tests that hold
  these assertions say "marks the record outdated" and "is rendered before it is loaded again": they
  are corrected too.
- The accepted fallback keeps a test of its own: a record that cannot follow stays outdated, and the
  current text is rendered before the record is loaded.
- No maximum of `PERF_KPIS` (`test/shared/perfKpi.ts`) is raised, and no dependency is added.
- A file has at most 800 lines in `src/` and 1,500 in `test/`. `skills/` is not touched.
- Read `requirements/guidelines/requirements.guidelines.md` and `project.guidelines.md` first. Read
  each requirement below against the new code and correct it where it differs. A new requirement is
  made with `okfreq new`, as `proposed`. Markers move with the code. Run `just requirements-update`
  and add an entry to `requirements/tiers/log.md`.
- One commit for this step.

Requirements to read, with their ids at `230f888f` (prefix `SwRS-MDOKFSTUDIO-`). CR-624 and CR-626
rewrite some of them before this change starts: find the id that replaces each one in the merged tree.

| Id | Former id | Rewritten first by | Subject |
| --- | --- | --- | --- |
| `WORK-015` | `LIFE-069` | CR-624 | A render updates the page in place |
| `WORK-016` | `LIFE-071` | CR-624 | A render that cannot patch loads a new page. S2: content limits. S7: page created again by VS Code. |
| `WORK-020` | `LIFE-119` | CR-624 | The reading position survives updates |
| `REVIEW-005` | `REVIEW-006` | | Baseline of the side-by-side diff |
| `REVIEW-043` | `REVIEW-223` | | Few elements restyled when a comment is saved |
| `REVIEW-044` | `REVIEW-224` | | A posted thread list changes only the threads that differ |
| `REVIEW-076` | `REVIEW-257` | | Thread-only change without a render |
| `TABLE-027` | `TABLE-127` | CR-626 | A patch keeps the move handles |
| `FM-002` | `FMSCHEMA-004` | CR-626 | Properties table setting; marker on `patchPropertiesTable` |
| `TRUST-022` | `TRUST-104` | CR-626 | Sanitized in chunks equals sanitized whole |

The verification notes of `WORK-016` say that the size limit is untested. This change adds the test.

## 5. Evidence

### Counters

Documents of 250 and 1,000 blocks, with headings, rendered by chunks. Each test runs the shipped code
at the head under test. Its red output on the code before the step is kept in `evidence/`.

| Counter | Expected |
| --- | --- |
| Page parses per keystroke | 0 |
| Page parses per frontmatter refresh | 0 |
| Whole-page texts built per keystroke | 0 |
| Full plans run per keystroke | 0 |
| Whole pages parsed for the baseline of the side-by-side diff | 0 |
| Characters of `previewContentPatch` for the edit that follows a thread-only change, the comment and the edit in chunks far apart | Equal within 10 % at 250 and 1,000 blocks |
| Characters of `previewContentPatch` for a plain one-word edit | Equal within 10 %; a guard, already green today and reported as such |

The code before the step does not count the parse of the frontmatter refresh, nor the two new counts.
Their red runs therefore use the old code with the counting added and nothing else changed. This is an
exception to "fails on the code before its step". The PR body states it for the owner to accept.

### Behaviour

| Case | Where |
| --- | --- |
| The delta is planned first, and the full plan runs only without one | Named host test in `test/host/contentPatchDelta.test.ts`, through the shipped `showPreview`; web host test `test/host-web/editEqualityInChromium.test.ts` |
| Shells that differ: the delta is refused | Unit test of the delta planner |
| An unchanged chunk with `nonce=`, then with `<script`: the page is loaded | Host test |
| Content of 20 MiB plus 1 character: the page is loaded | Host test |
| Page without a description, equal shells: the delta is sent | Host test |
| Comment created on whole blocks, then an edit: delta accepted, no page load | Chromium test |
| Comment deleted on whole blocks, then an edit: delta accepted, no page load | Chromium test |
| Comment, then an edit that brings a block below it back to its former lines: the page equals a fresh load, line numbers included | Chromium test, red on the code before the step |
| Each comment action: 0 renders, not outdated, and the record equals a full render of the new text. Actions: create, reply, resolve, reopen, move, retarget, delete. Targets: whole blocks, and a passage (marker inside the text). | Session test |
| The same on a small document, for create and delete | Session test |
| A diagnostic below the comment: the record's status region and diagnostics hold the shifted line, as a full render gives it | Session test |
| Webview recreated after a comment: the comment is shown, 0 renders | Session test |
| Settings changed after a comment: the comment is shown | Session test |
| Baseline from the parts equals the baseline from the whole page; its refusals stay | `test/session/baselineDiff.test.ts` |

When an action is not applied in place for a given target (the host renders it, as today), the session
test asserts that render instead, and the PR body lists the action.

The new Chromium test file is named in `test:breakout` of `package.json`, and in
`test/build/test_workflows.py`. The job `visual` runs it with `STUDIO_REQUIRE_CHROMIUM=1`. Under
`test:unit` alone, it would be skipped where Chromium cannot start.

### Hosts and settings

| Cell | Covered by |
| --- | --- |
| Edit mode off and on, built-in PlantUML | Equality tests in `test/page/` and `test/host-web/` |
| PlantUML JAR | Existing integration tests; not available in the web host |
| `incrementalUpdates` off | Existing tests |

### The equality tests can fail

One deliberate defect is put in the code of this step. It must turn an ordinary case of the equality
tests red, not one of the 45 cases marked `todo` since PR #710. The red output is kept in
`evidence/`, and the defect is not committed.

### Gates and CI time

- `just check`, `just requirements-lint`, `just security-scan` and `just preflight` are green. No
  visual reference changes.
- The real VS Code jobs are green at the final head:
  `gh workflow run ci.yml --ref <branch> -f heavy=true`. The PR gives the URL of the run.
- Rule 11 of `ci.guidelines.md` sets a timeout at about twice the healthy duration, so about
  7 min 30 s for a timeout of 15 minutes. The PR reports the durations of `static` and `visual` at the
  final head.

Durations on `main`, per run:

| Run | `static` | `visual` |
| --- | --- | --- |
| 49773002561 (`230f888f`) | 8:09 | 6:11 |
| 49643760856 | 7:42 | 6:11 |
| 49622676430 | 6:37 | 6:23 |
| 49622607644 | 6:16 | 5:28 |
| 49086722846 | 7:16 | 6:20 |

- `static` runs the host and session tests. It is over 7:30 twice: keep the counter tests small.
- `visual` runs the new Chromium test. The room is about 1 min 10 s. CR-631 also adds a Chromium test
  to this job: measure again once CR-631 is merged, before writing this one.
- `visual-4` has no room: 13:32 on `main` (run 49773002561), and 15:08 on the branch of CR-621 (run
  49794812206). Add nothing to it.

## 6. Campaign to run later

The PR body lists this command for the owner's idle machine, and says that the margins are unverified:

`just perf-campaign --document 500k,2m --journey open,type,live`

The margin to check is 20 % on `keyToPreview`, document `2m`.

## 7. Out of scope

- Step 3: what the page touches for an edit (`part-a-step-3-page-touches-only-chang`).
- The performance campaign and its figures, and
  `docs/performance/2026-12-11-performance-analysis.md`.
- Stale `aria-owns` (CR-631), the comment actions themselves (CR-617), CR-619 and CR-629.
- The source text posted after each render: a known limit.
- Where the chunks are cut: a known limit, older than PR #710. In a long stretch without headings,
  anywhere in the document, the cuts depend on the number of lines. Lines added there, the thread
  block of a comment included, move the later cuts, and much more of the content is posted at the
  next edit. The documents used as evidence have headings and keep their cuts. Figures for the edit
  that follows a comment:

  | Document | Characters posted |
  | --- | --- |
  | With headings | About 3,100 to 5,000 |
  | 1,000 blocks without a heading, comment near the top | 122,928 of 122,928 |
  | 1,000 blocks without a heading, comment in the middle | 67,920 |

  Stable cuts are filed as an inbox item after this change ships.
- The constructs that keep the full render, and the JAR engine.
- Thread storage, a new CI job, a change of the `perf` gate, and a release.

## 8. Questions for the Chief of Staff

None.
