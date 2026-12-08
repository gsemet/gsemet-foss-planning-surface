# CR-563 verification, after the restack with a resolved conflict

Head: 250aae9d60fb4bc4ba01a037979eec66deecabf7

PR 637 (draft), base `chantier/batch-12/cr-562-...` dc5db8eed702b5f767966bb451b13c5ff5bd6c92. Previous judgment:
f2884bf1 on 0577cefc. Commands run from the worktree. `<repo>` = `gsemet/markdown-okf-schema-studio`.

Result: every code and specification claim holds at the head. One claim fails: the posted PR description (section 6).

## 0. Head and move (250aae9d)

`git rev-parse HEAD`; `git status --porcelain`; `git ls-remote origin <the two branches>`

    250aae9d60fb4bc4ba01a037979eec66deecabf7
    (status: clean)
    250aae9d...  refs/heads/chantier/batch-12/cr-563-keep-a-test-s-first-error-when-its-clean
    dc5db8ee...  refs/heads/chantier/batch-12/cr-562-measure-the-thresholds-of-qa-replay-c7-1

`git diff --name-only 0577cefc dc5db8ee` and `git diff --stat f2884bf1 HEAD`: one file in each,
`test/integration/realInput/qa210Replays.ts`.

`git range-diff 0577cefc..f2884bf1 dc5db8ee..250aae9d`

    1:  3a507724 ! 1:  e4d3acd9 test: keep a test's first error when its cleanup also fails
    2:  f2884bf1 = 2:  250aae9d docs: give the test cleanup rule its own paragraph

`git diff dc5db8ee HEAD -- test/integration/realInput/qa210Replays.ts`: only the import and the two `try`/`finally`
turned into `withCleanup` (labels "put the toolbar state back", "put the viewport back"). The base's measured floor and
its `waitFor` on `firstLineBeside` / `floatNarrows` are kept unchanged inside the inner body.

## 1. The helper keeps the first error (spec 5.1, I3, answers 1, 3, 4) (250aae9d, run again)

`fnm exec -- npm run compile; fnm exec -- node --test --test-reporter=spec out/test/build/finallyCleanup.test.js`

    ✔ a passing body and a passing cleanup return the body's value
    ✔ a failing body with a passing cleanup throws the body's own error
    ✔ a failing body keeps its error when the cleanup fails too, and the cleanup's error is logged
    ✔ a plain try/finally reports the cleanup's error in place of the first one
    ✔ a failing cleanup after a passing body fails with the cleanup's error
    ✔ a synchronous throw of the body or the cleanup counts as a rejection
    ✔ nested cleanups all run, and the first error is the one thrown
    tests 7, pass 7, fail 0

Not vacuous: the head's compiled test against a plain `try`/`finally` helper (`verifier/mutant/`),
`node --test --test-reporter=tap verifier/mutant/build/finallyCleanup.test.js`:

    not ok 3, not ok 6, not ok 7
    # pass 4
    # fail 3

