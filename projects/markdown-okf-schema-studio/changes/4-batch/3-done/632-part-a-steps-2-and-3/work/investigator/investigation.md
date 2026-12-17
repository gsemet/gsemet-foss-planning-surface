# CR-632 investigation: an edit costs the host only what it changes

Base: `d6d48aae` (CR-624's branch; it holds CR-617, 619, 631, 622, 630, 626). Read only: I ran no build,
test, `just`, `okfreq` or CLI command, and wrote no file but this one. Paths are relative to the worktree
`markdown-okf-schema-studio.worktrees/batch-15-CR-632` unless noted. Line numbers are at `d6d48aae`.

## 0. Findings that change the plan

1. **The Chromium test of the spec cannot be `test/host-web/editEqualityInChromium.test.ts`.** That file
   exists (CR-614), and it runs under `test:equality` (jobs `visual-2/3/4`, shards), not under `test:breakout`
   (job `visual`, part 1). `test_workflows.py:387` asserts `"editEquality" not in scripts["test:breakout"]`.
   The new Chromium cases (comment then edit) need a new file, for example
   `test/host-web/commentThenEditInChromium.test.ts`, named in `test:breakout` (`package.json:486`) and in
   `chromium_files` of `test/build/test_workflows.py:380-386` (host-web tuple at line 385). Put the new
   Chromium cases there and not in `editEquality*`: `visual-4` has no room. The "web host test in
   `editEqualityInChromium.test.ts`" for "delta planned first" is better a host test (see section 6).
2. **The requirement ids are the ones the spec names.** The mapping file (`requirements/id-mapping-2026-12.md`
   lines 591, 592, 596, 480, 659, 565, 531, 532, 493) gives: LIFE-069 -> `WORK-015`, LIFE-071 -> `WORK-016`,
   LIFE-119 -> `WORK-020`, TABLE-127 -> `TABLE-027`, TRUST-104 -> `TRUST-022`, REVIEW-257 -> `REVIEW-076`,
   REVIEW-223/224 -> `REVIEW-043/044`, REVIEW-006 -> `REVIEW-005`, FMSCHEMA-004 -> `FM-002`. All exist as
   `requirements/tiers/swrs/<scope>/SwRS-MDOKFSTUDIO-<ID>.md`. Prefix `SwRS-MDOKFSTUDIO-`.
   Scenario counts now: WORK-015 has S1-S14 (S11 chunked patch, S12 refused chunk delta, S13 edited page
   equals fresh load, S14 reference construct per chunk); WORK-016 has S1-S7 (S2 content bounds, S6 the 2 s
   wait, S7 page created again by VS Code); WORK-020 has S1-S9 (S5 lines added above the anchor); TABLE-027
   has S1-S6; TRUST-022 has S1-S3. FM-002 is implemented by `patchPropertiesTable` (marker at
   `src/session/features/frontmatter.ts:465`). The spec says the verification notes of WORK-016 call the size
   limit untested: add the test and drop the note.
3. **Counter test infrastructure exists.** `test/core/preview/contentPatch.test.ts:344-394, 484` already counts
   page parses (`parsedPageCount`); `test/host/lifeReq.requirements.test.ts:1220-1247` (tests E3, R3, math)
   asserts exact parse counts through the host. Put the new counters beside these, small documents only for
   `static`'s sake.
4. **`pageParseCounter.ts` is exported through `contentPatch.ts:94`** (`export { parsedPageCount }`). Two new
   counters (whole-page texts built, full plans run) should be exported the same way so tests keep one import.

## 1. Delta planned first (`src/session/features/rendering.ts`, `src/core/preview/contentPatchDelta.ts`)

Entry: `showPreview` in `rendering.ts` (~207-377). Today the order is: `buildPreviewWebviewHtml` -> `setPageStatus`
(builds the whole text) -> guards -> `planContentPatch(pageForPlan(previous), pageForPlan(page))` (parses both
pages when there is no description) -> after recording, `planContentPatchDelta(previousWebview, webview)`.

Smallest change:
- Move `planContentPatchDelta` before `planContentPatch`; run the full plan (and count it) only when there is no
  delta. `contentPatch.contentHtml` is then needed only on that branch. Keep the existing guards
  (`incrementalUpdates`, identity/path, `pageHasStage`, nonce, `runtimeContextKey`, `sameResourceRoots`,
  `diagnosticsFitPatch`).
- The delta planner has no shell comparison today; `planContentPatch` supplies it. So the planner must gain it
  (section 2), or the order change would let a changed shell through. This is the main correctness risk.
- Counter: a `countFullPlan()` in `planContentPatch` (one place, `contentPatch.ts`), so any caller counts.

## 2. Delta checks every part (`contentPatchDelta.ts`, 119 lines)

`planContentPatchDelta(previous, next)` takes `ChunkedWebviewSummary` (`sanitizedChunks`, `propertiesTableHtml`,
`blankRunsHtml`, `hasAlignedFloat`, `outdated`). It returns undefined when previous is outdated, fewer than 2
chunks, or the tables differ, and only `isPatchableFragment(replaceHtml)` (length <= `MAX_PAGE_TEXT_LENGTH`,
no `nonce=`, no `<script`) is checked. Kept chunks, the table and the blank runs are not.

Smallest change:
- Add shell equality: `description.key` of both records (`shellKeyOf` already normalises nonces, runtime scripts,
  theme tokens and the status region). When a record has no description (PlantUML JAR page), fall back to the
  parse (`extractMainContent`/`shellKey`), counted by `countPageParse`. The spec's "page without a description,
  equal shells: the delta is sent" is this branch.
- Check each part for `nonce=` and `<script`: kept chunks, changed chunks, table, blank runs. Remember the check
  per chunk (a field on the `SanitizedChunkSummary`, or a `Map` keyed by chunk `key`) so a keystroke checks the
  changed chunk only. Total length is the sum of the parts' lengths <= `MAX_PATCH_CONTENT_LENGTH`
  (`contentPatch.ts:42` = `MAX_PAGE_TEXT_LENGTH` = 20 MiB, `hostToPage.ts:568`). Add the 20 MiB + 1 test
  (WORK-016 S2). `hostToPage.ts:592-605` validates the sizes again on the page side; keep those.
- A refusal from the delta must fall back to the full plan (still counted) and then to loading the page; do not
  swallow it.
- Unit test: shells that differ -> undefined (new, in `test/host/contentPatchDelta.test.ts`, 47 lines, or a core
  test beside `test/core/preview/contentPatch.test.ts`).

## 3. The record keeps parts (`src/session/webview.ts`, 439 lines; `previewStatus.ts`; readers)

Today `buildPreviewWebviewHtml` builds `content = propertiesTable + parts.content` (a join of every chunk plus
blank runs), `page = shell + content + after`, and `description {html: page, contentStart, contentEnd, key}`.
`setPageStatus` then rebuilds the whole text again to insert the status region after `<body ...>`.
`injectDiagramRenderers(page, parts.content, ...)` scans the whole content (`diagramScripts`,
`src/core/render/diagramKinds.ts:218`, uses `includes(marker)` so it can run per chunk and be cached).
`rewriteSphinxHtmlChunks` (`src/core/security/incrementalSanitize.ts`) joins `sanitizedParts` into
`parts.content`; `skipCombinedHtml` already exists for the combined html.

Smallest change:
- A record holds: shell prefix (up to the content start, with the status region), properties table, chunk list
  (`sanitizedChunks`, already there), blank runs, shell suffix, and `description.key`. The whole text is built
  by one accessor function, `wholePageOf(record)`, memoised on the record object, and it counts "whole-page texts
  built". A small or non-chunked document keeps a single content part, so it gets the same text as today.
- **Do not use a lazy `html` getter.** At least 11 sites do `preview.webview = { ...preview.webview, ... }`
  (`pageDocument.ts`, `frontmatter.ts`, `threadChanges.ts` `applied`, `rendering.ts`, tests): an object spread
  evaluates the getter and builds the text. Keep `html` as an optional memo field and make readers call the
  accessor. Spread then copies the memo and the parts, which is right.
- Readers to move to the accessor (all must give today's text): `pageDocument.ts` (`assignWebviewHtml:51`,
  `setPanelHtml ~155`, `freshNonceRecord ~186`, `setStatus ~203` using `setPageStatus`, `reloadFullDocument:415`),
  `plantUml.ts:106-138` (reads html/description; its `outdated` check at 106), `pageMessages.ts:365`,
  `sessionFactory.ts:164`, `host-vscode/testHooks.ts:172`, `rendering.ts:538-543` (`setMissingSource`),
  `frontmatter.ts:487-503`. `htmlExport.ts:91` and `comments.ts:751` read only `resources`. Many integration
  tests read `preview.webview.html` through the hooks: keep the property readable (the memo, filled on demand by
  a hook) so they stay unchanged; check them with a grep on `webview.html` before the step.
- `setPageStatus` becomes an edit of the shell prefix part only (the status region is before the content).
- Sanitizer counter: `countPageParse()` at `incrementalSanitize.ts:134` is unconditional after the
  DOCUMENT_LEVEL_TAG check; make it count only when every chunk is parsed (none when one comes from
  `sanitizeCache`). A small document is one chunk, so tests E3 and R3 keep 1.
- Pages with a PlantUML JAR diagram have no description: they keep the old whole-text path. This is the
  fallback, not a bug; say so in the PR.
- File sizes: `rendering.ts` is 657 and `webview.ts` 439 of the 800 allowed. Put the record type, the accessor
  and the part edits in a new file under `src/session/` (for example `pageRecord.ts`) so neither grows much.
  A new file also needs layer checks (`just check` import boundaries): it imports no `vscode`.

## 4. Frontmatter refresh (`src/session/features/frontmatter.ts:465-505`, `src/core/frontmatter/propertiesTable.ts ~345`)

`patchPropertiesTable` (marker FM-002) calls `replacePropertiesTableInPage(preview.webview, markup)` ->
`replacePropertiesTableEdits(html, markup)`, which parses the whole recorded page with parse5
(`sourceCodeLocationInfo: true`) and is deliberately left out of the parse count. It sets
`recordedTable = propertiesTableHtml === undefined ? {} : {propertiesTableHtml: markup}` and then, when the page
is ready for the stage, updates `preview.webview` and posts `postPropertiesTable`; else it calls
`rendering.setPanelHtml`. Called from `refresh()` (debounced ~400 ms, ~409) and link enrichment (~397).

Smallest change: replace only the table part of the record (and `propertiesTableHtml`), found from the
description (the table is the first child of the content: `contentStart`), with no parse. A record without a
description still parses, and that parse must call `countPageParse()` (it does not today: this is why the
refresh counter needs a red run on old code with the counting added only; PR body states it). Skip the work when
the new markup equals the old one. Keep `replacePropertiesTableInPage` for the description-less case only.

## 5. The record after a comment (`src/session/features/threadChanges.ts`, 260 lines)

`ThreadChangeController.applied()` today only sets `outdated` and the follow-ups. `send()` has already put
`claim.after` and the new revision into the stage and posted `previewThreadChange` with
`{update: ThreadChangeUpdate, threads, movedDiagnostics}`. The record keeps the text before the comment.

Smallest change: in `applied()` (and no earlier: the record must stay as the page shows it until the page
answers), apply the same `ThreadChangeUpdate {lineMap, blankRuns, remove, add}` to the record parts, exactly as
`src/page/features/threadChange.ts` does (`renumber`, removals, `addMarker`, `RUNS_ATTRIBUTE`). Reuse
`src/core/comments/threadChangeLines.ts` (`renumberLine`, `renumberIdentifierList`, `LINE_ATTRIBUTES`,
`IDENTIFIER_ATTRIBUTES`), `threadChangeUpdate.ts` types and `threadHtmlScan.ts`. A pure function
`applyUpdateToRecord(record, update)` in `src/core/comments/` (or `src/core/preview/`) with a string-edit
implementation keeps host and page agreeing; test it against the page's DOM result for the same update (the
page already has `test/page/` thread-change tests to copy corpora from).
What the record must change, each with a test: every `data-line`/`end-line`-style attribute and identifier list
by `lineMap`; the chunk `startLine`s; marker add/remove (which also changes top-level element counts of the
touched chunks, `topElementCount`/`blockCount`); the changed chunks get new keys (the chunk keys are content
hashes, so a chunk the update touches is a different chunk); `blankRuns` and `blankRunsHtml`; the status region
and `webview.diagnostics` shifted (`shiftedDiagnostics`/`movedStatusLines`, already exported from
`threadChanges.ts`); the boot-context revision in the shell (the JSON `data-...` element made by
`injectRuntimeFile`, `webview.ts:139`; the page sets `context.revision = newRevision` at
`page/features/threadChange.ts:331`). Check that `shellKeyOf` leaves the revision out of the key, or the next
delta is refused on shells. Not found yet: where `shellKeyOf` handles it; read `pageDescription.ts` for that.
When the update cannot be applied exactly (a chunk not found, a count that disagrees), keep today's outdated
mark: this is the accepted fallback and it keeps its own test. The comment actions of the spec table (create,
reply, resolve, reopen, move, retarget, delete; whole blocks and a passage) must not use it. Some, such as reply
and resolve, change only a thread's JSON and no marker; the update is then small. Where one of them is rendered
by the host today, the test asserts that render and the PR lists the action.

