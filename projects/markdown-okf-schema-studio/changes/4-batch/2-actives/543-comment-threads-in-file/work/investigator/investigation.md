# CR-543 investigation: review comment threads stored in the Markdown file

Read at worktree head `8a9df92f` (clean, still clean). Paths are repo-relative. `src/` is omitted when obvious.
"(probe)" = checked by running `renderMyst` on prepared inputs; the probe scripts were removed afterwards.
No test, gate or preflight was run by me. No command was refused.

## 1. Smallest change and rounds

1. New pure module `src/core/comments/inFileThreads.ts` (split if near 800): parse (states, reasons, ranges),
   escape/unescape, limits, edit plans (`TextEdit[]`), placement plus re-parse verification, selection to offsets,
   and `stripCommentMarkers(line)` for the source-level readers.
2. New renderer pipeline step that turns `COMMENT` nodes into hidden elements and removes thread blocks.
3. New host module `src/session/features/documentComments.ts` (read, merge, apply, move a JSON thread).
   `comments.ts` keeps the JSON side and loses `persistAnchors`.
4. Page: range highlight between marker elements, richer create message, orphan reason, setting off, Thread action.

Suggested rounds (3 at most, keep one for rework):
- Round 1: items 1 to 3, protocol change, core/render/host tests, their requirements.
- Round 2: item 4, setting text, docs, skill, glossary, CHANGELOG, visual fixture, integration tests, StRS changes.
- Round 3: reserve for Verifier findings. Requirement markers move with the code in each round.

## 2. Map per area of "What changes"

### 2.1 Core format (`src/core/comments/`)
Reuse:
- `commentStore.ts`: `newId("t_"|"c_")`, `formatId`, `hashText`; imports only `commentModel` and sha256 (page-safe);
  `createCommentStore(io).update` (line 63, per-file queue, refuses symlink/invalid/too large, atomic write).
- `commentModel.ts`: limits 11-14, `isValidAnchor` 223, `normalizeBody` 233, `addThread` 241, reply/resolve/delete
  259/274/286, `parseSidecar` 152, `sidecarNameFor` 91.
- `inlineThread.ts`: `formatThreadDate` 71, `cleanThreadAuthor` (about 78, not exported: export it),
  `threadDeleteRange` 158 (exported).
- `textEdit.ts`: `TextEdit`, `EditRefusal`, `applyTextEdits`, `sourceLines`.
- Parsing "what the parser sees as HTML": `core/mapping/rawCopyScan.ts` `scanSource` 183 (block nodes with line ranges:
  fence, code, icode, html, quote, alert, item, table, atx, setext, footnote; `lineOf`, `enclosingNodes`);
  `core/syntax/markdownSyntax.ts` `advanceFence` 20, `frontmatterRange` 42; `core/edits/findReplace.ts`
  `hiddenSpans` 132 (does not exclude HTML comments). The extension host already loads `mystRenderer`
  (`host-vscode/activation.ts:18`), but myst nodes give lines only, no inline columns. `markdown-it` is not a direct
  dependency (transitive, in `overrides`).

Selection mapping (see question Q1):
- `findReplace.ts` `sourceOccurrences` 189 / `planFindReplace` 209 (TOOLBAR-012) is only flexible on whitespace. It
  fails across `**`/`_`, entities, escapes, `> ` and list prefixes, link syntax, markers.
- `core/mapping/rawCopyAlignment.ts` is far stronger: `buildLineTable`, `renderedCharacters`,
  `alignRendered(source, table, firstLine, lastLine, rendered): SourceSpan[] | undefined`, one span per rendered
  non-blank character; handles emphasis, code, escapes, entities, links, block markers, fences; skips `<!-- -->`.
  It returns undefined instead of guessing, which fits "widen to the top-level block".
- JSON move: `anchoring.ts` `reanchorThreads` then the same mapper (anchoring.ts line 122 already strips comments).

Placement rules to implement and test (probe):
- Marker at the start of a line's content (paragraph start, later line, quote line, alert first body line, backtick
  directive body) turns the line into an HTML block. Confirms the spec rule.
