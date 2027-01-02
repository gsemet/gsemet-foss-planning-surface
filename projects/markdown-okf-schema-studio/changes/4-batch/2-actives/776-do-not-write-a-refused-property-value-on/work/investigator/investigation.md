# CR-776 investigation (read at 76eab682b; code read only, nothing run)
Change: in `src/page/features/blockEditor.ts`, the save key does not flush a field that `holdsRefusedText()`, at once and after a pending save; the editor stays open, `previewSaveRequest` is still posted.
Same rule for the page's own refusal "Enter a valid number.": set `edit.refusedText` there (`frontmatterValueEditor.ts` ~line 205).
Navigation, tab switch, page hidden and mode change keep writing as typed (FM-034).
Question (default: no change here): should Ctrl+S also check a value not yet refused (99 without Enter, or 98 retyped after a refusal)? Today and with this change it is written.
Risk: existing test "a refused plain save is written again as a flush" asserts the bug; its expectation changes.
Risk: embed `dispose()` and web Ctrl+S share `previewSaveCommand`, so they stop writing a refused value too.
Risk: the editor stays open on 99; a later tab switch or link still writes it (FM-034, by design).

## Files and entry points

Path of the bug: VS Code key binding, `previewManager.runSaveCommand`, `previewSaveCommand`, `hostHandlers.ts:45`, `saveDocumentFromKey` (`blockEditor.ts:525-539`), `flushFrontmatterEditor` (`frontmatterEditor.ts:435-446`), `saveValue` with `flushingEditors` (`frontmatterValueEditor.ts:181-254`), `flush: true`, `planFrontmatterSave` skips the type and schema checks (`core/edits/frontmatterEdit.ts:116-176`). The host is right; only the page changes.

Why it flushes: after the refusal the editor is idle with `refusedText` set (`receiveFrontmatterResult`, `frontmatterEditor.ts:377`). Blur and click-elsewhere honour it; the save key does not.

Smallest change, `blockEditor.ts` (691 lines, limit 800):
- In `saveDocumentFromKey`, a local `flushUnlessRefused = () => !rt.frontmatter.holdsRefusedText() && rt.frontmatter.flushFrontmatterEditor()`.
- `afterFrontmatterPlainSave` takes that function (default: the plain flush, so `flushOpenEditorsThen` is unchanged). This covers Enter then Ctrl+S before the answer: `refusedText` is set before `afterResult` runs (lines 377 and 383).
- Key rename refused by the host: covered by the same `holdsRefusedText()`.

Client refusal: `refusedText` is set only for a host refusal. By reading, an emptied number field, Enter ("Enter a valid number."), Ctrl+S writes `count: ""`. Setting `edit.refusedText = String(control.value)` at that refusal fixes it. Side effect: a click on another field then closes that editor and opens the other one, as FM-028 S9 already says for a host refusal.

Tests:
- `test/page/runtimeSaveKey.test.ts` (new, fail on current code): refusal received, then `SAVE_COMMAND` posts only `previewSaveRequest` and the field stays open; same for the emptied number. Keep the existing "flush before the save request" test as is.
- Same file, "CR 312: a refused plain save is written again as a flush, then the save request follows": now only `previewSaveRequest` after the refusal. Reason to give: owner's decision of 2027-01-02. The FM-034 twin in `runtimeEditorFlush.test.ts` (host flush) stays.
- `test/integration/saveKey.test.ts` (141 lines) could take a real-key refused step; optional, that job runs only on `main` or with `heavy=true`.

Documents:
- WORK-030: new scenario S3 (refused value not written, field stays open with its message, rest of the document saved), `@tests_req ...WORK-030#S3`, `@implements_req` already at `saveDocumentFromKey`.
- FM-028 S9: one row for the save key. FM-034: say the save key's flush leaves a refused value out. FM-024 near line 90: only if the number row needs the save key.
- `just requirements-update`, entry in `requirements/tiers/log.md`.
- `docs/user/editing.md:112-115` ("writes its value and closes"): add the refused case.
- `CHANGELOG.md` `## Unreleased`: a `fix:` line ending `(CR-776 do-not-write-a-refused-property-value-on)`.
- Writing skill: no change (no rendered syntax).

## Risks

- No size or measured value changes.
- Embed: `webStudio.ts:325` `dispose()` flushes only through `previewSaveCommand`, then drops the session, so a refused value is no longer written at dispose. Consistent with "refused value not written"; EMBED-012 ("write the text being edited") may deserve one clause. Mode change calls `flushPageEdits` after it (`studioController.ts:58-59`), so the refused value is still written there, as today.
- Pagehide and `visibilitychange` flush through `flushHiddenPage` and still write the refused text. Out of scope; say it in the PR, because "switch tab after Ctrl+S" writes 99.
- Same batch: CR-775 (text values without schema) is likely to edit `frontmatterValueEditor.ts` and FM-024; CR-778 (stale page after tab switch) may touch `blockEditor.ts`. Expect conflicts there, in `log.md` and in `CHANGELOG.md` at restack.
- The key editor's page-side refusal (surrounding spaces) is left as is: a flush trims them (FM-034 S2), so nothing refused is written.

## Question for the user

Should the save key also refuse a value that was never checked? The CR says "refused value", so the default is no: 99 typed and saved with Ctrl+S without Enter is still written (WORK-030 S1, "as a navigation does"), and so is a new invalid value typed after a refusal. A yes means the save key posts a plain save instead of a flush: nearly as small, but it changes the WORK-030 S1 statement and its flush test, and embed `dispose()` would drop any invalid typed value unless the message told the two callers apart.

## Evidence plan

- Kind: bug fix, visible in the properties table and in the file.
- Technique: real VS Code, the QA's `launch.mjs`, `q.mjs` and `scripts/repro-maximum.mjs` (folder `changes/1-inbox/qa-270102-1037/evidence/`), with `fixtures/` copied to `<worktree>/out/qa/ws` after `just dev` and a compile; before on a detached worktree of the base, after at the pushed head.
- Before: after Ctrl+S the file line reads `count: 99` (existing `31-maximum.png`). After: `count: 2`, the field still open with "Schema validation failed: must be <= 10". One screenshot each, cropped to the properties table or the webview, no username or home path, plus the script's printed lines.
- The page tests failing on the base and passing at the head.
- Not shown: embed `dispose()` and macOS Cmd+S.