`outdated` readers to correct (the record is no longer outdated after a comment):
- `pageDocument.ts:56` (`assignWebviewHtml`), `renderOutdatedRecord` (97-105), `noteOutdatedReload` (113-124).
  After the fix a recreated webview reports an older revision than the record's, on the same requestId. The
  host must load the record (fresh nonce via `freshNonceRecord`, then `assignWebviewHtml`) with 0 renders.
  Existing `reportsReloadedDocument` needs `requestId !== stageRequestId`, so it does not match; add the
  revision test to `noteOutdatedReload` (rename it, or add a sibling), called from `pageMessages.ts:354-367`.
- `hostEvents.ts:~506-518` (settings changed): `lastGood && session.webview.outdated` -> render the current
  text; `lastGood` is the queue's last render result and it predates the comment, while the stage is mutated by
  `send()` (`stage.sourceText`, `activeDocumentRevision`). With no `outdated` mark, `updatePreview(session,
  lastGood)` would show the old render and lose the comment. A marker that survives is needed: compare the
  revision of `lastGood.stage` with the one in the record (keep a `renderedRevision` on the record, set by
  `showPreview`, not moved by `applied()`), or send the record to the page instead of `lastGood`. Prefer the
  first: one number, no new state machine. Test: "Settings changed after a comment: the comment is shown".
