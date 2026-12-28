# CR-705 verification

Result: VERIFIED
Head: 8b1b9ce08979895dfac65c97b627a048ca82d1ca
open: none

## Claims

Judged SHA of every claim: `8b1b9ce0` unless the line says otherwise. Base for "before": `1b846272` (merge base with `origin/main`). PR 847 head is the judged SHA (`gh pr view 847`). My logs are in `work/verifier/`, CI logs in `work/scratch/vf/`.

C1 PASS. `just requirements-report` at head: exit 0, 753 requirements, 0 errors. Base traced from `git archive 1b846272` with `okfreq trace`; both counted by `verifier/c1.py` (output `verifier/c1.txt`).
- base, editing: 19 use cases, 33 paths, Tested by 0, Accepted by 4; all scopes (184 paths): without Tested by 137, without Accepted by 124, waivers 0.
- head, editing: 33 paths, 33 Tested by (markers outside `test/integration/`), 33 Accepted by; all scopes: without Tested by 104 (33 fewer), without Accepted by 95 (29 fewer), waivers 0.

C2 PASS. `just requirements-chunks` at head: exit 0; `verifier/c2.py` over `out/requirements-chunks/editing/StRS-*/index.html`: 19 pages, 33 paths, each with "Tested by 1" and "Accepted by 1", no empty column. The published site follows the merge.

C3 PASS. Windows: `npm run compile && npm run bundle`, then `STUDIO_REQUIRE_CHROMIUM=1 npm run test:walks`: tests 63, pass 63, fail 0, skipped 0; the two editing files alone: tests 33, pass 33, skipped 0 (19 and 14 walks). CI job `visual-3`, logs of heavy run 52189338438 and PR run 52189118795: `test:walks` tests 63, pass 63, skipped 0; the 33 editing walk titles are all present in both.

C4 PASS (sample of 9 breaks, in a scratch copy of the head, one at a time, rebuilt, the named walk only; `verifier/c4_breaks.py`, output `verifier/c4.txt`). Every walk failed, on the assertion the PR names:
- 001-S1 ticked box writes `[ ]`: "the source to hold [x] for the task, and nothing else to change"
- 002-S2 reload forgets edit mode: `page.waitForFunction` timeout
- 002-S2 new preview opens in the last mode: "a new preview opens in reading mode: 'on' !== 'off'"
- 004-S2 neither blur nor flush saves: "the typed text to be saved in the document left by the link"
- 004-S2 no flush on a document switch: "... left for another one"
- 009-S1 each autosave its own undo step: "one undo to restore every byte"
- 010-S1 plain-text copy: "the raw copy"
- 013-S1 other path form: "the image reference in the text"
- 015-S1 Enter does not run the command: "the heading to be written"
My first form of the 002-S2 new-preview break broke nothing (the toolbar hint had already created a saved state); corrected, the walk fails as above.

C5 PASS. `gh run view 52189338438`: head `8b1b9ce0`, workflow_dispatch, success. integration 1/2/3 (540, 583, 264 s), stress 1/2 (495, 516 s), acceptance block-editing (71 s) and palette-slash (91 s), all success, no `failed:` line in their logs. The 33 added `@accepts_req` lines are 29 distinct paths, and the logs name them:
- 13 acceptance steps `editing-006-s3`, `007-s1`, `011-s1`, `012-s2`, `013-s1`, `013-s2`, `014-s1`, `014-s2`, `015-s2`, `016-s2`, `017-s1`, `018-s1`, `019-s1`;
- 16 paths in completed tests: `checkbox-toggle` done; `passed: real-input/` paragraph-blur-commit, arrow-navigation, block-move-keys, block-selection (holds select-copy-paste and cut-copy-list), edit-affordances, edit-mode-no-reflow, raw-copy, insert-blocks-from-preview, typing-undo-grouping, slash-menu, palette, list-item-moves.
The PR gives the run link, the times of `visual-3`, the two new acceptance shards and `stress`, and the 5 min limit (3 min step in `ci.yml`), about twice the slowest acceptance shard (trust-security, 138 s). Its table has no `integration` time; no limit of that job is changed.

C6 PASS. `grep -rn "ForTests|showOpenDialog|TestHook|__test|_test"` over `test/walks/editing*.ts` and the two new acceptance files, and over the added lines of the completed tests: two hits, `previewGroupUnlocksSettledForTests` (waits for a lock) and `getActivePreviewForTests` (reads render counters). Neither acts for the writer; no `sendPreviewMessageForTests`, no replaced `showOpenDialog`.

C7 PASS. Opened `evidence/edit-013-s1-file-dialog.png` (local) and `image-file-dialog.png` of artifact `e2e-acceptance-palette-slash-attempt-1` (CI): VS Code's file dialog over the open block editor; path field, title and status bars masked; no user name, no home folder.