- Markers adjacent to `**`, `_`, `~~` create or destroy emphasis (flanking): `a<S>**(x)**<E>b` becomes strong,
  `**foo.<E>**bar` differs from `**foo.**<E>bar`, `_foo_<E>bar` becomes `em`. Verify each placement by parsing with
  and without, then move or widen. A fixed list of rules is not enough.
- `# Title <E> #` leaves a trailing space. Image alt text keeps the raw marker. A block marker between ordered list
  items splits the list: always widen to the whole top-level block.
- A block marker between `(label)=` and its heading detaches the label: put it before the label line.
- A `details` block preceded by a marker gained class `okf-html-block` / `data-okf-tag` (verify).
- Data loss: an unclosed fence, `<!--` or `<pre>` at the end of the document swallows an appended thread block. Re-parse
  the planned text and require the thread and its markers to be seen before applying, and before removing a JSON entry.
- Thread block bodies containing fences, `:::`, `{toctree}`, `[TOC]`, `$$`, `---`, `details`, blank lines, `svg`,
  labels or footnote definitions render the same (probe): bodies are safe once `<` `>` `&` are escaped.

### 2.2 Render
- `core/render/commentMarkers.ts`: regexes about 37-41, `SKIP_PARENTS` 44-48 (includes `link`, `linkReference`),
  `PHRASING_PARENTS` 51-53, `commentText` 58, `commentBodies` 69, `isCommentHtml` 77, `threadNode` 128 (REVIEW-167),
  `commentNode` 160 (REVIEW-133/003), `convertCommentMarkers` 231. 260 lines.
- `mystRenderer.ts` (507) pipeline: includes 319, toctrees 337, toc markers 368, bare URLs 387, comment markers 389,
  html tag lines 396, raw details 398, anchors 404, box source lines 411.
- Real break (probe): a heading holding markers, with `[TOC]`, gets id
  `---commentc1start---title-here---commentc1end---` and the TOC shows the raw comments, because `mystToc.ts`
  `textOf` 31-33 (also `slug` 60, `collectHeadings` 69-100) reads `html` node values and runs before step 389.
  Same hazard in `mystInlineTransforms.ts` `normalizeAnchors` (about 44-110). Fix: a new step after includes and before
  toctrees that converts marker nodes (no `value`) and removes thread block nodes. This also covers link text
  (skipped parent) and included files.
- Emit markers as empty hidden elements without `data-line`; avoid class `okf-comment` (page code treats it as a chip).
- Comment skipping to check: `mystGridToctree.ts:480-482` (753 lines), `mystBoxLines.ts:184-192`,
  `mystBlockTransforms.ts` about 155-195, `mystInlineTransforms.ts:356`.
- Source-level heading readers that will see markers (use the shared strip helper):
  `core/navigation/previewNavigation.ts` `markdownFragmentRange` about 25-88 (TOOLBAR-102; `{#id}` and `^block` regexes
  anchored at `\s*$`), `core/mapping/mystTargets.ts:31`, `core/mapping/dropReferences.ts:50`.
  Page `tocColumn.ts` `headingText` 183-197 removes `.okf-comment` only.
- Export: `core/export/chromeMarks.ts:50-51` already drops any `data-okf-comment*` element; `exportContent.ts:44`.

### 2.3 Host
`session/features/comments.ts` (610, headroom 190):
- routes 116-119; `dirtyInEditor` 123; `readSidecar` 135; `post` 155-258 (REVIEW-012, REVIEW-219 at 199);
  `openRevision` 261; `currentDocumentText` 268; `shiftForEdits` 281 (REVIEW-094); `persistAnchors` 318-375
  (REVIEW-119, TRUST-005: remove, with `warnAnchorsNotSaved`); `moveSidecars` 389 (REVIEW-125, keep); watch 432-446;
  `schedule` 452; `writeComment` 483-513 (`file:` refusal "save the document first.", dirty sidecar, `resolveAuthor`);
  `postResult` 516; `answer` 541 (TRUST-090); handlers 558/570/582/593.
- `post` and `shiftForEdits` are sidecar-centric (early returns 167, 176-177, 243, 246; `!view` skips rescheduling).
  A document with threads and no sidecar must post on every change; an unreadable sidecar must not hide document
  threads.
