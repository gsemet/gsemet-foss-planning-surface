# CR-563 verification

Head: f2884bf111a773c284b0af350ab92b21ea267ce1

PR 637 (draft). Base `origin/main` 0577cefc20b2296e6a1da14a7c60d6bb57009ce7, which is also the merge base.
All claims were judged at f2884bf1. Commands run from the worktree. `<repo>` = `gsemet/markdown-okf-schema-studio`.

## 0. Head under test

`git rev-parse HEAD`; `git status --short`; `git ls-remote origin refs/heads/main refs/heads/chantier/batch-12/cr-563-...`

    f2884bf111a773c284b0af350ab92b21ea267ce1
    (status: clean)
    f2884bf1...  refs/heads/chantier/batch-12/cr-563-keep-a-test-s-first-error-when-its-clean
    0577cefc...  refs/heads/main

## 1. The helper keeps the first error (spec 5.1, I3, answers 1, 3, 4)

### 1a. Unit test at the head (f2884bf1)

`fnm exec -- npm run compile; fnm exec -- node --test --test-reporter=spec out/test/build/finallyCleanup.test.js`

    ✔ a passing body and a passing cleanup return the body's value
    ✔ a failing body with a passing cleanup throws the body's own error
    ✔ a failing body keeps its error when the cleanup fails too, and the cleanup's error is logged
    ✔ a plain try/finally reports the cleanup's error in place of the first one
    ✔ a failing cleanup after a passing body fails with the cleanup's error
    ✔ a synchronous throw of the body or the cleanup counts as a rejection
    ✔ nested cleanups all run, and the first error is the one thrown
    tests 7, pass 7, fail 0

Read in `test/build/finallyCleanup.test.ts`: the four cases of spec 5.1 are tests 1, 5, 2 and 3. They assert the
same error object (`error === first`), one run of the cleanup, the exact log line with the label, and no log
after a passing body. Test 4 is the masking plain `try`/`finally`. The test imports `../shared/finallyCleanup`.

It is not vacuous: the same compiled test against a helper that is a plain `try`/`finally`
(`verifier/mutant/`, output `verifier/evidence/mutant-plain-finally.txt`):

    not ok 3 - a failing body keeps its error when the cleanup fails too, ...
    not ok 6 - a synchronous throw of the body or the cleanup counts as a rejection
    not ok 7 - nested cleanups all run, and the first error is the one thrown
    # pass 4
    # fail 3

### 1b. Own probe of the shipped helper: a scenario failing on purpose (f2884bf1)

