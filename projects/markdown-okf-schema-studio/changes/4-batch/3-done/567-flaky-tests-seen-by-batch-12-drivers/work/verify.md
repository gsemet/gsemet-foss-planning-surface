# CR-567 verification (third judgment: short pass on the PR description, head unchanged)

Head: da9d7d4296f8380bbe7ab778002114d42b4306e3

Result: the change does what the specification says, and the PR description as posted now passes (claim 8). Claims 1 to 7 are carried from the second judgment at this same head.

## 1. Head, base and the move (da9d7d4)

Judged again in this pass: `git rev-parse HEAD` and `git rev-parse origin/<branch>` = da9d7d42; `git ls-remote origin main` = 25536a1c = the PR's `baseRefOid`; `git status --short` empty; PR 646 draft, OPEN, MERGEABLE, `headRefOid` da9d7d42.

Carried from da9d7d4: head and base have not moved.
- `git merge-base HEAD origin/main` = origin/main = 25536a1c; one commit above it.
- `git show <c> | git patch-id --verbatim`: 8c504af `62d29e1a`, cd60faf `d7bc5a6f`, da9d7d4 `d7bc5a6f`. So cd60faf and da9d7d4 hold the same patch.
- `git diff --stat 8c504af da9d7d4 -- <clip-kit test> <previewEditing> <stockCoexistence> <commentInContainerInChromium>`: no output (run again in this pass: no output). Only the Restricted Mode test differs.
- `git diff --name-only 0577cefc 25536a1 -- src package.json package-lock.json test/page test/integration/previewEditingHelpers.ts docs/demo-video scripts/node-test.mjs`: no output.

## 2. Scope and markers (carried from da9d7d4: head and code have not moved)

`git diff --stat origin/main...HEAD`: 5 test files, 85 insertions, 22 deletions (run again in this pass, same output); no `src/`, `requirements/`, CI or retry setting.
`git diff origin/main...HEAD | grep -E "^[+-].*(@tests_req|@accepts_req|@implements_req|assert)"`: two asserts of the Restricted Mode test re-indented with identical text, two `stockCoexistence` asserts with a message added and the same expression and expected value. No marker line.

## 3. The resolved conflict, item 1 (carried from da9d7d4: head and code have not moved)

- `git diff -w 8c504af da9d7d4 -- <acceptance file>`: only the `withCleanup` import, the `withCleanup(` wrapper, and the `finally` turned into its cleanup argument. Key press, disk-aware wait, sequence entries, final assertion and error message are unchanged.
- File read at head: `waitForState` keeps its default `timeoutMs = 20_000` and appends "Last seen" (support.ts 42-57); the waited state includes `disk`; final `assert.equal(fs.readFileSync(...), expected, "the file does not hold the edit")` present; `@accepts_req StRS-MDOKFSTUDIO-TRUST-001#S1` present; listeners disposed first in the cleanup.
- `test/shared/finallyCleanup.ts`: a body error is rethrown unchanged (so the sequence and `cause` survive), a cleanup error after it is logged; a cleanup error after a passing body is thrown. That last point is main's behaviour already (`git diff 0577cefc 25536a1 -- <file>`), not a change of this CR.

## 4. Items 2 to 5 against the specification

Carried from 8c504af: the four files are byte-identical (claim 1) and no product file or helper listed in claim 1 changed. Link wait for the current preview plus timeout details; `stockCoexistence` diagnostics only; `rmSync` with `maxRetries: 5, retryDelay: 100`; Chromium diagnostics and explicit `fill` timeout.

## 5. Real VS Code (heavy run 48002477591, carried from cd60faf: same patch; the later base move afff576..25536a1 touches no `src/` file and none of the three tests)

`gh run view 48002477591 --json headSha,event,status,conclusion,jobs`: headSha cd60faf4..., workflow_dispatch, completed, success (head, event and conclusion read again in this pass, same); every job success or skipped (release-check, toc-loop, release, tag-release, pages). Success includes acceptance (trust-security) 147260698118, integration (1) 147260698122, (2) 147260698213, (3) 147260698269, visual 1-4, static, static-windows, security, perf, stress (1), (2).
Job logs (`gh api --allow-escape-sequences .../jobs/<id>/logs`, kept in `work/scratch/artifacts-48002477591/`): `STEP done: trust-001-s1-restricted-edit (3197 ms)`; `STEP done: stock-coexistence (3594 ms)`; `STEP done: preview-editing (32117 ms)`; `grep -c "STEP failed"` = 0 in all four; `Validated version: 1.149.0`.

## 6. PR CI and local runs (carried from da9d7d4: same head; PR checks read again)