- `plantUml.ts:106` also reads `outdated`; keep its meaning for the fallback.

## 6. The page records what a comment changed (`src/page/modules/contentMorph.ts`, 525 lines; `src/page/features/threadChange.ts`, 343)

`applyThreadChange` renumbers the DOM and adds/removes markers but never touches `contentMorph`'s records:
`hostElements` (the top-level elements in document order) and the `sources` WeakMap
(`Recorded {key, position, source?}`). Two failure modes the Chromium tests must show:
1. After a marker is added/removed, `hostElements` has the wrong count: `applyDelta` refuses (count check), the
   host sends the whole content (a page load of the content, not a page document), which is a slow path, not wrong.
2. Recorded `position` and `key` hold the old line numbers: a block that the thread moved keeps a stale
   `data-line` when an edit later brings it back to its old line (the "comment, then an edit that brings a block
   below it back to its former lines" case). This is a wrong page and the test is red today.

Smallest change: a function `rebase(update)` on the content morph (`rt.parts.contentMorph`, `pageRuntime.ts:203`),
called at the end of `applyThreadChange`. It rebuilds `hostElements` from the DOM (top-level children of
`#sphinx-myst-preview-content`, leaving out page-added elements: insert points, `sphinx-preview-blank-lines`,
and use what `record()` uses at startup, `runtime.ts:116`), and for every moved block re-derives `position` and
`key`. Do not reuse CR-631's `shiftRecordedPosition`/`shiftRecordedKey`: they take one constant delta, and a
`lineMap` is a step function with sticky ends. Use `mapLine`/`renumberLine(value, lineMap, name)` per attribute
as `renumber` does, and the same `LINE_BEARING_SELECTOR`. Simplest correct option: re-run the startup `record()`
after `renumber` over the whole content; it is linear and the comment action is rare. Check its cost against the
existing restyle test (`commentRestyle`, at most 100 elements restyled, REVIEW-043) - a re-record reads
attributes, it does not restyle. Then `morphKey` hashes must equal those of a fresh load: that is the equality
test.
Pitfall: `shiftSubtreePositions` already exists for the delta path; do not call both on one change.

## 7. Baseline diff (`src/session/features/baselineDiff.ts`, 72 lines)

`renderBaselineContent`: `renderPreviewDocument`, then `buildPreviewWebviewHtml(...)` with no `renderedChunks`,
then `extractMainContent(page.html)?.inner` (a whole-page parse). Refusals: inner longer than
`MAX_PATCH_CONTENT_LENGTH`, or `/nonce\s*=|<script/iu`. Smallest change: pass `result.htmlChunks` and
`blankRunsHtml` as `showPreview` does, build the content from the parts (properties table + chunks + blank
runs), and check the refusals on the parts with the check of section 2 (one helper for both). A document not
rendered by chunks keeps the current path. Tests: `test/session/baselineDiff.test.ts` (`@tests_req
REVIEW-005#S1`) - add "from the parts equals from the whole page" and the counter (0 whole pages parsed); keep
the refusal tests.

## 8. Counters (`src/core/preview/pageParseCounter.ts`, 20 lines)

Add `countWholePageBuilt()` (in the accessor of section 3) and `countFullPlan()` (in `planContentPatch`), with
`wholePagesBuilt()` and `fullPlansRun()` readers, and correct the header comment. Documents: 250 and 1,000
blocks with headings, rendered by chunks (>= 16,384 characters and 120 lines, no full-render construct:
`incrementalCorpus` `documentOf(sections(n))` already gives such documents; `sections(120)` is used by
`test/host/contentPatchDelta.test.ts`). Characters of `previewContentPatch` are readable from the posted
message in `hostHarness` (`host.postedSince(from, "previewContentPatch")`). The "within 10 %" tests compare the
patch of an edit that follows a thread-only change (comment in a chunk far from the edit) at 250 and 1,000
blocks.

## 9. Existing tests whose assertions change (base line numbers)

`test/session/threadChangeSession.test.ts` (640 lines), spec line -> this base:
- spec 156 -> lines 172 and 181 (`deepEqual(outdated, {asked:false})` after the page's confirmation); the test
  name "the page's confirmation marks the record outdated..." must be renamed. Line 154 (`undefined` before the
  answer) stays.
- spec 255/264 -> test at 274-290 "a record the page took a change away from is rendered before it is loaded
  again": line 280 `assert.ok(outdated)`, 287 `renders.length === 1`, 288 `readyRequestId === undefined`,
  289 `outdated?.asked === true`. After: not outdated, 0 renders, the record is loaded with the comment. Rename.
- Lines 203, 226, 244 assert `outdated === undefined` on the fallback/overtaken paths: unchanged, they stay
  green (they are the fallback guard); check them one by one.
- Fixture `show()` builds a bare record (`html: "<html><body><main id=...></main></body></html>"`, no
  description): it must get a record built as a render builds it (through `buildPreviewWebviewHtml` with
  chunks) or the follow cannot happen. Keep a second bare record for the fallback test.
- `test/build/test_workflows.py:380-386`: add the new file name to the host-web tuple (line 385) with the same
  order as `package.json`.
Unchanged but affected: `test/host/lifeReq.requirements.test.ts` E3/R3 (1 parse), `test/host/contentPatchDelta.test.ts`
(still asserts a delta with empty `contentHtml`), `test/core/preview/contentPatch.test.ts` (0-parse plans),
`test/session/frontmatterOnce.test.ts`, `test/session/linkEnrichment.test.ts` (read `webview.html`),
`test/page/contentPatchDeltaInChromium.test.ts` (CR-631), the whole `test/host-web/editEquality*` and
`test/page/editEquality*` set.

## 10. Risks

- Equality is the rule: the host record after a comment must equal a render of the new text. A byte-exact string
  edit of the record is fragile against whitespace between tags; `threadCreateChange.ts` already proves
  "page equals page with markers taken out once lines follow the line map" for creation, so lean on its proof,
  and make the follow-up fall back whenever it returns undefined.
- Spread defeats lazy getters (section 3). Memo field plus accessor.
- `lineMap` is not a constant delta (section 6).
- `lastGood` staleness after a comment (section 5): a missed detection shows an old page, with no error. One test
  per path (settings change, webview recreated).
- The fallback is accepted, so a green test can hide a record that never follows. Each action test must assert
  `outdated === undefined` AND the record equal to a full render, not either alone.
- Status region and diagnostics: both live in the record and in `stage.diagnostics`; shift both with the helper
  CR-617 gave (`shiftedDiagnostics`, `movedStatusLines`).
- Files: `rendering.ts` 657, `webview.ts` 439, `frontmatter.ts` 623, `hostEvents.ts` 585, `contentMorph.ts` 525
  against 800. New code goes in new files.
- Markers (`@implements_req` WORK-015/016/020, TABLE-027, FM-002, TRUST-022, REVIEW-076) must move with moved
  code: grep them before moving anything; `just requirements-lint` checks.
- PlantUML JAR pages have no description: the old path stays, with the old costs. Not shown in the web host.
- CI time: `static` already over 7:30 twice; counter tests with 250/1,000 blocks and several comment actions can
  add seconds. Measure; use the 250-block document for the matrix of actions and 1,000 only for the counters.
  `visual` runs `test:breakout` (part 1): one new file, re-measure after CR-631's. Do not put anything in
  `test:equality` (`visual-4`).
- Scope: this is a wide change in one commit; the stack order of the spec has later CRs. Do not touch `skills/`.

## 11. Questions for the user

None. Where I found a difference with the spec (the Chromium file name), the plan above decides.

## 12. Evidence plan

Kind of change: internal performance and correctness of the host (counters), a fix of the page after a comment
(visible only as a rejected delta and, in one case, a stale line number), and one change of requirement text. No
visual change: the PR "Impacts" says "No visual change" with that reason (project rule: `pull-request.guidelines.md`,
"Screenshots in the PR"). No screenshot is taken.

What shows it, before and after:
- Counters (section 8): the named tests print the counts (page parses, whole texts, full plans, baseline
  parses; characters of the patch at 250 and 1,000 blocks). Technique: `node --test` on the compiled test, through
  `just check` for the gate; for the red run, the same test files with the counting added on the old code
  (stash is forbidden: use a scratch copy of the counting commit, not `git stash`), output kept in `evidence/`.
  The refresh counter and the two new counts have red runs on the old code plus counting only (the PR body states
  this exception); the plain one-word edit counter is a guard, green before and after, reported as such.
- Behaviour: the session tests of the comment actions (create, reply, resolve, reopen, move, retarget, delete; whole
  blocks and a passage; plus small document for create and delete), the diagnostic test, webview recreated, settings
  changed, the fallback test. The Chromium file (comment created, deleted, then an edit: delta accepted and no
  page load; the former-lines case equals a fresh load) is run with `STUDIO_REQUIRE_CHROMIUM=1 npm run
  test:breakout` (or the file alone through `scripts/node-test.mjs`); the former-lines case is red on the old
  code, and its red output is kept in `evidence/`.
- The equality tests can fail: one deliberate defect in this step's code (for example the record not shifting
  one `data-line` or `id` attribute) is run against `test:equality`; it must turn an ordinary case red, not one
  of the 45 `todo` cases. Keep the red output in `evidence/`; do not commit the defect.
- Gates: `just check`, `just requirements-lint`, `just requirements-update`, `just security-scan`,
  `just preflight` green; the log entry in `requirements/tiers/log.md`; durations of `static` and `visual` at the
  final head from the CI run; the heavy run URL from `gh workflow run ci.yml --ref <branch> -f heavy=true`.

What cannot be shown here:
- The speed and memory gains of the whole change at 500k-2m characters: that is the perf campaign
  (`just perf-campaign --document 500k,2m --journey open,type,live`, margin 20 % on `keyToPreview`, document
  `2m`). It is listed in the PR body with "margins unverified"; I do not run it.
- The PlantUML JAR in the web host and in the real VS Code window: only the existing integration jobs
  (heavy run) show it.
- That `static` and `visual` stay within their time room: only the CI run at the final head shows it.