`session/features/sourceEdits.ts` (665, headroom 135, do not add the new flow here):
- `handleThreadChange` 218-269 (REVIEW-186) is the model: open-edit refusal, `currentPreviewDocument` else
  `STALE_REQUEST`, plan, revision recheck "The document changed meanwhile. Try again.", `apply` 75 =
  `applyWrittenEdits(..., {ownUndoStep: true})`. Extract that sequence rather than copy it. It also needs the
  setting-off refusal (old `<!-- THREAD` messages).
- `sessionDocuments.ts`: `isDocumentEligible`, `currentPreviewDocument`, `applyWrittenEdits` (throws
  `READ_ONLY_FILE` when applied but text unchanged).
- `session/pageMessages.ts`: gates 71-72 and 87-90; line 128 overwrites `revision` with the stage's, so
  `previewCommentCreate` is not revision-checked. The host must check the staged revision against the document and
  verify the selected text and occurrence at the named lines, else "The document changed meanwhile. Try again."
  (the compose box may hold an old anchor).
- Callers: `hostEvents.ts` 266 (`shiftForEdits`), 373 (`persistAnchors`), 383 (`moveSidecars`);
  `rendering.ts` 214 passes `commentsEnabled: true` always, `schedule` 340/610, posted state reset about 605-610;
  `viewState.ts` about 117-125 `postShowComments` (re-post or clear threads on toggle);
  probe types `previewSession.ts:61`, `host-vscode/testHooks.ts:143`.
- Unused-export check will flag leftovers of the anchor persistence.

Protocol: `core/protocol/pageToHostMessages.ts` (518) `PreviewCommentCreateMessage` 391-395 (`FindReplaceItem` 312-324
is the shape to follow); `pageToHost.ts` (441) `isFindReplaceItem` 81, `previewThreadReply/Delete` 296-300,
`previewCommentCreate` 353 (validate every new field, bounded), others 355-362; `hostToPage.ts` (576)
`PreviewCommentsMessage` 265-267, result 270. The anchor quote is cut at `MAX_QUOTE` 500, so the selection end is lost:
send bounded start and end descriptors (or the whole selection with its own bound).

Test host: `host-memory/memoryDocumentStore.ts` records `applied` edits with options and has `refuseEdits`; it cannot
simulate a read-only file (wrap it: return true, change nothing). Untitled = non-`file:` document URI.

### 2.4 Read-only `.comments.json`
- Move: check the sidecar (dirty in editor, invalid, symlink, thread still present) BEFORE editing the document; plan,
  verify by re-parse, apply, then remove through `createCommentStore(...).update`; removal failure gives a warning.
- Orphan move appends at the end: same re-parse guard (unclosed fence case).
- A JSON ID outside `[A-Za-z0-9_-]{1,64}` gets a new one, and so do bad comment IDs; keep the old ID for the removal.
- Merge: document wins on equal ID. The page keys placements and popovers by ID (`commentPlacements.ts` `byThread`,
  `commentThreads.ts`): two document blocks with one ID ("another thread block uses this ID") need a distinct page key.

### 2.5 Page (`src/page/modules/`)
- `commentCompose.ts` (559): `SKIP` 51-54 (tables not skipped), `MAX_QUOTE`, `blockAt` 115, `blockBefore` 127,
  `readSelection` 153-190 (REVIEW-049), `showButton` 221, `dismiss` 264, submit about 402, result about 405,
  `open` about 424, Ctrl+Alt+M 547-555. Installed from `runtime.ts` about 204 behind `commentsEnabled` (always true),
  so "off" must read the live `data-okf-show-comments` state. Occurrence counting: see `findBar.ts` about 400-428 and
  `findIndex`.
- `commentPlan.ts` (204): `highlight` 145 is quote search. Document threads need a DOM range between the start and end
  elements: several text nodes and blocks, so several marks per thread, while `commentPlacements.ts` (303) holds one
  mark per thread (`updateMarks` 124, `updateBadges` 168, `updateOrphans` 256, `update` 293, REVIEW-224).
- Hidden marker elements split text runs (`runsOf` 112-142: any element child ends a run), which would turn JSON quote
  highlights into badges: make marker elements transparent there. Badge for code/diagram/math ranges.
