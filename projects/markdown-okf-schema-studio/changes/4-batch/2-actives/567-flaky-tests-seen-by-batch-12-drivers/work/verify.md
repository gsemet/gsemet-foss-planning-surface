# CR-567 verification

Head: 8c504afcac23437de77a404eee3fcc44ce423140

All claims judged at 8c504af. `git rev-parse HEAD` and `git ls-remote origin <branch>` both give that SHA; `git merge-base origin/main HEAD` = origin/main = 0577cefc; one commit above it. No PR (`gh pr list --head <branch> --state all` gives `[]`), so `work/pr-body.md` is judged as the description. No image to check.

## 1. Scope and markers (8c504af)

`git diff --stat origin/main...HEAD`: 5 test files, 73 insertions, 12 deletions; no `src/`, `requirements/`, CI or retry setting.
`git diff origin/main...HEAD | grep -E "^[+-].*(@tests_req|@accepts_req|@implements_req|assert)"`: only the two `stockCoexistence` asserts (same expression and expected value, message added). No marker line added or removed.

## 2. Each item against the specification (8c504af, read from `git diff origin/main...HEAD`)

- Item 1: change and save listeners (version, isDirty, content changes), disposed in `finally`; waited state adds `disk` and requires `disk === expected`; `waitForState` keeps its 20 s default and prints "Last seen" (support.ts 42-58); the catch prints `document.version` and the sequence; the final `assert.equal(fs.readFileSync(...), expected, "the file does not hold the edit")` is unchanged; `@accepts_req StRS-MDOKFSTUDIO-TRUST-001#S1` still at line 36. OK.
- Item 2: `await waitForCurrentPreview(document)` after the file write, before the `previewLink` send; the timeout adds active editor, caret line, visible editors. `grep -rn "LinkResult.*ForTests\|getLast.*Link" src test/shared`: no output, so no last-link-result hook to print. Cause checked in code: `src/session/pageMessages.ts:52` gates `previewLink` as "page-state"; a `matchesCurrent` mismatch (line 300) goes to `reportStaleEdit` (line 243), which has no branch for it in the lines read, so it is dropped; `matchesCurrent` requires the stage's requestId (previewManager.ts 179-185). OK.
- Item 3: both assertions keep their intent; messages print documentUri, phase, status, requestId and custom editor tabs with isActive. Diagnostics only. OK.
- Item 4: `rmSync(... maxRetries: 5, retryDelay: 100)`. OK. "Node pauses on Windows, immediate elsewhere": `work/scratch/node-src/node_file.cc` 1863-1869 is `Sleep(i * retryDelay)` on Windows, `sleep(i * retryDelay / 1000)` otherwise (0 s for i up to 5); `permission_denied` is retried on Windows (1823-1825). That source is the stored copy, not refetched.
- Item 5: `commentPageState` prints selection, button and box exists/visible, posted types; `fill` has `TIMEOUT_MS`; the original error is kept as `cause`. Diagnostics only. OK.

## 3. Heavy run 47971195581 (8c504af)

`gh run view 47971195581 --json headSha,event,status,conclusion,jobs`: headSha 8c504afcac23437de77a404eee3fcc44ce423140, workflow_dispatch; final status completed, conclusion success; no job other than success or skipped. Success: acceptance (trust-security) 147157443996, integration (1) 147157443878, (2) 147157444162, (3) 147157444235, visual, visual-2, visual-3, visual-4, static, static-windows, security, viewer-graph, perf, stress (1), stress (2), report, checks, gallery (in progress at first read, completed/success at the second). Skipped: release-check, toc-loop, release, tag-release, pages.
Job logs (`gh api --allow-escape-sequences .../jobs/<id>/logs`): `STEP done: trust-001-s1-restricted-edit (3098 ms)`; `STEP done: stock-coexistence (2931 ms)`; `STEP done: preview-editing (31609 ms)`; `grep -c "STEP failed"` = 0 in all four; VS Code `Validated version: 1.149.0`.

## 4. Local runs (8c504af, Windows)

