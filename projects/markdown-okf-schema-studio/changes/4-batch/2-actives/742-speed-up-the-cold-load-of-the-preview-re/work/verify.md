# CR-742 verification

Result: NOT VERIFIED
Head: 969a23d3ee9b86e6f6c3b5210e71c45d5686fb61
Failed: C10 (heading "C10"): the heavy run at this head is red on `comment-anchors`, which is not red on main.
For the Driver (not judged): the PR body says "The measured figures are below" then "not measured yet"; figures in `../evidence/`.

## Basis

- Head 969a23d3e, base origin/main 27cd6f626c59abdf3e01f7a5a0ffd6a9869b0dc5 (`git ls-remote origin main`, unchanged at the end). `git status --short`: empty.
- PR 898, draft. `gh pr view 898 --json statusCheckRollup`: 18 SUCCESS, 10 SKIPPED (real-window jobs), none pending.
- Heavy run: `gh run view 52504687207 --json attempt,status,conclusion,headSha` -> attempt 1, completed, failure, 969a23d3e. Nothing pending.
- Gate, not rerun: `handoff CR-742` notes "before first push at 82d9d70: just check: unit 9534 pass, 1 flake (find bar in Chromium, 6/6 alone), every other step pass" and "r3 inspector approved at 8e5a171, committed as 82d9d70ae". The project sets no long gate.
- Evidence below is in `<CR folder>/evidence/`. All claims judged at 969a23d3e.

## Claims

C1 PASS (969a23d3e). Tests in `test/node-services/renderWorker.test.ts` ("a render asked before the worker is ready waits for it, and an abort then rejects it at once"), options read from `createVscodeHost`; CI `static-unit` and `static-windows-unit` pass. Fails on 37832cd3: the head's test block appended to that commit's test file, compiled, run with `node --import ./scripts/register-myst-patches.mjs --test --test-force-exit --test-timeout=30000 --test-name-pattern=... out/test/node-services/renderWorker.test.js` -> exit 1 (rendered in the host: actual `never:...received`, expected none). Log `c1-c2-on-37832cd3.log`. The head's whole file does not compile on that older base. "The pull request shows that failure" is the description, not judged; the body only ticks "they fail on the previous code".
C2 PASS (969a23d3e). Test "after an idle stop, a render waits for the new worker and an abort rejects it at once"; same run on 37832cd3: the second test fails ("timed out after 30000ms"). Same log.
C3 PASS (969a23d3e). `grep -rnE 'inlineWhileWarmingMaxChars|warmAfterInlineDelayMs|inlineWarmupRenders|canRenderInlineWhileWarming|scheduleWarm' src test requirements` -> no match, exit 1.
C4 PASS (969a23d3e). `test/host/workerStart.test.ts` run at head: 4/4 pass (`c4-head.log`). With `host.previewRenderer?.warm();` removed from `activation.ts` (detached scratch worktree): the three ways in fail "actual 0 expected 1", the Markdown-file-alone case passes (`c4-without-warm.log`). This removal stands for the 37832cd3 failure: the run on that tree was not meaningful (launched without the `--import` flag).
C5 PASS (969a23d3e). Read the tests of each kept gain: `bundleSplit`, `highlight`, `confLocator`, `firstRender` (typing delay, pending page once, error page, lock not awaited, lock failure, no unhandled rejection), `openCompletes`, `diagramRuntime` (diagram added after a theme change; same `.myst-diagram` selector as the drawing), `paths`, `fileReads`. CI unit jobs pass at head. Not rerun locally.
C6 PASS (969a23d3e). `git diff origin/main HEAD -- test`: no assertion changed in the security, trust or comment tests (`fileFacts.test.ts`: a comment path only). `fileReads.test.ts` "over the VS Code host's files, the resource checks refuse..." covers outside root, leaving symlink, directory, over size. CI green.
C7 PASS (969a23d3e). `test/host-vscode/fileReads.test.ts`: local, missing, denied, remote simulated, virtual served, virtual missing or other. `workerStart.test.ts`: non-file document gets "Open a Markdown file to use Markdown OKF-Schema Studio.", the message of main's `activation.ts`. CI unit jobs pass.
C8 PASS, Windows only (969a23d3e). The heavy run did not reach this case (`integration (1)` stopped at `comment-anchors`, before `file-reads`). One case run locally, the one this CR adds: `node work/verifier/evidence/run-c8.js` (VS Code 1.151.1, `--extensionTestsPath=out/test/integration/fileReads.test.js`) -> "exit code 0", no skipped-links line (`c8-run.js`, `c8-run.log`; the ENOTDIR lines are the expected reads of a file as a folder). Linux and macOS not proven.
C9 PASS (969a23d3e). `c9-measurement.md`, `c9-samples.json` (84 samples, 6 lost to a capture race, 12 of 84 warm-up), `c9-harness-*`. Medians main -> head, ms: side at rest 447.5 -> 268.5 (1.67x), side at start 646 -> 583.5 (1.11x), tab at start 816 -> 769, tab at rest 550 -> 533. The gain is much smaller than 0.93 s / 11.5x claimed at first: main itself opens in 0.45 to 0.82 s, and 4.71 s / 10.7 s are not reproduced. Summary in the PR: still to be written (Driver; description not judged).
C10 FAIL (969a23d3e). PR CI green, but the heavy run 52504687207 failed. (a) `integration (1)`, `comment-anchors`: "Timed out waiting for the document to be saved" (`commentAnchors.test.ts` line 112, Ctrl+S after typing). Main's heavy run at 27cd6f62 passed integration; no such failure seen in the integration jobs of runs 52506044600, 52504138340, 52472310276, 52383338202. Cause unknown: a flake or this CR, not established; needs a rerun or a diagnosis. (b) `acceptance (rendering-core)` `preview-003-s1-stale`: also red on main (runs 52498585349, 52487843230), not the CR's. `report` and `checks` fail as a consequence; the other jobs pass.
C11 PASS (969a23d3e). `git diff --quiet origin/main HEAD -- src/host-vscode/workspaceSettingsFiles.ts` -> exit 0, identical.
C12 PASS (969a23d3e). Read the WORK-004 verification notes and the `requirements/tiers/log.md` entry: the worker starts first, a render waits for it, every render stays in the worker but the existing fallback; no host rendering of small documents. `requirements-lint` is in CI `static`, pass.

## Refusals met (exact text, `<home>` for the user folder)

Both commands were refused whole; neither was worked around: the stray copy was dropped, the log went to the CR folder.

- "refused: a shell write to /tmp/ is outside the folders this agent may write in (<home>/Projets/markdown-okf-schema-studio.worktrees/batch-16-CR-742; <home>/Projets/gsemet-foss-planning-surface/projects/markdown-okf-schema-studio/changes/4-batch/2-actives/742-speed-up-the-cold-load-of-the-preview-re); the shell follows the same rule as Write and Edit"
- "refused: a shell write to T:/measure.log is outside the folders this agent may write in (<home>/Projets/markdown-okf-schema-studio.worktrees/batch-16-CR-742; <home>/Projets/gsemet-foss-planning-surface/projects/markdown-okf-schema-studio/changes/4-batch/2-actives/742-speed-up-the-cold-load-of-the-preview-re); the shell follows the same rule as Write and Edit" (`T:` was a `subst` alias of the CR scratch, since removed.)