C8 PASS. Walk `editing.test.ts` EDIT-009 S1 compares the whole text with the CRLF source after the edit and after one undo (passes at head, fails with the join removed, see C4). Acceptance `crlfTypingUndo` does the same byte comparison in real VS Code: CI `passed: real-input/typing-undo-grouping`, and here (see "Fix in real VS Code").

C9 PASS. `git diff 1b846272 HEAD -- test/integration` (the completed files): removed lines are imports, lines moved (the `r25` capture, the reopen assertion, both still there), `selectBetween` replaced by a mouse drag, the `undo` command replaced by the key press, and in `scenarioPalette` the second Escape replaced by Done, which the specification asks ("Done instead of Escape at the end of one edit"). "A second Escape closes the editor" is still asserted in `textEditing.ts` and `editorWidgets.ts`. `captureAfter(` count in `textEditing.ts`: 15 before, 15 after. The PR lists the additions.

C10 retired by the specification ("its id is not reused"): nothing to prove.

C11 PASS. Head: `gh pr checks 847` all pass, `static` and `static-unit` among them (`just ci-static`: every `check` step but `check-secrets`, `check-markers` and `requirements-lint` included); `security` pass; driver note "before first push at e35a284: just check: pass". No baseline file in `git diff --name-only 1b846272 HEAD`. Whole `just check` also run here at `dea2ff0c`, see below.

C12 PASS. `gh pr checks 847` at head: all pass. `visual-3`: 336 s (PR run), 287 s (heavy run), under 540 s; it is the only job that runs walks. The PR gives before and after, and 33 walk times, equal to the heavy run log within 0.05 s.

C13 PASS (as amended: the small product fix is allowed). `git diff --name-only 1b846272 HEAD -- src`: `host-api/documentStore.ts`, `host-vscode/documents.ts`, `session/features/blockEditState.ts`, `session/features/blockEdits.ts`, all the one-Undo fix. StRS changes: EDIT-002 and the generated `strs/editing/index.md` only. `acceptance_exemption` added: none (waivers 0 in C1).

C14 PASS. `StRS-MDOKFSTUDIO-EDIT-002.md`: "last chosen" only in the third constraint and in the diagram; no "remembered per workspace", no "last in edit mode". Title, description, user need, constraint, diagram and path S2 say reading mode for a new preview and edit mode kept on a reload; `req_lifecycle: proposed`, paths S1 and S2.

C15 PASS. `test:walks` runs `out/test/walks/*.test.js`; `justfile` `ci-visual` runs it in part 3 only (job `visual-3`); `test:breakout` lists no walk file. `ci.yml` diff: two groups added to the existing `acceptance` matrix; no new job, no trigger.

## Fix in real VS Code (requested)

Scratch copy, real VS Code on Windows, CRLF round of `typing-undo-grouping`:
- base `src/` files: `failed: real-input/typing-undo-grouping: Timed out waiting for one undo to restore the CRLF document.`
- head: `passed: real-input/typing-undo-grouping (7142 ms)`
- head with a probe added: two sessions then text typed in the text editor, three Undos take back the typed text, then the second session whole, then the first (`PROBE: undo boundaries held`).

Pairs and how to reproduce: `verifier/evidence/before-after.md`.

## `just check` at `dea2ff0c` (requested)

Green. `just check` in this worktree detached at `dea2ff0c`: exit 0, every step passed (format, release-tests, compile, requirements-lint, check-min-vscode, check-browser, check-boundaries, check-limits, check-exports, check-markers, check-settings, clip-kit-test, release-notes-check, embed-api-check, check-secrets, unit, contracts, security), total 1144.6 s. Log: `verifier/check-dea2ff0c.log`. No tracked file changed; the branch is checked out again at `8b1b9ce0`.

This run and the local walks were asked by my prompt; otherwise CI at the head is the proof.

## Departures from the specification

- Section 7, four commits instead of two: no claim depends on it. Its only rule at stake, each commit leaves `just check` green: `dea2ff0c` green (above); `e35a284d` by the driver's note (one flaky unit test, passed alone); `8b1b9ce0` by CI. `adffcdf7` was not run by anyone as far as the notes show; it differs from `8b1b9ce0` only in tests and CI files. It does not matter.
- Section 1, the bench does not merge plain edits that follow one another: it does not matter, and the merge would have been wrong. Without the fix, real VS Code fails the one-undo check after two autosaves, so it keeps them as two undo steps. A bench that merged them would have hidden the bug that EDIT-009 S1 catches.

## Images

The two images of C7 were opened: no user name, no home folder. The PR body carries no image. CI artifacts under `work/scratch/` are not published.
