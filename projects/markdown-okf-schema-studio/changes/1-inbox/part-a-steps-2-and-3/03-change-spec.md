# An edit costs the host only what it changes

This change is step 2 of part A, the host side. It follows CR-614, which shipped the equality tests
(lot 0) and the render by chunks (step 1) in PR #710. Step 3, the page side, is a separate change
request: `part-a-step-3-page-touches-only-chang`.

The code was read at `230f888f`. CR-617, CR-619, CR-622, CR-630 and the radio fix change part of it
first: read the files again on the branch this change starts from.

## 1. Goal

Someone changes one word of a large document. The extension host then works on the block that holds
the word, and no longer on the whole document. The preview shows exactly what a full render would
show. Nothing new is visible, and no gain in speed or memory is claimed.

Terms used below:

- **Document rendered by chunks**: a document of at least 16,384 characters and 120 lines, without a
  construct that keeps the full render (footnotes and TOC markers, for example).
  `splitIntoRenderChunks` in `src/core/render/incrementalRender.ts` decides.
- **Delta**: the part of the `previewContentPatch` message that holds only the changed chunks.
  Without a delta, the message carries the whole content in `contentHtml`.
- **Shell**: the page around the content.
- **Record**: the host's copy of what the page shows, kept to compare with the next render.
- **Outdated record**: a record marked as older than the page, because the page took a change that
  the record did not.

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
| Stale `aria-owns` | Separate change request, `radio-aria-owns-stale`. |
| Requirement ids | Looked up in the current `requirements/` tree, never from memory. |
| Parallel work | Never at the same time as another Driver on `src/session/features/rendering.ts`, `contentMorph.ts` or `contentPatch.ts`. |
| Order | After CR-619, `radio-aria-owns-stale`, CR-622 and CR-630, which rewrite the tests of `TABLE-127`, `REVIEW-223`, `REVIEW-224` and `LIFE-069`. Before step 3 and CR-629. |
| Characters posted | Only `previewContentPatch` is counted. The source text (`previewSourceText`, posted by `postSourceText` after each render) is a known limit. |
| Red proof for the characters posted | The edit that follows a thread-only change: it posts the whole content today. A plain one-word edit already posts a delta, so its test stays as a guard. |
| A counter that is already green | Reported as such, never made red on purpose. |
| Edit after a comment | After a comment is created or deleted on whole blocks, the next edit gets a delta that the page accepts. This is proved in Chromium for creation and for deletion, with no page load. The page fix it needs is part of this change. |
| Record after a comment | The record is brought to the new text with no render at the comment action (`REVIEW-076`: 0 renders per action). A recreated webview and a settings change still show the comment, each with a test. |
| Content checks | When an unchanged part holds `nonce=` or `<script`, or the whole content exceeds 20 MiB, the page is still loaded (`SwRS-MDOKFSTUDIO-WORK-016`, S2). The check is kept per chunk and tested. |
| JAR pages without a description | The shells are compared by the parse, as today. The delta is still sent when they are equal. |
| Two more counters | Per keystroke, 0 whole-page texts are built and 0 full plans are run. The baseline of a chunked document parses no whole page. Each is red before the step. |
| Order test | The order "delta first, full plan only without one" is proved by the shipped code, through a named host test and the web host test (section 5). No test holds a copy of the decision. |
| CI time | The measured duration of the jobs that run the new tests is reported against rule 11 of `ci.guidelines.md`. |
| Split | Steps 2 and 3 are two change requests, with one commit per step. |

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
  built only when something reads it: a panel load, a full patch or an export.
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

- Today it marks the record outdated. After the change it applies to the record's parts the same
  `ThreadChangeUpdate` that the page took (`lineMap`, `blankRuns`, `remove`, `add`), with no render.
- The update renumbers the lines in the HTML and the `startLine` of the chunks, adds and removes the
  marker elements, and updates the blank runs. It also updates the top-level element counts, because
  the marker of a whole block is a top-level element.
- A chunk the update changed gets another key, so it is never taken for an unchanged one.
- The revision in the boot context follows. Otherwise a reloaded page would report the old one.
- Helpers to reuse, in `src/core/comments/`: `threadChangeLines.ts`, `threadChangeUpdate.ts`,
  `threadHtmlScan.ts` and `threadCreateChange.ts`.
- An update that cannot be applied exactly to the record leaves it marked outdated, and the paths of
  today then apply. The comment cases of section 5 must not take this way out.

Places that read the outdated mark, to check one by one: `webview.ts`, `pageDocument.ts`
(`assignWebviewHtml`, `renderOutdatedRecord`, `noteOutdatedReload`), `plantUml.ts`, `hostEvents.ts`
and `contentPatchDelta.ts`. Two of them need a change:

- **Recreated webview** (`src/session/pageDocument.ts`, called from `src/session/pageMessages.ts`).
  VS Code loads the HTML of the last assignment, which is older than the comment. The host must load
  the current record, with a fresh nonce and no render.
- **Settings change** (`src/session/hostEvents.ts`). Today an outdated record leads to
  `refreshPreviewDocument`, and any other record to `updatePreview` with the last good render. That
  render is older than the comment, so showing it would remove the comment. The host must detect that
  the last good render is older than the text shown, and render the current text in that case.

### The page knows the markers it added