- `commentThreadData.ts` `sanitize` 34 copies known fields only: add `source` and `reason`; it requires
  `anchor.line >= 1` (give orphans a line). `commentThreads.ts` (573): `hidden()` 106, `startAction` 203
  (REVIEW-086), `place` 275, `open` 330, `toggle` 395. `hostHandlers.ts` 48-61. `modules/inlineThread.ts`
  (REVIEW-171, old chips only; shows `result.reason`).
- Thread action: `inlineEditActions.ts` `insertThread` about 213-244 (PALETTE-114) edits the block editor textarea;
  `editActions.ts` `available?(ctx)` 98 is honoured by `editPalette.ts` 275, 508, 615 (reuse for setting off),
  `createEditActions` 199, thread entry 248; `core/palette` `paletteActions.ts` about 394-402 (scope `block`).
  The insert is saved by an ordinary block edit, so no host message refusal covers it: hiding is the only guard.
  Traps: the editor may hold a list item, table cell or nested block (not top-level); `/thread` on an empty block has
  no block to surround; the first message starts empty; typed `<` or `-->` in the textarea is not escaped.
  `COMMENT_LINE` 126 also matches marker lines (Ctrl+/ stays out of scope).
- New CSS and modules go in new files (see headroom).

### 2.6 Settings
`core/configuration/settingsRegistry.ts` `showComments` 190-197 (REVIEW-152, live setting): rewrite the description,
then `just generate-settings`. Hide rules: `core/preview/styles/commentStyles.ts` 698-766.

### 2.7 Requirements
- Files: `requirements/tiers/swrs/review-annotations/`, `tiers/strs/review-annotations/`, PALETTE-114 in
  `swrs/palette-slash/` (derives from StRS-REVIEW-015: rewrite it).
- The spec's list includes retired ones, which are not edited: REVIEW-069, -070, -071 superseded (successors 054 /
  074 and TRUST-052, -005, -065), -101 superseded (by -100), -073 deprecated, -072 does not exist.
- StRS-001 and -003 `derived_by` and Main paths cite -119 (and -003 also the retired ones): update their paths and
  `scenarios`. StRS-001, -003, -012, -015: set `approved_by`/`approved_at` as the spec says.
- REVIEW-152 says the selection Comment button stays when the setting is off: now false (distinguish the toolbar
  Comments toggle from the setting if they share state).
- REVIEW-119: retire or rewrite with the removal of persistence.
- `tiers/log.md`: one `## YYYY-MM-DD` heading per date, newest first, `### Topic` below.

Markers (SwRS: source locations):
001 commentModel.ts:89, commentThreadData.ts:32 | 004 commentModel.ts:150, commentStore.ts:74, comments.ts:129 |
012 comments.ts:149,430 | 028 commentStyles.ts:645, commentPlacements.ts:252 | 038 commentCompose.ts:220,302,315,341,423,
shownContent.ts:23 | 049 commentCompose.ts:122,152 | 054 commentModel.ts:239, commentStore.ts:50,62, pageToHost.ts:350,
host-vscode/vscodeHost.ts:83, comments.ts:556 | 074 commentModel.ts:257,272,284, pageToHost.ts:354,357,
comments.ts:569,581,592 | 086 commentThreads.ts:202 | 094 anchoring.ts:71, comments.ts:286 | 100 anchoring.ts:443 |
107 anchoring.ts:385 | 119 comments.ts:308 | 125 comments.ts:383 | 133 commentMarkers.ts:158, mystGridToctree.ts:480 |
152 settingsRegistry.ts:190, commentStyles.ts:699, hostHandlers.ts:47,50, chipToggle.ts:111, commentsToggle.ts:8,
commentThreads.ts:104,560, viewState.ts:115 | 167 inlineThread.ts:38 (core), commentMarkers.ts:126,
mystGridToctree.ts:481 | 171 page/modules/inlineThread.ts:33 | 186 inlineThread.ts:123, pageToHost.ts:292,
session sourceEdits.ts:212 | 192 inlineThread.ts:152, pageToHost.ts:293 | 219 comments.ts:199 |
223 contentLayoutStyles.ts:40 | 224 hostHandlers.ts:57, commentPlacements.ts:292.
Also touched: TOOLBAR-012 (findReplace), TOOLBAR-102 (navigation), TRUST-005 and -090 (comments.ts), BLOCK-058 (apply).

