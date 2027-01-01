# CR-766 verification: VERIFIED
Result: the three asked claims hold at this head.
Head: 49dd731f3d53258e37ba7114313dddcc9fb420d7
- UNVERIFIED: "5. Main push CI": exists only after the merge.
- UNVERIFIED: "6. Reproduction": no race was forced; one green run does not disprove a race.
open: none failed

All claims are judged at 49dd731f3d53258e37ba7114313dddcc9fb420d7. Job logs were fetched again with `gh api --allow-escape-sequences repos/gsemet/markdown-okf-schema-studio/actions/jobs/<job>/logs` into `work/scratch/verifier/`. The proving lines are in `verifier/evidence/step-lines.txt`.

## 1. The diagnosis is backed by the failed runs' logs
Command: `gh run view <run> [--attempt n] --json ...`, then grep of the job logs.
- 53152590336 (push, main, e4756f3cd): attempt 1 job 164595014114 and attempt 2 job 164600305910 both failed in `integration (1)`.
- Attempt 1: `STEP done: stock-coexistence (3076 ms)`, then `STEP failed: tall-block-scroll (693 ms): locator.getAttribute: Frame was detached`. Stack: `tallBlockScroll.test.js:180:71` <- `waitFor` <- `openPreview`, that is the unguarded `getAttribute` of the "the rendered preview" wait (source at e4756f3cd: only `liveFrame` is caught).
- Attempt 2: `STEP failed: stock-coexistence (1692 ms): Open With of the delayed document left a ready preview active`, state `preview-other.md`, `ready`, `success`, `requestId` 1.
- 53135000943 (push, main, 8ac1a7054), job 164541388883: same step and message (1732 ms), `status` `pending`. `git merge-base --is-ancestor 8ac1a7054 25884c7ae` exits 0: it failed before PR 937.
- Both failing stock steps are shorter than the 2000 ms render delay the test sets.
- `git diff --stat 25884c7ae..e4756f3cd -- src test/integration`: `fastMystToHtml.ts` and five page edit-action modules; nothing in `src/session`, `src/host-vscode`, `test/integration`.
- Code chain read at the head: `SHARED_RENDER_WINDOW_MS = 250` (`sharedRenders.ts:12`, set after the render ends), `sharedRenders.acquire` (`sessionFactory.ts:127`), test delay inside the render (`renderPipeline.ts:425`), test shows `preview-other.md` in column Two and then opens the same file with the delay.
- All three failed logs name VS Code commit 286f582d.
- Extra, not in the diagnosis (it says "queued"): heavy run 53155451137 at e4756f3cd, without the fix, ended `success` with `integration (1)`, (2), (3) `success`. The same code failed twice and passed once: consistent with a race.

## 2. Heavy run 53158666546 at this head
Command: `gh run view 53158666546 --json headSha,attempt,jobs` (attempt 1, headSha 49dd731f3d53258e37ba7114313dddcc9fb420d7, workflow_dispatch).
- `integration (1)` success (15:54:31Z), `integration (2)` success (15:56:22Z), `integration (3)` success (15:45:50Z). Other jobs were not waited for; nothing was re-run.
- `integration (1)` job 164613983368, checked out at 49dd731f3: `STEP done: stock-coexistence (3946 ms)` (longer than the 2000 ms delay), `STEP done: tall-block-scroll (39593 ms)`, `STEP done: find-in-preview (7583 ms)`; 60 `STEP done`, 0 `STEP failed`.
- Unit tests of the new helper: artifact `reports-static-unit-attempt-1`, `check/unit.log` lines 243-246, four `CR-766:` tests pass.

## 3. No retry, skip or longer timeout added
Command: `git diff e4756f3cd 49dd731f3` read whole and grepped for retry, skip, todo, timeout.
- Six files, all under `test/`; no workflow, justfile or `src/` change. No step or test retry, no skip.
- Timeouts unchanged: 15_000 default, 30_000 preview and edit-mode waits, 1_000 Open With race, 2_000 render delay, 2_000 click.
- What does change, to state plainly: in `tallBlockScroll` a read that meets a replaced frame is now asked again within the same deadlines (`waitFor`, and `onFrameThatStays` for `sample` and `editorOpen`), the helper moved from `findInPreview`. Other errors still throw at once (unit test). `editorOpen` has its own 15 s deadline inside the 15 s "block editor to close" wait, so that wait can last about twice as long only while frames keep being replaced.

## 4. The head adds nothing beyond the reviewed commit
- `git log origin/main..HEAD`: one commit, 49dd731f3, on e4756f3cd (= origin/main). `git status --porcelain`: empty. PR 939 `headRefOid` = 49dd731f3d53258e37ba7114313dddcc9fb420d7.
- `diff` of the sorted lines of `scratch/inspector-diff-1.patch` (without its header) and of `git diff e4756f3cd 49dd731f3`: identical (only the file order differs).
- PR checks: `gh pr checks 939`: every run check passes, the others skip; run 53158602110 is at 49dd731f3, `success`.
- `before first push at 49dd731: just check: pass` (Driver's note, `work/gates/check.log` ends `check: passed`).

## 5. UNVERIFIED: integration (1) green on the push CI of main after the merge
The specification's final proof. Not observable before the merge.

## 6. UNVERIFIED: reproduction
- No local or heavy run forced either race; the causes rest on the logs and the code. Which frame was replaced in `tall-block-scroll` is not known (the diagnosis says so).
- The specification asked for a heavy run at e4756f3cd and at 25884c7ae with several repeats of `integration (1)`: one heavy run at e4756f3cd exists (53155451137, green), none was found or cited at 25884c7ae (its push run 53146622444 is green).
- One green `integration (1)` at the head does not by itself show that a race is gone.

No local VS Code window, local test run or image was used.