- `src/page/modules/contentMorph.ts` keeps `hostElements`, the list of the top-level elements that
  came from the host. `src/page/features/threadChange.ts` adds and removes markers without updating
  that list. The next delta is then refused ("Surgical content patch delta did not match the loaded
  page."), and the page is loaded.
- The fix: `contentMorph.ts` offers a function that brings `hostElements` and what it recorded of the
  touched blocks to the new state, in document order and without the elements the page added for
  itself. `threadChange.ts` calls it after it applied an update.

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
- No existing test is weakened. The only assertions that change are in
  `test/session/threadChangeSession.test.ts`:

| Line at `230f888f` | Today | Why it changes |
| --- | --- | --- |
| 156 | The record is outdated after the page confirms the change | The record holds the new text |
| 255 | The record is outdated after the page took a change away | The record is already current |
| 264 | A render was asked before the next load | The record is loaded with the comment, without a render. The count of renders next to it goes from 1 to 0. |

- No maximum of `PERF_KPIS` (`test/shared/perfKpi.ts`) is raised, and no dependency is added.
- A file has at most 800 lines in `src/` and 1,500 in `test/`. `skills/` is not touched.
- Read `requirements/guidelines/requirements.guidelines.md` and `project.guidelines.md` first. Read
  each requirement below against the new code and correct it where it differs. A new requirement is
  made with `okfreq new`, as `proposed`. Markers move with the code. Run `just requirements-update`
  and add an entry to `requirements/tiers/log.md`.
- One commit for this step.

Requirements to read, with their ids at `230f888f` (prefix `SwRS-MDOKFSTUDIO-`):

| Id | Former id | Subject |
| --- | --- | --- |
| `WORK-015` | `LIFE-069` | A render updates the page in place |
| `WORK-016` | | A render that cannot patch loads a new page. S2: content limits. S7: page created again by VS Code. |
| `WORK-020` | `LIFE-119` | The reading position survives updates |
| `REVIEW-005` | | Baseline of the side-by-side diff |
| `REVIEW-043` | `REVIEW-223` | Few elements restyled when a comment is saved |
| `REVIEW-044` | `REVIEW-224` | A posted thread list changes only the threads that differ |
| `REVIEW-076` | | Thread-only change without a render |
| `TABLE-027` | `TABLE-127` | A patch keeps the move handles |
| `FM-002` | | Properties table setting; marker on `patchPropertiesTable` |
| `TRUST-022` | | Sanitized in chunks equals sanitized whole |

The verification notes of `WORK-016` say that the size limit is untested. This change adds the test.

## 5. Evidence

### Counters

Documents of 250 and 1,000 blocks, rendered by chunks. Each test runs the shipped code at the head
under test. Its red output on the code before the step is kept in `evidence/`.

| Counter | Expected |
| --- | --- |
| Page parses per keystroke | 0 |
| Page parses per frontmatter refresh | 0 |
| Whole-page texts built per keystroke | 0 |
| Full plans run per keystroke | 0 |
| Whole pages parsed for the baseline of the side-by-side diff | 0 |
| Characters of `previewContentPatch` for the edit that follows a thread-only change | Equal within 10 % at 250 and 1,000 blocks |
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
| Comment created or deleted: 0 renders, and the record equals a full render of the new text | Session test |
| Webview recreated after a comment: the comment is shown, 0 renders | Session test |
| Settings changed after a comment: the comment is shown | Session test |
| Baseline from the parts equals the baseline from the whole page; its refusals stay | `test/session/baselineDiff.test.ts` |

The Chromium test of creation and deletion is named in `test:breakout` of `package.json`. The job
`visual` runs it with `STUDIO_REQUIRE_CHROMIUM=1`. Under `test:unit` alone, it would be skipped where
Chromium cannot start.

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

| Job | Runs | Last five green runs on `main` | Room |
| --- | --- | --- | --- |
| `static` | Host and session tests | 7:24, 6:18, 8:09, 5:15, 6:24 | Over 7:30 once: keep the counter tests small |
| `visual` | The new Chromium test | 5:44, 4:44, 6:11, 4:55, 6:07 | About 1 min 20 s |
| `visual-4` | Nothing new | 13:32 in the run of `230f888f`; 15:08 in run 49794812206 | None: add nothing here |

## 6. Campaign to run later

The PR body lists this command for the owner's idle machine, and says that the margins are unverified:

`just perf-campaign --document 500k,2m --journey open,type,live`

The margin to check is 20 % on `keyToPreview`, document `2m`.

## 7. Out of scope

- Step 3: what the page touches for an edit (`part-a-step-3-page-touches-only-chang`).
- The performance campaign and its figures, and
  `docs/performance/2026-12-11-performance-analysis.md`.
- Stale `aria-owns` (`radio-aria-owns-stale`), comment actions (CR-617), CR-619 and CR-629.
- The source text posted after each render: a known limit.
- Where the chunks are cut. Lines added in the first section, the thread block of a comment included,
  can move the later cuts, and the whole content is then posted. This limit is older than PR #710. The
  documents used as evidence keep their cuts.
- The constructs that keep the full render, and the JAR engine.
- Thread storage, a new CI job, a change of the `perf` gate, and a release.

## 8. Questions for the Chief of Staff

1. Which change closes the inbox item `make-a-page-patch-cost-follow-the-change`? The answers of this
   folder, given before the split, say this one. The answers of the step 3 folder say step 3.
   Recommended: step 3, because the item is about the cost of a page patch. Until this is answered,
   this change does not close it.
2. `01-intent.md` of this folder still describes both steps. Who cuts it down to step 2?