### 2.8 Docs, skill, glossary, changelog
`docs/user/review-comments.md` (rewrite), `docs/user/editing.md` about 75-80, 114-118, 254-256,
`docs/user/settings.md` 31-34 and 91, `README.md` 132-141 (and about 275),
`skills/writing-for-markdown-okf-schema-studio/SKILL.md` 50 (and 144) and `references/examples.md`
(`core/render/writingSkill.test.ts:116` renders it), `.agents/glossary/common.md`, `CHANGELOG.md` `## Unreleased`
(empty now).

## 3. Tests that exist and will change

- `test/session/reviewReqComments.requirements.test.ts`: `persistAnchors` 244, 360, 364, 535; `shiftForEdits` 263,
  268, 530, 555, 573, 600, 604; cases 238, 251, 352 (persistence: remove/replace), 370, 386 (writes next to the
  document: now into it), 478-662 (post/anchor), 188 (untitled: stays).
- `test/session/diagReq.settings.requirements.test.ts:137` stubs `shiftForEdits`; `findReplace.test.ts`,
  `reviewReqThreads` (old `THREAD`: stay, add setting off).
- `test/core/protocol/pageToHost.test.ts`; `core/render/commentMarkers.test.ts`, `writingSkill.test.ts`,
  `cardsTabs.test.ts` 272-283; `core/palette/paletteActions.test.ts:23`; `previewStylesGutter.test.ts` 207, 386-387.
- `test/page/modules/editActions.test.ts` 1267-1278 (asserts the `<!-- THREAD` insert),
  `slashSyntaxCoverage.test.ts:124`, `commentCompose.test.ts`, `commentThreads*.test.ts`, `runtimeCommentsHidden.test.ts`.
