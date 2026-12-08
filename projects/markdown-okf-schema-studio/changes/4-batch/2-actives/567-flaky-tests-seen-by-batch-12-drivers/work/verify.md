# CR-567 verification (second judgment, after the move 8c504af..da9d7d4)

Head: da9d7d4296f8380bbe7ab778002114d42b4306e3

Result: the change does what the specification says; the PR description as posted fails one rule (claim 8). Only a body edit is needed, no code.

## 1. Head, base and the move (da9d7d4)

- `git rev-parse HEAD` and `git ls-remote origin <branch>` give da9d7d42; `git merge-base HEAD origin/main` = origin/main = 25536a1c; one commit above it; `git status --porcelain` empty. PR 646: draft, OPEN, MERGEABLE, base main at 25536a1c, headRefOid da9d7d42.
- `git show <c> | git patch-id --verbatim`: 8c504af `62d29e1a`, cd60faf `d7bc5a6f`, da9d7d4 `d7bc5a6f`. So cd60faf and da9d7d4 hold the same patch.
- `git diff --stat 8c504af da9d7d4 -- <clip-kit test> <previewEditing> <stockCoexistence> <commentInContainerInChromium>`: no output. Only the Restricted Mode test differs.
- `git diff --name-only 0577cefc 25536a1 -- src package.json package-lock.json test/page test/integration/previewEditingHelpers.ts docs/demo-video scripts/node-test.mjs`: no output.

## 2. Scope and markers (da9d7d4)

`git diff --stat origin/main...HEAD`: 5 test files, 85 insertions, 22 deletions; no `src/`, `requirements/`, CI or retry setting.
`git diff origin/main...HEAD | grep -E "^[+-].*(@tests_req|@accepts_req|@implements_req|assert)"`: two asserts of the Restricted Mode test re-indented with identical text, two `stockCoexistence` asserts with a message added and the same expression and expected value. No marker line.

## 3. The resolved conflict, item 1 (da9d7d4)

- `git diff -w 8c504af da9d7d4 -- <acceptance file>`: only the `withCleanup` import, the `withCleanup(` wrapper, and the `finally` turned into its cleanup argument. Key press, disk-aware wait, sequence entries, final assertion and error message are unchanged.
- File read at head: `waitForState` keeps its default `timeoutMs = 20_000` and appends "Last seen" (support.ts 42-57); the waited state includes `disk`; final `assert.equal(fs.readFileSync(...), expected, "the file does not hold the edit")` present; `@accepts_req StRS-MDOKFSTUDIO-TRUST-001#S1` present; listeners disposed first in the cleanup.
- `test/shared/finallyCleanup.ts`: a body error is rethrown unchanged (so the sequence and `cause` survive), a cleanup error after it is logged; a cleanup error after a passing body is thrown. That last point is main's behaviour already (`git diff 0577cefc 25536a1 -- <file>`), not a change of this CR.

## 4. Items 2 to 5 against the specification

Carried from 8c504af: the four files are byte-identical (claim 1) and no product file or helper listed in claim 1 changed. Link wait for the current preview plus timeout details; `stockCoexistence` diagnostics only; `rmSync` with `maxRetries: 5, retryDelay: 100`; Chromium diagnostics and explicit `fill` timeout.

## 5. Real VS Code (heavy run 48002477591, carried from cd60faf: same patch; the later base move afff576..25536a1 touches no `src/` file and none of the three tests)

`gh run view 48002477591 --json headSha,event,status,conclusion,jobs`: headSha cd60faf4..., workflow_dispatch, completed, success; every job success or skipped (release-check, toc-loop, release, tag-release, pages). Success includes acceptance (trust-security) 147260698118, integration (1) 147260698122, (2) 147260698213, (3) 147260698269, visual 1-4, static, static-windows, security, perf, stress (1), (2).
Job logs (`gh api --allow-escape-sequences .../jobs/<id>/logs`, kept in `work/scratch/artifacts-48002477591/`): `STEP done: trust-001-s1-restricted-edit (3197 ms)`; `STEP done: stock-coexistence (3594 ms)`; `STEP done: preview-editing (32117 ms)`; `grep -c "STEP failed"` = 0 in all four; `Validated version: 1.149.0`.