- `just clip-kit-test`: `tests 70, pass 70, fail 0`.
- `just compile`, then `fnm exec -- node scripts/node-test.mjs cr567v-page out/test/page/commentInContainerInChromium.test.js`: `tests 17, pass 17, fail 0`.

## 5. Forced-failure quotes of pr-body.md (8c504af)

- Chromium, rerun here: copy of the compiled test in `out/` with the `fill` selector changed to `[data-forced-missing]` (copy and report folders removed after; `git status --short` empty). Exit 1, 16 fail 1 pass. Output: `Error: TimeoutError: page.fill: Timeout 30000ms exceeded.` / `Call log: - waiting for locator('[data-forced-missing]')` / `The page at the failure: {"selection":"","createButton":{"exists":false,"visible":false},"composeBox":{"exists":true,"visible":true},"posted":["previewReady"]}`. The PR quote matches; it leaves out the `Error: ` prefix and the call log without marking it.
- Link timeout, not rerun (real window): `evidence/local-runs.txt` run A holds `Error: Timed out waiting for the relative Markdown link to open at its fragment. Active editor: none, caret line none; visible editors: <repo>\...\frontmatter-edit-mA4B1X\finding.md.`; the text matches the code (previewEditingHelpers.ts 14 plus the added catch) and r1.md. The PR elides the folder suffix and the `Error: ` prefix.
- stock-coexistence, not rerun (real window): `evidence/local-runs.txt` item 3 holds the quoted message, documentUri `preview-other.md`, phase building, status pending, requestId 1; it matches the code's message and r1.md. URI and tabs elided with `...`.

## 6. Restricted Mode claim (8c504af)

- `mainThreadDocuments.ts:115` holds the quoted line verbatim. `curl` of tag 1.149.0 for `mainThreadDocuments.ts` and `textFileEditorModel.ts`, then `diff -q` against `work/scratch/vscode-1.149.0/`: no difference.
- Order: `modelService.ts:449` fires `onModelAdded` inside `createModel`; `mainThreadDocuments.ts:259` makes the `ModelTracker`, which subscribes at line 99; `textEditorModel.ts:172` calls `createModel`; `textFileEditorModel.ts` calls `createTextEditorModel` at 660 and only then `installModelListeners` at 663 (subscribe at 687, `setDirty(true)` at 732). `textModel.ts:244-246` uses one emitter for these listeners. The stored copies of modelService/textModel/textEditorModel were not refetched.
- Recorded sequence: `evidence/local-runs.txt` item 1 shows `dirty false, content changes 1`, then `dirty true, content changes 0`, then `save`, as the PR quotes. Test fault, not a product bug, is supported. As the PR says, the original failure was not reproduced.

## 7. Repeat and gate claims of the Test plan (8c504af)

- Restricted path 20 times: r1.md ("20/20 passed, same events each time"), `evidence/local-runs.txt` header "repeat 1 of 20; all 20 had the same events". Per-run lines are not kept (the `out/cr567-*.log` files are gone from the worktree); not rerun.
- Link step 20 times: 20 `STEP done: preview-editing` lines in `evidence/local-runs.txt`; forced delay run A fails without the wait, run B passes with it. The limits (real-input left out, one wait replaced) are stated under Known gaps and match r1.md.
- Clip kit 20 times: r2.md and `evidence/local-runs.txt` ("passed 20, failed 0"). r2 ran on 0577cefc plus the then uncommitted round 1 changes.
- `just preflight`: `work/preflight.log` first line `rm -rf out .artifacts`; line 200 `security-scan: passed for commit 8c504afc... (blocking findings 0, failures 0)`; `43 passed`; ends `ci-security: passed` and the Windows skip line. `chantier handoff CR-567`: note "before first push at 8c504af: just preflight (Windows: static and security stages): pass"; no long gate is configured in chantier.yaml, and I ran none.
- Requirements "No behaviour change" and Changelog "No user-facing change": see claim 1.
- One line per test in the PR (fixed or diagnostics only): the Deliverables table, five rows.

## Remark (not a failed claim)

The Summary says the code shows the cause of the three fixed tests; for the clip kit it shows an unretried removal, not a recorded EPERM. The table row and Known gaps say so.

VERIFIED
