# CR-583 investigation: comment-write save timeout

Paths are relative to the worktree, or to this CR folder when they start with `work/`.

## Verdict

- **Test/harness cause, not a product defect.** `repairOnSave` runs while the side preview of notes.md is still open in column Two. The preview webview takes the active editor group back after `showTextDocument(old.md, ViewColumn.One)`. `workbench.action.files.save` then acts on the webview and does nothing. No save is requested, no save participant runs, nothing is written, no error is shown, and the test waits 20 s for `isDirty` to clear.
- The same cause explains the second red form, `one Undo brings the old marker back`: `undo` goes to the webview.
- **Can a user's save of a commented document fail or hang?** Nothing shows it. The failure needs a save command sent while the webview group is active. For a user, Ctrl+S with the preview focused is bound to `markdown-okf-schema-studio.saveDocument` (`package.json`, `previewManager.runSaveCommand`), which saves the previewed document. A user could at most see the same VS Code focus bounce in a very narrow window; that was not demonstrated.

## Proof

CI logs (`work/scratch/logs/`, CR-581 `work/`):

- Run 48402213250 (main 3c7d21ca): `STEP failed: comment-write (24623 ms): Timed out waiting for the save to finish.`, stack `repairOnSave (commentWrite.test.js:367)` from `run (:327)`.
- Run 48398803751 (CR-581): the same message, 24392 ms.
- Run 48379955854 attempt 2 (CR-581): `one Undo brings the old marker back`, 4338 ms; the document still holds the repaired text.
- Green runs: comment-write takes 4262 to 5463 ms, same VS Code 1.150.0.
- The `handleSaveError ... Unable to write file ... (File Modified Since)` lines are **not related**. The step before, review-comments, provokes save conflicts on purpose (`reviewComments.test.ts`, "VS Code reports the conflict"), and green runs print the same lines.
- Run 48393570050 did **not** fail in comment-write: it failed the requirements-log blank-line check of the static jobs.

Local reproduction (Windows, VS Code 1.150.0, the whole step looped in one window, `work/scratch/repro/`):

- 4 save timeouts in 168 runs (`probe-baseline.log` 2/80, `probe-events.log` 2/88), all on old.md.
- State at one failure (`probe-events.log`, run 53; `1` and `2` are the editor groups, `*` the active one):

```
after show old.md  | activeTextEditor=old.md | dirty=false v=1 | 1*[notes.md(dirty), >old.md]  2[>Studio · notes.md]
  groups 1 2*      (2 ms later)
before save old.md | activeTextEditor=old.md | dirty=true v=2  | 1[notes.md(dirty), >old.md(dirty)]  2*[>Studio · notes.md]
after save old.md  | activeTextEditor=old.md | dirty=true v=2  | unchanged; the command returned 56 ms later
```

- Run 5 is the same flip, after the preview had already followed to old.md (`2*[>Studio · old.md]`, `activeTextEditor=none`).
- `activeTextEditor` can still name old.md while the webview's group is active, so the test cannot see the flip through it.

Why the webview takes the focus back (VS Code 1.150.0 code; **inference**, the group flip itself is observed):

- The preview is left focused in group 2 by the sidecar editor's revert and close (`commentWrite.test.ts` 286 to 297).
- Webview focus is reported asynchronously. `webview/browser/pre/index.html` polls focus every 250 ms and posts `did-focus`; the workbench fires `onDidFocus` without checking the DOM focus again. A delayed `focus` message to the content is a second possible path.
- A stale report then re-activates group 2. Which of the two paths fires was not told apart.

Why only sometimes: it is a timing race between that late report and the next lines of the test (about 2.4 % locally; seen in a few of the heavy runs of the day on loaded xvfb machines).

Limit: smaller sequences (preview following, preview pinned, bare webview with its HTML replaced, tab closes in group 2, a replay of the end of the step) never showed the flip. Only the whole step reproduced it.

## Smallest change (test only)

`test/integration/commentWrite.test.ts`: import `previewGroupUnlocksSettledForTests` from `./extensionApi`, and before `await repairOnSave(extensionRoot);` (line 332):

```ts
// repairOnSave needs no preview; its files.save and undo act on the focused editor group, and a
// webview reports its focus late: it can take the group back after showTextDocument.
disposeActivePreviewForTests();
await previewGroupUnlocksSettledForTests();
await repairOnSave(extensionRoot);
```

- Why it is enough: with no webview left, nothing can take the group back. The unlock wait is needed because closing a preview can move the focus up to about 1.7 s later (`src/host-vscode/groupLock.ts`).
- SwRS-MDOKFSTUDIO-REVIEW-235#S1 says "with or without an open preview" and #S2 does not mention one. The assertions of `repairOnSave` stay as they are, with the real `files.save` and `undo` commands, no longer timeout and no retry.
- Not `document.save()` alone: `undo` would stay focus-dependent.
- No later line needs the preview: the `finally` block calls `disposeActivePreviewForTests()` again, which was run this way in the reproduction.
- CHANGELOG: one `Test-only:` line. No requirement or marker moves (run `just requirements-update` only if it changes a file). The file is 420 lines, far under the 1500 limit.

## Risks

- `commentWrite.test.ts` 142 to 143 (`showSource()` then `undo` with the preview open) has the same exposure shape. It was never seen failing, and its assertions need the preview, so it cannot be closed there. Optional hardening, not part of the smallest change: wait until the active tab group is column One before `undo`.
- The loop also showed, once each, `removed from the file once the document holds it` and `two quick changes of the file must both be saved`. Neither is in the CI logs read; they may come from looping the step in one window. Out of scope.
- Optional diagnostic: add the active tab group to the save-wait failure message, so a later occurrence names itself.

## Questions for the user

None.

## Evidence plan

- Kind of change: test-only race fix; nothing visual, so no screenshot.
- Before: the CI log lines above and the reproduction traces (4/168 runs time out).
- After, local: the same loop with exactly the patch above on the compiled test, 127 of 127 completed runs passed, no failure (`probe-fix.log`; the run was cut by the tool's time limit at 127 of 130). About 3 timeouts were expected at the earlier rate; none by luck is about 5 %.
- After, to produce on the branch: `just check`; PR CI green; two separate heavy runs at the head (`gh workflow run ci.yml --ref <branch> -f heavy=true`), both green, with `integration (1)` passing in each.
- Cannot be shown: the CI race cannot be forced on demand, so no deterministic failing-before test exists.
- Housekeeping: the `node_modules` junction of `work/scratch/repro/` was removed; restore it to run the loop again.