## 6. PR CI and local runs (da9d7d4)

- `gh run view 48019706417`: headSha da9d7d42, pull_request, attempt 2, success. `gh pr checks 646`: static, static-windows, security, viewer-graph, visual 1-4, visual-scope, report, checks pass; heavy jobs skipped.
- Attempt 1: static-windows failed, `ℹ fail 1` of 6047, `the process list of Windows holds the test process itself, with its start time (20064 ms)`, a powershell `Get-CimInstance` error. `git diff --name-only origin/main...HEAD | grep -c hangWatchdog` = 0. Not this CR's.
- `work/preflight.log` (first line `rm -rf out .artifacts`): `check: clip-kit-test passed`, `check: unit passed`, `43 passed`, `security-scan: passed for commit da9d7d4296f8380bbe7ab778002114d42b4306e3 (blocking findings 0, failures 0)`, `ci-security: passed`, then the Windows skip line. `chantier handoff CR-567`: "before first push at da9d7d4: just preflight (Windows: static and security stages): pass". No long gate is configured; I ran none.
- Run here: `fnm exec -- node scripts/node-test.mjs cr567v-page out/test/page/commentInContainerInChromium.test.js` (compiled by that preflight): `tests 17, pass 17, fail 0`.

## 7. Older proofs

- VS Code source lines, recorded event sequence, test fault and not product bug: carried from 8c504af: no product file moved and the recording code is unchanged (claim 3).
- Three forced-failure quotes: carried from 8c504af: the code that builds each message is unchanged.
- 20 local repeats (Restricted Mode path, link step, clip kit): carried from 8c504af (they ran on 0577cefc plus the changes then committed as 8c504af; `evidence/local-runs.txt`). Not rerun here. For the Restricted Mode path the reason is claim 3: the wait and assertions are the same, only the cleanup wrapper changed, and the resolved file passed once in real VS Code (claim 5). For the other two, the files are identical.

## 8. PR description as posted (da9d7d4): FAILED

`gh pr view 646 --json body` differs from `work/pr-body.md` by one trailing newline only (`diff`).
Matching the diff and the proofs: Summary, Deliverables table (five rows, one per test), Changes, Impacts ("No visual change" plus quotes), Blast radius, Known gaps, "Local gates ... at da9d7d4" (claim 6), "Review: approved at da9d7d4 (carried from cd60faf, same patch)" (`chantier log CR-567`: "move 8c504af..cd60faf (conflict) inspector approved at cd60faf4..."; patch ids in claim 1). Project template sections present; no internal reference; no image.

Failed: the local proofs name no SHA. The posted text reads:

- "New or changed tests: ... Locally on Windows, the Restricted Mode path passed 20 times in a row. The link step passed 20 times in a row; ... The clip kit test file passed 20 times in a row."
- "The local repeats above and the Chromium comment tests (17/17) ran before the branch was last updated on the main branch"

Rule (`help verifier-description`): "a proof names no SHA: the head, or `carried from <sha7>` with its reason". The sentence also does not tell the reader that an update resolved a conflict in the repeated Restricted Mode test: the last update (cd60faf to da9d7d4) was clean, the one before was not.

Fix, body only:
- in "New or changed tests": "at da9d7d4 (carried from 8c504af: the other test files are unchanged; in the Restricted Mode test the wait and assertions are unchanged, and only its cleanup moved into the main branch's shared cleanup helper)";
- in "Local gates": replace the "ran before ..." sentence; the Chromium comment tests can read "17/17 at da9d7d4" (claim 6).

## Remarks (not failed claims)

- "CI green" is still unchecked although the PR checks pass (claim 6); when ticked it needs the SHA, and may name the heavy run 48002477591 at cd60faf.
- No background task was started.

NOT VERIFIED
