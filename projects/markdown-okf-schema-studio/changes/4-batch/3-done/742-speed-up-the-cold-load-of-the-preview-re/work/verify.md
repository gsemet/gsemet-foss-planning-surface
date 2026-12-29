# CR-742 verification

Result: VERIFIED (second pass; C8 and C10 judged again, C1 and C9 updated for the new PR body)
Head: 969a23d3ee9b86e6f6c3b5210e71c45d5686fb61
open: none
For the Driver (not judged): the body's Known gaps says the real-window file-read comparison "has run on Windows only"; it has now passed on Linux too.

## Basis

- Head 969a23d3e, base origin/main 27cd6f626c59abdf3e01f7a5a0ffd6a9869b0dc5 (`git ls-remote origin main`). `git status --short`: empty.
- PR 898, draft, `headRefOid` 969a23d3e. `gh pr view 898 --json statusCheckRollup`: 18 SUCCESS, 10 SKIPPED, none failed or pending.
- Heavy run: `gh run view 52504687207 --json headSha,attempt,conclusion,jobs` -> 969a23d3e, attempt 2; failed jobs: `acceptance (rendering-core)`, `report`, `checks`.
- Gate, not rerun: `handoff CR-742` notes "before first push at 82d9d70: just check: unit 9534 pass, 1 flake (find bar in Chromium, 6/6 alone), every other step pass" and "r3 inspector approved at 8e5a171, committed as 82d9d70ae". The project sets no long gate.
- Evidence below is in `<CR folder>/evidence/`, CI logs in `<CR folder>/work/`.

## Claims

C1 PASS (969a23d3e, carried from 969a23d: same head). Tests in `test/node-services/renderWorker.test.ts` ("a render asked before the worker is ready waits for it, and an abort then rejects it at once"), options read from `createVscodeHost`; CI `static-unit` and `static-windows-unit` pass. Fails on 37832cd3: the head's test block appended to that commit's test file, compiled, run with `node --import ./scripts/register-myst-patches.mjs --test --test-force-exit --test-timeout=30000 --test-name-pattern=... out/test/node-services/renderWorker.test.js` -> exit 1 (rendered in the host: actual `never:...received`, expected none). Log `c1-c2-on-37832cd3.log`. The head's whole file does not compile on that older base. The updated body's Test plan states that failure ("a render asked before the thread is ready runs in the extension host").
C2 PASS (969a23d3e, carried from 969a23d: same head). Test "after an idle stop, a render waits for the new worker and an abort rejects it at once"; same run on 37832cd3: the second test fails ("timed out after 30000ms"). Same log.
C3 PASS (969a23d3e, carried from 969a23d: same head). `grep -rnE 'inlineWhileWarmingMaxChars|warmAfterInlineDelayMs|inlineWarmupRenders|canRenderInlineWhileWarming|scheduleWarm' src test requirements` -> no match, exit 1.
C4 PASS (969a23d3e, carried from 969a23d: same head). `test/host/workerStart.test.ts` at head: 4/4 pass (`c4-head.log`). With `host.previewRenderer?.warm();` removed from `activation.ts` (detached scratch worktree): the three ways in fail "actual 0 expected 1", the Markdown-file-alone case passes (`c4-without-warm.log`). This removal stands for the 37832cd3 failure: the run on that tree was not meaningful (launched without the `--import` flag).
C5 PASS (969a23d3e, carried from 969a23d: same head). Read the tests of each kept gain: `bundleSplit`, `highlight`, `confLocator`, `firstRender` (typing delay, pending page once, error page, lock not awaited, lock failure, no unhandled rejection), `openCompletes`, `diagramRuntime` (diagram added after a theme change; same `.myst-diagram` selector as the drawing), `paths`, `fileReads`. CI unit jobs pass at head.
C6 PASS (969a23d3e, carried from 969a23d: same head). `git diff origin/main HEAD -- test`: no assertion changed in the security, trust or comment tests (`fileFacts.test.ts`: a comment path only). `fileReads.test.ts` "over the VS Code host's files, the resource checks refuse..." covers outside root, leaving symlink, directory, over size. CI green.
C7 PASS (969a23d3e, carried from 969a23d: same head). `test/host-vscode/fileReads.test.ts`: local, missing, denied, remote simulated, virtual served, virtual missing or other. `workerStart.test.ts`: non-file document gets "Open a Markdown file to use Markdown OKF-Schema Studio.", the message of main's `activation.ts`. CI unit jobs pass.
C8 PASS, Windows and Linux (969a23d3e). Linux: `work/ci-int1.log` (heavy run attempt 2, `integration (1)`, success): "STEP start: file-reads" ... "STEP done: file-reads (9 ms)"; `grep -c 'FILE READS'` -> 0, so no link was skipped. The test (`test/integration/fileReads.test.ts`, read) throws on any difference of kind, size, content or "not found"; the ENOTDIR lines are its expected reads of a file as a folder. Windows: carried from 969a23d (first pass local run, `c8-run.log`, exit code 0, no skipped link). macOS not run.
C9 PASS (969a23d3e). Figures carried from 969a23d: `c9-measurement.md`, `c9-samples.json`, `c9-harness-*`. Summary now in the PR: `gh pr view 898 --json body` table matches the measurement's medians, ranges and ratios for the three versions and two cases (646/484/584 1.11, 448/254/269 1.67, 816/723/769 1.06, 550/515/533 1.03), says the gain is much smaller than 0.93 s and 11.5 times, and names no user or private path.
C10 PASS (969a23d3e). PR CI green at this head. Heavy run attempt 2: `integration (1)` passes, `comment-anchors` "STEP done (7913 ms)", so the first attempt's save timeout did not recur (flake). Only red test: `acceptance (rendering-core)` `preview-003-s1-stale`, "Timed out waiting for Preview is stale. Last seen: \"Preview ready\"" (`work/ci-acc.log`), the same message on main at 27cd6f62 (`gh run view 52498585349 --log-failed`): not the CR's; `report` and `checks` follow from it. Unit suite: CI `static-unit` and `static-windows-unit` pass at head; `just check` before first push at 82d9d70 (note above), not rerun.
C11 PASS (969a23d3e, carried from 969a23d: same head). `git diff --quiet origin/main HEAD -- src/host-vscode/workspaceSettingsFiles.ts` -> exit 0, identical.
C12 PASS (969a23d3e, carried from 969a23d: same head). The WORK-004 verification notes and the `requirements/tiers/log.md` entry: the worker starts first, a render waits for it, no host rendering of small documents. `requirements-lint` is in CI `static`, pass.

## Refusals met in the first pass (exact text, `<home>` for the user folder)

Both commands were refused whole; neither was worked around: the stray copy was dropped, the log went to the CR folder.

- "refused: a shell write to /tmp/ is outside the folders this agent may write in (<home>/Projets/markdown-okf-schema-studio.worktrees/batch-16-CR-742; <home>/Projets/gsemet-foss-planning-surface/projects/markdown-okf-schema-studio/changes/4-batch/2-actives/742-speed-up-the-cold-load-of-the-preview-re); the shell follows the same rule as Write and Edit"
- "refused: a shell write to T:/measure.log is outside the folders this agent may write in (<home>/Projets/markdown-okf-schema-studio.worktrees/batch-16-CR-742; <home>/Projets/gsemet-foss-planning-surface/projects/markdown-okf-schema-studio/changes/4-batch/2-actives/742-speed-up-the-cold-load-of-the-preview-re); the shell follows the same rule as Write and Edit" (`T:` was a `subst` alias of the CR scratch, since removed.)