- `test/integration/commentWrite`, `commentAnchors`, `reviewComments`, `inlineThread`;
  `integration/realInput/tableCommentUndo.ts` (`scenarioUndoRestoresCommentMark`, REVIEW-219/119, reads
  comments.json; Undo now removes the comment itself: rewrite the scenario's premise).
- `test/visual/fixtures/45-review-threads.md` (plain Markdown, threads posted by the harness), `46-inline-thread.md`,
  `scenarioDefinitions1.ts:1360`, `scenarioDefinitions2.ts` 665, 1219-1265, `capture_comment_checks.py`.

## 4. File-size headroom (800 src, 1500 test; no baseline exceptions)

Cannot grow usefully: `page/features/pageRuntime.ts` 800 (0), `core/preview/styles/commentStyles.ts` 776 (24),
`test/visual/scenarioDefinitions1.ts` 1470 (30), `test/page/modules/editActions.test.ts` 1386 (114).
Watch: `mystGridToctree.ts` 753, `paletteActions.ts` 726, `previewManager.ts` 704, `sourceEdits.ts` (session) 665,
`rendering.ts` 612, `comments.ts` 610, `hostToPage.ts` 576, `commentThreads.ts` 573, `commentCompose.ts` 559.
`dependency-cruiser` layers apply: only `host-vscode` imports `vscode`.

## 5. Risks: values derived from what changes

- Source line numbers and line count: a create adds at least a thread block, so every later `data-line` moves. Checkbox,
  TODO, block edit, find/replace, scroll sync, change bars and `contentPatch` must see the new revision. Hidden thread
  lines have no `data-line`; `core/mapping/blankRuns.ts` works from source and may show extra blank rows in edit mode:
  check visually. Create then delete should restore the bytes exactly, including any blank lines the planner added.
- Source columns and text: find/replace occurrence counts are compared between page and source; thread bodies and
  markers in the source add occurrences the page does not show. `hiddenSpans` should treat them as hidden.
- Copy as Markdown (`page/features/rawCopy.ts:149`, `core/mapping/rawCopy.ts:101`): a copied slice can carry one
  marker; pasting it duplicates an ID (orphan "a marker appears more than once"). Strip markers or accept and say so.
- Block editor: moving or deleting a block leaves its block markers and thread block behind (out of scope; orphan or
  misplaced range). Say it in the user doc.
- Hidden elements change `:first-child` and adjacent-sibling CSS: block markers before the first block or between a
  heading and its paragraph. The invariance test removes them, so only a visual check covers spacing.
- `.comments.json` as the only store: searched consumers are `comments.ts`, `commentModel.ts`, tests, docs,
  `tableCommentUndo.ts`. `<!-- THREAD`: `inlineEditActions.ts`, `slashSyntaxCoverage`, `editActions.test`, docs, skill.
- Performance: parsing the whole document on each debounced change; keep it linear (REVIEW-223, -224).

## 6. Questions (for the Chief of Staff; the owner closed questions to the user)

- Q1. The spec names `findReplace.ts` for selection mapping; it cannot map selections across formatting. Recommend
  `rawCopyAlignment.alignRendered` (record the departure), widening to the block when it returns undefined.
- Q2. Which actions are allowed on an orphaned document thread (markers missing or duplicated)? Recommend Reply,
  Resolve, Reopen, Delete as usual (Delete removes the block and every marker of that ID); for a duplicated block ID,
  refuse like an invalid block, since the target is ambiguous.
- Q3. Thread action on a list item, table cell, nested or empty block: recommend widening to the top-level block, and
  not offering it when there is no block. What does the empty first message look like?
- Q4. The spec says `Closes #604`; `.agents/guidelines/pull-request.guidelines.md` ends the Summary with `Fixes #N`.
  The project guideline ranks higher: report the conflict.
- Q5. Confirm the retired SwRS in the spec's list (2.7) are left untouched.

## 7. Evidence plan

Kind of change: preview UI, written file content, a setting's meaning, documentation. Capture as
`pull-request.guidelines.md` "Screenshots in the PR" says: the Verifier takes before (detached worktree of the base)
and after (pushed head) into `work/verifier/evidence/`, from targeted runs
(`test/visual/capture.py --scenario <id>` or `--group <id>` after `npm run visual:render`) or CI visual artifacts,
light and dark. Capture the preview content or page only; no window title, terminal prompt or path with a user name or
home folder.

| What | Before (base) | After (head) | How |
| --- | --- | --- | --- |
| Highlights, resolved, orphan reason, table badge | screenshot, light and dark (JSON threads only) | same, plus in-file threads | fixture 45 scenarios |
| Same sentence twice | highlight on first match | highlight between its markers | page test, screenshot |
| Create, reply, resolve, reopen, delete | `.comments.json` written, document unchanged | `git diff` of a scratch document per action; no JSON created; create then delete restores bytes | host test with host-memory; text captured from real VS Code test |
| JSON thread moved | JSON entry updated | document diff and JSON diff (empty list kept) | host test, integration test |
| Render invariance | n/a | test output, including CommonMark `markdown-it` visible text with no `COMMENT:` | new core test |
| External rewrite with unsaved comment (manual save, `afterDelay`) | n/a | disk keeps the other text, conflict reported | real VS Code test |
| Thread action | `<!-- THREAD` inserted, chip | COMMENT block, highlight | page test, screenshot |
| **Matrix: shipped default (no setting)** | no hidden markers; comment goes to JSON | markers hidden, threads highlighted, Comment button and Thread action offered, comment written into the document | host test and real VS Code test with no user setting; screenshot |
| **Matrix: `preview.showComments` = false** | chips and marks hidden, Comment still offered, writes JSON | no highlight, popover, Orphaned box or Comment button; no Thread action; each create/reply/resolve/delete message (and `previewThreadReply/Delete`) refused with its text; document and JSON byte-identical | host test, page test with setting off, real VS Code test turning it off; screenshot, file hashes |
| Whole change | n/a | `just requirements-lint`, `just requirements-update`, writing skill test, `just preflight`, `gh workflow run ci.yml --ref <branch> -f heavy=true` | gate logs, run URL |

Cannot be shown: VS Code's save-conflict notification as a deterministic image (the test asserts disk and buffer);
rendering on GitHub before the file is pushed there (the CommonMark test stands for it); on Windows `just preflight`
runs only the static and security stages, so the rest is CI evidence.
Every check reads the shipped files at the head under test; prepared inputs only for broken cases, named as such.
