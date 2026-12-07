# Flaky tests seen by batch-12: restricted save first, then four others

## Goal

Batch-12 runs failed once each in tests that pass on a rerun. The owner wants them handled in this
batch (2026-12-07: "Ok pour les 2 items de l'inbox, traite les dans le batch"). In order:

1. Settle the acceptance path `trust-001-s1-restricted-edit` with evidence: is it a product bug
   (an edit typed in Restricted Mode is not saved) or a test fault? A product bug is fixed here,
   in the product. It is never hidden behind a longer test wait.
2. For `preview-editing`, `stock-coexistence`, the clip-kit `makeRepository` test on Windows and
   the `commentInContainerInChromium` image test: fix each one whose cause the logs or the code
   show. For the others, add failure diagnostics only, and say in the pull request that no fix
   was made.

Every change follows `.agents/constitution.md` and `AGENTS.md` of the repository
(`C:/Users/gaeta/Projets/markdown-okf-schema-studio`). Section 3 of the constitution: an assertion
keeps its intent, and a behaviour fix comes with a test that fails on the previous code.

## Out of scope

- `checkbox-toggle` (CR-564) and `readerScrollInChromium`, the `visual` key-scroll timing test
  (CR-560): they are already in this batch (answer 2). Their failures in the CR-550 runs (jobs
  146183367546, 146209025667 and 146253254192) are theirs.
- The `static-windows` failure with no message in run 47692790566 (CR-550 PR body): it is not in
  the request.
- Any CI job, matrix or retry setting: no test gets an automatic rerun.

## 1. `trust-001-s1-restricted-edit` (first priority)

### Test and failure

The test is `editsInAnUntrustedWorkspace` in
`test/integration/acceptance/trust-security.restricted.acceptance.ts`. It types
" Typed in Restricted Mode." after the paragraph of the fixture, presses Ctrl+S, and waits through
`waitForState` (`test/integration/acceptance/support.ts`) until
`!document.isDirty && document.getText() === expected`. Then it reads the file from disk:
`assert.equal(fs.readFileSync(document.uri.fsPath, "utf8"), expected, "the file does not hold the edit")`.

Run 47708805986 at 0210e91 (CR-550 branch, job `acceptance (trust-security)` 146269424145):
`STEP failed: trust-001-s1-restricted-edit (3230 ms): the file does not hold the edit`. The file
still held `First line of the restricted note.\n`, the text before the edit. The wait had passed, so
at that moment the extension host saw the edited text and `isDirty === false`.

### How the product saves

Ctrl+S in the preview is the extension's `markdown-okf-schema-studio.saveDocument` key binding
(`package.json`). The host posts `previewSaveCommand`. The page
(`saveDocumentFromKey` in `src/page/features/blockEditor.ts`) posts the pending autosave of the
open block editor, then `previewSaveRequest`. The host (`EditWaits.saveDocument` in
`src/session/features/editWaits.ts`, `SwRS-MDOKFSTUDIO-LIFE-173`) waits until the block edit has
no pending text and is not applying. Then it calls `documents.save` (`src/host-vscode/documents.ts`,
`TextDocument.save()`).

### Evidence so far (to confirm, not a decision)

- If the save ran before the typed text reached the document, the document would be dirty with
  the expected text. The wait would then time out after 20 s with "Last seen: {dirty: true, …}".
  That is not what failed.
- The failure needs the extension host to report the edited text as not dirty while the disk still
  holds the old text. In VS Code, `TextDocument.isDirty` in the extension host follows the
  `isDirty` value that comes with each content change. A likely cause: for the first edit after a
  clean state, that value can be read before the workbench marks the file dirty, and the dirty
  flag arrives in a later message. The predicate would then pass between the edit and the save,
  and the disk read would come before the save. This is a test fault. It must be confirmed in the
  VS Code source of the version the tests run (1.149.0, `mainThreadDocuments` and the text file
  model), or by the recorded sequence below.

### What the change does

1. Evidence first. The test records, from the key press until it ends, what it sees: each
   `onDidChangeTextDocument` of the fixture (version, `isDirty` after the change),
   `onDidSaveTextDocument`, and the disk text at the moment the wait passes. When the path fails,
   the failure message prints that sequence with `document.version`. The pull request says, with
   this sequence or the VS Code source lines, which case it is.
2. If it is a test fault: the wait waits for the save that the product makes. It ends when the
   document is not dirty, holds `expected`, and the file on disk holds `expected` (or an
   `onDidSaveTextDocument` of the fixture came after the key). It is bounded as today (20 s), and
   its timeout names the last state seen, disk text included. The final
   `assert.equal(fs.readFileSync(...), expected, "the file does not hold the edit")` stays as it
   is. If the product never saves, the path still fails. It now fails at the wait, with the
   sequence.
3. If it is a product bug (the save never writes the typed text): the fix goes in the save path
   above (`saveDocumentFromKey`, `EditWaits.saveDocument` or `documents.save`). It comes with a
   test that fails on the previous code, and `SwRS-MDOKFSTUDIO-LIFE-173` (or the SwRS the fix
   touches) is updated. The test's wait is not lengthened to hide it.
4. The same pattern elsewhere: `waitForState` with `!dirty && text === expected` followed by a
   disk read appears only in this file today (`rg "dirty: document.isDirty" test`). No other test
   changes for this reason.

## 2. `preview-editing`

Seen in run 47681488607 (job `integration (2)` 146183343304, at e2cc4d9):
`STEP failed: preview-editing (40223 ms): Timed out waiting for the relative Markdown link to open at its fragment.`
The wait is `test/integration/previewEditing.test.ts` lines 1282 to 1285. It sends `previewLink`
for `references/PROPERTIES.md#supported-fields` right after writing that file, then calls
`waitFor` (`test/integration/previewEditingHelpers.ts`, 5 s default). The wait checks the active
text editor's path and that its caret is on line 2.