`STUDIO_ROOT=<worktree> fnm exec -- node --test --test-reporter=spec <work>/verifier/failing-scenario.test.js`
(requires `out/test/shared/finallyCleanup.js`; full output `verifier/evidence/failing-scenario.txt`). The first two
tests are meant to fail.

    cleanup "leave edit mode" failed after an earlier error: Error: VERIFIER: timed out waiting for edit mode off Call log: - waiting
    ✖ with withCleanup (expected to fail with the body's assertion)
        AssertionError [ERR_ASSERTION]: VERIFIER: the scenario's own assertion
    ✖ with a plain try/finally (expected to fail with the cleanup's timeout)
        Error: VERIFIER: timed out waiting for edit mode off
    ✔ the thrown object is the body's own, the cleanup ran once
    ✔ nested cleanup: every step runs, the first failing step's error is thrown after a passing body

The last test copies the shape of the performance probe's nested cleanup; it does not run the probe itself.

## 2. Chosen sites (answers 2; spec 5.2) (f2884bf1)

`git grep -n -E "finally|withCleanup\(|\.then\(undefined|\.catch\(" HEAD -- <the five files>`, and the same on `origin/main`.

Rewritten (base `finally` gone, `withCleanup` at the head):

- `radioChoice.test.ts`: base 198 and 324; head 197 (`setEditMode(page, true)`) and 321 (Escape, `waitFor`, `setEditMode(page, false)`).
- `wideTableTab.ts`: base 203; head 174. No `finally` left. The `bufferText` assertion stays after it.
- `qa210Replays.ts`: base 567 and 572; head 547 and 554. No `finally` left.
- `trust-security.restricted.acceptance.ts`: base 65-67 (logged and swallowed); head 52.
- `performanceProbe.ts`: base 252-254 (swallowed silently); head 124, 253-265 (nested).

`finally` blocks that remain in these files, read at the head; none awaits a page action:

| Place | What it does | Why it stays |
|---|---|---|
| radioChoice 180 (`withPlan`) | dispose preview, `showTextDocument`, `revertAndCloseActiveEditor`, `fixture.dispose()` | VS Code commands, not a page action; outside answer 2. Can still replace a first error (said in Known gaps) |
| radioChoice 203 (`run`) | `browser.close()` | out of scope (spec 2) |
| radioChoice 237 | `undoTrace.dispose()` | synchronous, out of scope (spec 2) |
| radioChoice 381 (`readOnlyFile`) | configuration `update` | no page wait (spec 3.1) |
| trust-security 78 (`run`) | `browser.close()` | out of scope (spec 2) |
| performanceProbe 186 | CDP `setCPUThrottlingRate` 1 and `detach`, both `.catch(() => undefined)` | unchanged from base; cannot reject, so cannot mask; not one of the two precedents of spec 3.3 |

Observation, not a failed claim: that CDP block still ignores its own errors, so the PR's sentence about the probe
holds for its end-of-scenario cleanup (the one it ignored in spec 3.3), not for this CPU-throttle reset.

No marker, assertion, `src/`, `requirements/`, `CHANGELOG.md` or `skills/` change:

    git diff origin/main...HEAD -- test/integration | grep -c -E "^[+-].*@(tests|implements|accepts)_req"   -> 0
    git diff -w origin/main...HEAD -- test/integration | grep -c -E "^[+-].*assert\."                      -> 0
    git diff --name-only origin/main...HEAD -- src requirements CHANGELOG.md skills | wc -l                -> 0
    git diff --stat: 8 files, 199 insertions, 30 deletions (CONTRIBUTING.md and test/ only)

`CONTRIBUTING.md` 447-451 holds the rule paragraph, under "## Checks" (spec 4).

## 3. Real-window jobs and PR checks (f2884bf1)

`gh run view 47952430995 --json headSha,conclusion,attempt,event,jobs`

    attempt 2, workflow_dispatch, headSha f2884bf111a773c284b0af350ab92b21ea267ce1, conclusion success
    success: integration (1)(2)(3), acceptance (trust-security), stress (1)(2), perf, static, static-windows,
    security, visual 1-4, viewer-graph, report, gallery, checks; skipped: toc-loop, release*, tag-release, pages

The rewritten code ran there (logs by `gh api repos/<repo>/actions/jobs/<id>/logs`, kept in
`scratch/artifacts-47952430995/logs/`):

    147107313172  STEP done: trust-001-s1-restricted-edit (3173 ms)
    147107361542  passed: real-input/wide-table-tab (5362 ms)
    147107361542  passed: real-input/toolbar-expand-keeps-first-lines-clear (1984 ms)
    147107386309  PASS radio choice: click, undo, selected no-op, Tab entry, arrows, Space, Enter, focus kept
    147107386309  PASS radio choice: a click with a block editor open writes nothing

The performance probe did not run: `test/integration/realInput/run.ts` 230-236 runs it only as the single scenario
`probe`, and `git grep REAL_INPUT_SCENARIO HEAD -- justfile .github scripts package.json` finds only `stress` and `toc-loop`.

`gh pr checks 637` (exit 0): static, static-windows, security, checks, report, viewer-graph, visual 1-4,
visual-scope pass; the heavy jobs skipping. `gh run view 47952402727`: pull_request, attempt 2, success, same SHA.

Attempt 1 failures (`gh run view 47952430995 --attempt 1`, job logs):

    acceptance (trust-security) 147093700268: STEP failed: trust-001-s1-restricted-edit (3348 ms): the file does not hold the edit
    viewer-graph 147093699820 (and 147093607694 of run 47952402727): guard: the README's Cream and Dark picture
    table ... page.goto: Timeout 30000ms exceeded.
    (report and checks failed as their consequence)

Neither is the CR's. The first failed the same way without it: job 146269424145 (run 47708805986, head 0210e91d)
logs `STEP failed: trust-001-s1-restricted-edit (3230 ms): the file does not hold the edit`; at 0210e91d the test
file has blob 4280d5e7 (equal to origin/main's) and `test/shared/finallyCleanup.ts` answers 404. No
`cleanup "` line is in the attempt 1 log, and the CR's diff of that test leaves the wait and the assertion unchanged.
Diagnosis: `work/debugger/diagnosis.md` (the save race itself was not re-probed here). The viewer-graph guard is in
a part the diff does not touch.

## 4. Local gates (f2884bf1)

Not rerun (evidence plan). No long gate is declared in chantier.yaml (`handoff CR-563`: `[ ] long gate passed
(... none in chantier.yaml ...)`), so there is no gate log. `work/preflight.log` is complete to its last line:

    1:   rm -rf out .artifacts
    6:   check-no-merge-commits: passed (2 commits since origin/main, no merge commit)
    41:  check: passed
    72:  ci-static: passed
    200: security-scan: passed for commit f2884bf111a773c284b0af350ab92b21ea267ce1 (blocking findings 0, failures 0)
    201: ci-security: passed
    202: preflight: visual, viewer-graph, integration, acceptance, perf, report and gallery stages skipped on Windows; CI runs them ...

Driver note in `log CR-563`: `just preflight: pass at f2884bf (Windows: static and security stages)`; the exit code 0
is the Driver's observation, not mine.

`just check` as the PR states it:

- `work/check-r2b.log`: 15 steps listed passed, `check: passed`.
- `out/reports/check/unit.log` (written by the preflight run at the head): tests 6045, pass 6041, fail 0, skipped 4.
- `work/check-r2.log` (first run): 6040 pass, 1 fail, `CR-550: a launch whose root process is gone on two polls is lost at once` (20074 ms).
- Alone, now: `node --test --test-name-pattern="lost at once" out/test/build/integrationRunEnd.test.js` -> tests 1, pass 1, fail 0 (1443 ms). The diff does not touch it.

## 5. The posted PR title and body (f2884bf1)

`gh pr view 637 --json title,body,isDraft,headRefOid` against `git diff origin/main...HEAD`,
`.agents/guidelines/pull-request.guidelines.md` and `.github/PULL_REQUEST_TEMPLATE.md`.

    title: test: keep a test's first error when its cleanup also fails
    isDraft true, headRefOid f2884bf111a773c284b0af350ab92b21ea267ce1

- Sections present: Summary, Deliverables (code sketch, table), Changes, Impacts ("No visual change" with its
  reason), Blast radius (Grade: 1), Known gaps, Autonomous decisions, Test plan; ends with the Claude Code line.
  No image, no `STALE` mark.
- No change request number, round, role or planning path in title or body.
- The four-row table matches the helper's code and the tests of 1a.
- Changes list matches the 8 files: helper and unit test, radio choice, wide table Tab, toolbar unroll replay,
  restricted-workspace test and manual probe, CONTRIBUTING.md. Nothing delivered is unmentioned.
- "fail on the previous code": the test imports a module absent from the base.
- "Requirements: No behaviour change", "Changelog: No user-facing change": zero such files in the diff (2).
- "just check ... 15 steps ... 6045 / 6041 / 4; first run one unrelated failure that passes alone": 4.
- "Review: approved at f2884bf": `log CR-563` has `r2 inspector approved at 3a507724...` and
  `r2 approved at 3a507724, committed as f2884bf`.
- "CI green at f2884bf ... after one re-run ... already failed the same way without this change": 3.
- "`just preflight` passed at f2884bf on Windows (static and security stages)": 4.
- Known gaps: remaining `finally` blocks (2), no real-window deliberate failure (answer 4), probe not run by CI (3).
  No `UNVERIFIED` claim exists.
- Commits: `test:` and `docs:`, no scope, `Assisted-by` trailer; no merge commit (4).

## Not covered

No real-window run with a deliberately failing assertion (answer 4: not required). The rewritten cleanup of the
performance probe was compiled, not run. No background task was started.

VERIFIED

## 6. Description pass on the re-posted body (f2884bf1)

Description only; no gate or suite rerun. Sections 0 to 5 are unchanged, and section 5's other claims are
`carried from f2884bf: same head, same text`.

`gh pr view 637 --json title,body,headRefOid`

    headRefOid f2884bf111a773c284b0af350ab92b21ea267ce1
    title: test: keep a test's first error when its cleanup also fails

What changed: `gh api graphql ... pullRequest(number:637){ userContentEdits }`. Compared with the body of
2026-12-08T00:50:12Z (the one section 5 judged), the body of 00:54:06Z (the current one) differs in one bullet of
"Changes" only:

    - The restricted-workspace acceptance test and the manual performance probe ignored a failed
      cleanup at the end of a scenario, even after a passing one. These cleanups now use the helper, so
      such a failure fails the run.

The bullet against `git diff origin/main...HEAD` of the two files: TRUE.

- Base, restricted test: `await setEditMode(page, false).catch(... console.log ...)` in the `finally`; head: `setEditMode(page, false)`
  is the cleanup of `withCleanup` (line 52), no catch.
- Base, probe: `setEditMode(...).then(undefined, () => undefined)` and `themeSetting.update(...).then(undefined, () => undefined)` in the
  end `finally`; head: both are steps of the nested `withCleanup` (lines 253-265), no handler. `run.ts` 236 returns the
  scenario's promise to the runner.
- `git grep -n -E "finally|withCleanup|catch|then\(undefined" HEAD -- <the two files>`: the probe's CPU-throttle reset (186-188)
  still ignores its errors. It is inside the scenario, not at its end, so the narrowed bullet no longer covers it
  (section 2's observation is answered). "Impacts" keeps its shorter sentence, read with this bullet.

Rest of the description: sections render as before, no image, no `STALE` mark, no change request number or role as
doer. `gh pr checks 637`: every non-skipped check passes. `log CR-563` has the approved round 2 note and
`committed as f2884bf`.

VERIFIED