- `gh run view 48019706417`: headSha da9d7d42, pull_request, attempt 2, success. `gh pr checks 646`: static, static-windows, security, viewer-graph, visual 1-4, visual-scope, report, checks pass; heavy jobs skipped.
- Attempt 1: static-windows failed, `fail 1` of 6047, `the process list of Windows holds the test process itself, with its start time (20064 ms)`, a powershell `Get-CimInstance` error. `git diff --name-only origin/main...HEAD | grep -c hangWatchdog` = 0. Not this CR's.
- `work/preflight.log` (first line `rm -rf out .artifacts`): `check: clip-kit-test passed`, `check: unit passed`, `43 passed` (`test\build\test_plugin_manifests.py`), `security-scan: passed for commit da9d7d4296f8380bbe7ab778002114d42b4306e3 (blocking findings 0, failures 0)`, `ci-security: passed`, then the Windows skip line. `chantier handoff CR-567`: "before first push at da9d7d4: just preflight (Windows: static and security stages): pass". No long gate is configured; I ran none.
- Run at the second judgment: `fnm exec -- node scripts/node-test.mjs cr567v-page out/test/page/commentInContainerInChromium.test.js` (compiled by that preflight): `tests 17, pass 17, fail 0`.

## 7. Older proofs

- VS Code source lines, recorded event sequence, test fault and not product bug: carried from 8c504af: no product file moved and the recording code is unchanged (claim 3).
- Three forced-failure quotes: carried from 8c504af: the code that builds each message is unchanged.
- 20 local repeats (Restricted Mode path, link step, clip kit): carried from 8c504af (they ran on 0577cefc plus the changes then committed as 8c504af; `evidence/local-runs.txt`). Not rerun. For the Restricted Mode path the reason is claim 3: the wait and assertions are the same, only the cleanup wrapper changed, and the resolved file passed once in real VS Code (claim 5). For the other two, the files are identical.

## 8. PR description as posted (da9d7d4): passes

Judged in this pass.

- Posted text: `gh pr view 646 --json body` equals `work/pr-body.md` apart from trailing white space (`equal-trimmed: True`).
- Renders: `gh api repos/gsemet/markdown-okf-schema-studio/pulls/646 -H "Accept: application/vnd.github.html+json" --jq .body_html` gives the headings Summary, Deliverables, Changes, Impacts, Blast radius, Test plan, Known gaps; the table with five rows; the code blocks; six task items. No image.
- No `STALE` or `UNVERIFIED` mark, change-request number, role name, image link or username: a regex count over the posted body = 0.
- The point that failed before is fixed. "New or changed tests" now ends "All at da9d7d4 (carried from 8c504af: the other test files are unchanged; in the Restricted Mode test the wait and the assertions are unchanged, and only its cleanup moved into the main branch's shared cleanup helper)". The reason matches claims 1 and 3. "Local gates" reads "the Chromium comment tests, 17/17 at da9d7d4" (claim 6), and the "ran before the branch was last updated" sentence is gone.
- Local figures against `evidence/local-runs.txt`: "repeat 1 of 20; all 20 had the same events"; `preview-editing` runs 1 to 20 all `STEP done`; forced 2 s delay: run A `STEP failed: preview-editing`, run B `STEP done: preview-editing`; clip kit `passed 20, failed 0`.
- "43 plugin manifest tests, 0 blocking security findings": claim 6.
- "Review: approved at da9d7d4 (carried from cd60faf, same patch)": `chantier log CR-567` has "move 8c504af..cd60faf (conflict) inspector approved at cd60faf4..."; patch ids in claim 1.
- "CI green": `gh pr checks 646` at da9d7d4: static, static-windows, security, viewer-graph, visual, visual-2, visual-3, visual-4, visual-scope, report, checks pass; the rest skipping. Re-run sentence: claim 6. Full run: claim 5. "The main branch changed no product code since": `git rev-parse cd60faf^` = afff576; `git diff --name-only afff576 25536a1 -- src sphinx skills package.json package-lock.json media resources syntaxes`: no output. The one packaging change, `.vscodeignore`, only leaves `.gitleaks.toml` out of the VSIX.
- Known gaps: two bullets (original failures not reproduced; link repeats ran an altered step). No `UNVERIFIED` claim, no `before-after.md`, no accepted failed claim needs another.
- Summary, Deliverables, Changes, Impacts, Blast radius match the diff and proofs: carried from da9d7d4: the second judgment accepted them and their text matches the five-file diff at this head.

## Remarks (not failed claims)

- "New or changed tests" stays unchecked; it claims nothing false (the template's item also asks that the tests fail on the previous code).
- The event sequence and the three forced-failure quotes in the body carry no SHA of their own. They show what a developer sees; their carry is in claim 7.
- The full run did not run the main branch's later changes to `test/integration/checkboxToggle.test.ts` and `test/shared/stressPlan.ts`; the body claims only that no product code changed.
- No background task was started.

VERIFIED