What the log shows, but does not prove as the cause: the extension read the top folders of `/tmp`
19 times in that job. This is the frontmatter stem index (`MarkdownStemIndex.build` / `visit` in
`src/core/frontmatter/stemIndex.ts`, logged as `EACCES … scandir '/tmp/snap-private-tmp'` and the
`systemd-private-*` folders), so one of its walks starts at `/tmp` or above it. One walk started at
17:59:41.8, about 2 s before the link was sent (the step failed at 17:59:48.8).

The change: the driver reads the link-open path for a relative `.md` link with a fragment (the
`previewLink` handling in `src/session/features/links.ts`) to see whether it waits on that walk or
on anything else that the log can show.
- Cause shown: fix it, in the product if the product is slow or wrong, and say why.
- Cause not shown: diagnostics only. On timeout, the message prints the active editor's path and
  caret line, the visible editors, and the last link result the preview recorded (if the test hooks
  expose one). The pull request says it is diagnostics only.

## 3. `stock-coexistence`

Seen in run 47695277946 (job `integration (1)` 146226730190, at b9affae):
`STEP failed: stock-coexistence (1666 ms): Expected values to be strictly equal: true !== false`,
at `out/test/integration/stockCoexistence.test.js:185`. That compiled line is source line 228 of
`test/integration/stockCoexistence.test.ts`:
`assert.equal(getActivePreviewForTests()?.phase === "ready", false)`. It runs right after
`vscode.openWith` of `preview-other.md` with a 2 s render delay (`setRenderDelayForTests(2_000)`).
The preview the test hooks saw as active was already "ready". One line earlier the main process
logged `CodeWindow: failed to load (reason: <unknown>, code: -3)`.

Not shown from the log: was the active preview the new editor (the delay not applied), or still the
earlier MyST editor of `preview.md`? The change:
- Cause shown from the code (for example, `openWith` resolves before the new editor becomes the
  active preview of the test hooks): fix the test wait, or the product if the product is wrong.
- Otherwise diagnostics only. The bare assertions at lines 228 and 229 get a message that prints
  what the test hooks report: `documentUri`, `phase`, `status`, `requestId`, and the custom editor
  tabs with `isActive`. Their intent stays the same.

## 4. clip-kit `makeRepository` EPERM on Windows

Seen by CR-519 in a local `just check` on Windows (its STATUS:
"clip-kit makeRepository EPERM on a temp folder"; it passed alone). No log was kept. The test is
"makeRepository commits the committed text…" in
`docs/demo-video/clip-kit/lib/scenarioRepository.test.mjs`, run by `just clip-kit-test`.

Code evidence: the only removal in that test is
`rmSync(folder, { recursive: true, force: true })` in `inTemporaryFolder`. It removes a folder
that `git` has just written a `.git` into, and it does so with no retry. Node's message for this
failure has the form seen elsewhere on this machine (CR-558: `EPERM, Permission denied: '<temp
folder>'`). The Chromium page helpers already remove their temporary folders with
`maxRetries: 5` (`test/page/chromiumPage.ts`, `test/page/commentRestyle.test.ts`,
`test/page/alignedFloatLayout.test.ts`).

The change: `inTemporaryFolder` removes its folder with `maxRetries` (and a `retryDelay`), as those
helpers do. A removal that still fails after the retries keeps failing the test.

## 5. `commentInContainerInChromium` image test timeout on Windows

Seen by CR-519 in the same local `just check` (STATUS: "page.fill 30s timeout"; it passed alone).
No log was kept. In `test/page/commentInContainerInChromium.test.ts`, `saveComment` clicks
`[data-okf-comment-create]`, then calls
`page.fill("[data-okf-comment-compose-input]", "About this.")` with Playwright's default 30 s. So
the compose box never appeared after the click on Comment. Nothing kept shows why.

The change: diagnostics only, unless the driver shows the cause from the code. When `saveComment`
fails, the error adds what the page holds at that moment: the current selection's text, whether
`[data-okf-comment-create]` and the compose box exist and are visible, and the types of the
messages in `window.__posted`. The `fill` gets the explicit `TIMEOUT_MS` like the clicks around it.
The pull request says it is diagnostics only.

## Requirements

- Test-only changes keep the `@tests_req` / `@accepts_req` markers where they are.
- A product fix updates the SwRS it touches, with a test that fails on the previous code, and adds
  a dated entry in `requirements/tiers/log.md`. Then `just requirements-update`.

## Evidence

- Item 1: the recorded sequence, or the VS Code 1.149.0 source lines, quoted in the pull request,
  saying test fault or product bug. A product bug also needs the new test failing on the previous
  code and passing after.
- Items 1 to 3 run in real VS Code: a heavy run on the branch
  (`gh workflow run ci.yml --ref <branch> -f heavy=true`) with `acceptance (trust-security)` and
  the three `integration` jobs green.
- Item 4: `just clip-kit-test` passes on Windows. Item 5: the `visual` jobs pass, or the Chromium
  page tests pass locally, since `test/page/` is on the visual path list.
- For each diagnostics-only item: one forced failure, run locally and not committed (for example a
  wrong expected value), that shows the new message. The pull request quotes it.
- The pull request has one line per test: fixed (with the cause shown) or diagnostics only.
- `just preflight` passes (on Windows, its static and security stages; CI runs the others).

## Questions for the Chief of Staff

1. How much proof does "no longer flaky" need for the fixed items? One green heavy run, or
   several (for example `just ci-stress` or repeated heavy runs)? The answers do not say.
2. The stem index read the top folders of `/tmp` 19 times in one integration job. Should this
   become its own inbox item, whether or not it caused the `preview-editing` timeout?