Scenario failing on purpose, `STUDIO_ROOT=<worktree> node --test verifier/failing-scenario.test.js` (the first two
tests are meant to fail):

    cleanup "leave edit mode" failed after an earlier error: Error: VERIFIER: timed out waiting for edit mode off Call log: - waiting
    ✖ with withCleanup (expected to fail with the body's assertion)
        AssertionError [ERR_ASSERTION]: VERIFIER: the scenario's own assertion
    ✖ with a plain try/finally (expected to fail with the cleanup's timeout)
        Error: VERIFIER: timed out waiting for edit mode off
    ✔ the thrown object is the body's own, the cleanup ran once
    ✔ nested cleanup: every step runs, the first failing step's error is thrown after a passing body

## 2. Chosen sites (answer 2, spec 5.2, spec 4) (250aae9d, run again)

`git grep -n -E "finally \{|withCleanup\(|then\(undefined" HEAD -- <the five files>`

    trust-security.restricted.acceptance.ts: 52 withCleanup; 78 finally
    performanceProbe.ts: 124, 253, 256 withCleanup; 186 finally
    radioChoice.test.ts: 197, 321 withCleanup; 180, 203, 237, 381 finally
    qa210Replays.ts: 592, 599 withCleanup; no finally
    wideTableTab.ts: 174 withCleanup; no finally

The remaining `finally` blocks are in files identical to f2884bf1: carried from f2884bf: same blobs (VS Code commands,
`browser.close()`, synchronous dispose, a configuration update, the CDP throttle reset; none awaits a page action).

    git diff dc5db8ee...HEAD -- test/integration | grep -c -E "^[+-].*@(tests|implements|accepts)_req"  -> 0
    git diff -w dc5db8ee...HEAD -- test/integration | grep -c -E "^[+-].*assert\."                     -> 0
    git diff --name-only dc5db8ee...HEAD -- src requirements CHANGELOG.md skills | wc -l               -> 0
    git diff --stat dc5db8ee HEAD: 8 files, 199 insertions, 30 deletions
    git log --merges --oneline dc5db8ee..HEAD | wc -l                                                  -> 0

`CONTRIBUTING.md` 447-451 holds the rule paragraph. Longest changed file: 636 lines (limit 1 500).

## 3. The restacked toolbar replay in a real window (250aae9d, run again)

`env STUDIO_REAL_INPUT_SCENARIO=qa210-replays fnm exec -- npm run test:integration -- --trusted-only` (Windows;
log `verifier/qa210-replays-250aae9-run2.log`, excerpt `verifier/evidence/qa210-replays-250aae9.txt`)

    STEP start: real-input
    passed: real-input/qa210-replays (44308 ms)
    STEP done: real-input (44892 ms)
    Exit code:   0
    exit=0

`run.ts` 267-268 runs every entry of `QA210_REPLAYS`, whose last one is `scenarioToolbarExpandKeepsFirstLinesClear`
(c7-1). `grep 'cleanup "'` on the log: no line.

## 4. The other real-window sites (spec 6.4)

carried from f2884bf: the radio choice test, wide table Tab, restricted-workspace acceptance test, the helper and
`src/` are the same blobs (`git diff --stat f2884bf1 HEAD` lists only `qa210Replays.ts`). Heavy run 47952430995,
attempt 2, headSha f2884bf1, success (integration 1-3, acceptance, stress 1-2, perf), with the log lines
`STEP done: trust-001-s1-restricted-edit`, `passed: real-input/wide-table-tab`, two `PASS radio choice` lines.
Attempt 1's two failures were not the CR's (previous judgment). The performance probe is run by no CI job.

No heavy run exists at 250aae9d (`gh run list --branch <branch>`: only the pull_request run 47960334798 at this head).
For the one file the move touched, the proof is section 3, on Windows only; no Linux real-window run of this head.

## 5. Pull request checks and local gates (250aae9d)

`gh pr checks 637` (exit 0): static, static-windows, security, checks, report, viewer-graph, visual 1-4,
visual-scope pass; heavy jobs skipping.

`gh run view 47960334798`: pull_request, attempt 2, success, headSha 250aae9d. It checks out merge f276a422 of
250aae9d into main 0577cefc; its tree f3ff3da0 equals `HEAD^{tree}`.

Job logs (`verifier/static-147128145444.log`, `verifier/security-147128074377.log`):

    check-no-merge-commits: passed (3 commits since origin/main, no merge commit)
    check: passed
    ci-static: passed
    security-scan: passed for commit f276a422... (blocking findings 0, failures 0)
    ci-security: passed

Attempt 1 failed in viewer-graph only (and `checks` as its consequence), job 147120759849:
`guard: the README's Cream and Dark picture table wraps ...  page.goto: Timeout 30000ms exceeded.` The CR touches no
file of it.

No long gate is declared in chantier.yaml (`handoff CR-563`), so there is no gate log. `just preflight` was not run
at 250aae9d (`work/preflight.log` is f2884bf1's); its Windows stages, static and security, passed in CI on the same
tree (above). `just check` was not rerun by me.

## 6. The posted PR description (250aae9d): FAILS

`gh pr view 637 --json title,body,headRefOid,baseRefName,isDraft`

    headRefOid 250aae9d60fb4bc4ba01a037979eec66deecabf7, isDraft true, base the CR-562 branch
    title: test: keep a test's first error when its cleanup also fails

Summary, Deliverables, Changes, Impacts, Known gaps and Autonomous decisions still match the diff
`dc5db8ee...HEAD` (sections 1 and 2). The Test plan does not:

    - [x] Local gates: `just check` passed at f2884bf on Windows, all 15 steps ...
    - [x] Review: approved at f2884bf
    - [x] CI green at f2884bf: the pull request checks, and a full run with the real VS Code window jobs ...
    - [x] `just preflight` passed at f2884bf on Windows (static and security stages)

`git merge-base --is-ancestor f2884bf1 HEAD` -> exit 1. The four proofs name neither the head nor a carry or a stale
mark, and the rebase was not clean (the patch changed). `log CR-563`, `ship` at 250aae9d, reports the same four lines
in `off:`.

To fix (description only, no code change), with what is proven at 250aae9d:

- Review: approved at 250aae9 (`log CR-563`: `move f2884bf..250aae9 (conflict) inspector approved at 250aae9d...`).
- Pull request checks green at 250aae9 after one re-run of viewer-graph (section 5).
- The full real-window run stays at f2884bf, said as such: it covers the files unchanged since; the toolbar replay
  passed in a real window at 250aae9 on Windows (sections 3 and 4).
- `just preflight` and the unit-test counts: not claimed at 250aae9 unless run there (`work/conflict-resolver/conflicts.md`
  reports `just check` passed at 250aae9, 15 steps; not rerun here).

## Not covered

No real-window run with a deliberately failing assertion (answer 4: not required). The performance probe was
compiled, not run. No background task was started; no test window or node process of this worktree remains.

NOT VERIFIED
