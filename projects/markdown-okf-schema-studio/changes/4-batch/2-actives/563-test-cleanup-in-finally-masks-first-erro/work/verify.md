# CR-563 verification, pass on the rewritten PR description

Head: 250aae9d60fb4bc4ba01a037979eec66deecabf7

PR 637 (draft), base `chantier/batch-12/cr-562-...` dc5db8eed702b5f767966bb451b13c5ff5bd6c92. Previous judgment: NOT
VERIFIED at this same head, on the description's Test plan alone. No code changed since. Move still under judgment:
f2884bf1..250aae9d, base 0577cefc to dc5db8ee, kind conflict. Commands run from the worktree.

"carried from 250aae9: same head" = judged by the previous pass at this head and base, not run again.

## 0. Head and move (250aae9d, run again)

`git rev-parse HEAD`; `git status --porcelain | wc -l`; `git ls-remote origin <the two branches> main`

    250aae9d60fb4bc4ba01a037979eec66deecabf7
    0
    dc5db8ee...  refs/heads/chantier/batch-12/cr-562-...
    250aae9d...  refs/heads/chantier/batch-12/cr-563-...
    0577cefc...  refs/heads/main

`git diff --stat f2884bf1 HEAD`: one file, `test/integration/realInput/qa210Replays.ts`.
`git diff --stat dc5db8ee HEAD`: 8 files, 199 insertions, 30 deletions. `git merge-base --is-ancestor f2884bf1 HEAD`: exit 1.

`git range-diff 0577cefc..f2884bf1 dc5db8ee..250aae9d` (carried from 250aae9: same head)

    1:  3a507724 ! 1:  e4d3acd9 test: keep a test's first error when its cleanup also fails
    2:  f2884bf1 = 2:  250aae9d docs: give the test cleanup rule its own paragraph

## 1. The helper keeps the first error (spec 5.1, I3, answers 1, 3, 4)

`just check` at 250aae9d (run by this pass, Windows; log `verifier/just-check-250aae9.log`, unit log
`out/reports/check/unit.log` of the worktree)

    ✔ a failing body keeps its error when the cleanup fails too, and the cleanup's error is logged
    ✔ a plain try/finally reports the cleanup's error in place of the first one
    tests 6045, pass 6041, fail 0, skipped 4
    check: passed

`git cat-file -e dc5db8ee:test/shared/finallyCleanup.ts` -> exit 128 (the base has no helper).

Not vacuous (carried from 250aae9: same head): the compiled unit test against a plain `try`/`finally` helper,
`node --test --test-reporter=tap verifier/mutant/build/finallyCleanup.test.js`

    not ok 3, not ok 6, not ok 7
    # pass 4
    # fail 3

Scenario failing on purpose (carried from 250aae9: same head),
`STUDIO_ROOT=<worktree> node --test verifier/failing-scenario.test.js`

    cleanup "leave edit mode" failed after an earlier error: Error: VERIFIER: timed out waiting for edit mode off ...
    ✖ with withCleanup ...        AssertionError [ERR_ASSERTION]: VERIFIER: the scenario's own assertion
    ✖ with a plain try/finally ... Error: VERIFIER: timed out waiting for edit mode off
    ✔ the thrown object is the body's own, the cleanup ran once
    ✔ nested cleanup: every step runs, the first failing step's error is thrown after a passing body

## 2. Chosen sites (answer 2, spec 5.2, spec 4) (250aae9d, run again)

`git grep -n -E "finally \{|withCleanup\(|then\(undefined" HEAD -- <the five files>`

    trust-security.restricted.acceptance.ts: 52 withCleanup; 78 finally
    performanceProbe.ts: 124, 253, 256 withCleanup; 186 finally
    radioChoice.test.ts: 197, 321 withCleanup; 180, 203, 237, 381 finally
    qa210Replays.ts: 592, 599 withCleanup; no finally
    wideTableTab.ts: 174 withCleanup; no finally

No `then(undefined` is left. The remaining `finally` blocks await no page action: carried from f2884bf: same blobs.
`git diff dc5db8ee HEAD -- CONTRIBUTING.md test/shared test/integration`, read whole: the sites keep their steps and
order; the rule paragraph is in `CONTRIBUTING.md`; the two former swallowing cleanups now go through the helper.
`git diff --name-only dc5db8ee...HEAD -- src requirements CHANGELOG.md skills | wc -l` -> 0.

Carried from 250aae9 (same head): no `@tests_req`/`@implements_req`/`@accepts_req` line and no `assert.` line changed
(`git diff ... | grep -c` -> 0 and 0), no merge commit (`git log --merges` -> 0), longest changed file 636 lines.

## 3. The toolbar replay in a real window (spec 6.4)

carried from 250aae9: same head.
`env STUDIO_REAL_INPUT_SCENARIO=qa210-replays fnm exec -- npm run test:integration -- --trusted-only` (Windows; log
`verifier/qa210-replays-250aae9-run2.log`, excerpt `verifier/evidence/qa210-replays-250aae9.txt`, read again)

    passed: real-input/qa210-replays (44308 ms)
    Exit code:   0
    no `cleanup "` line in the log

## 4. The other real-window sites (spec 6.4)

carried from f2884bf: the radio choice test, wide table Tab, restricted-workspace acceptance test, the helper and
`src/` are the same blobs (section 0). `gh run view 47952430995 --attempt 1|2`

    attempt 1: failure, headSha f2884bf1, failed: viewer-graph, acceptance (trust-security), report, checks
    attempt 2: success, headSha f2884bf1 (integration 1-3, acceptance, stress 1-2, perf, viewer-graph)

No heavy run exists at 250aae9d (`gh run list --branch <branch>`, run again: at this head only the pull_request run
47960334798). No Linux real-window run of this head.

## 5. Pull request checks and local gates

`gh pr checks 637` (250aae9d, run again, exit 0): static, static-windows, security, checks, report, viewer-graph,
visual 1-4, visual-scope pass; heavy jobs skipping.

`just check` (250aae9d, run by this pass, Windows, exit 0, worktree clean afterwards): 15 steps `passed` in the
summary, `check: total wall time 315.2 s`, `check: passed`.

CI stages on the same tree (250aae9d). `git rev-parse "HEAD^{tree}"` -> f3ff3da0, the tree of the merge commit
f276a422 the run checked out (that equality carried from 250aae9: same head). Job logs, read again:

    check-no-merge-commits: passed (3 commits since origin/main, no merge commit)
    check: passed
    ci-static: passed
    security-scan: passed for commit f276a422... (blocking findings 0, failures 0)
    ci-security: passed

These are the stages `just preflight` runs on Windows (justfile, `preflight`: `ci-static`, `ci-security`, then it
stops on Windows). No long gate is declared in chantier.yaml (`handoff CR-563`), so there is no gate log. `just
preflight` itself was not run at 250aae9d.

## 6. The posted PR description (250aae9d): holds

`gh pr view 637 --json title,body,headRefOid,baseRefName,isDraft`

    headRefOid 250aae9d..., isDraft true, base the CR-562 branch
    title: test: keep a test's first error when its cleanup also fails

`gh pr view 637 --json body --jq .body | diff -B - work/pr-body.md` (CR ignored): `posted body equals pr-body.md`.
`gh api repos/<repo>/pulls/637` with the HTML accept header: all sections, the code block, the table, the lists and
the nine task items render; no image; no internal id or role as doer.

- Summary, Deliverables, Changes, Impacts, Autonomous decisions: match the diff (sections 1 and 2) and `02-answers.md`.
- Known gaps: three bullets, true of the head (section 2: remaining `finally` blocks; no real-window run with a
  failing assertion; the probe is manual, carried from 250aae9). No `UNVERIFIED` claim and no uncaptured pair in
  `verifier/evidence/before-after.md` that would need another bullet.
- New or changed tests / Requirements / Changelog: sections 1 and 2.
- `just check` passed at 250aae9, Windows, 15 steps: now proven (section 5).
- Review approved at 250aae9: `log CR-563`, `move f2884bf..250aae9 (conflict) inspector approved at 250aae9d...`.
- PR checks green at 250aae9 after one re-run of viewer-graph: section 5;
  `gh run view 47960334798 --attempt 1` -> failed: viewer-graph, checks; job log
  `verifier/viewer-graph-147120759849.log`: `page.goto: Timeout 30000ms exceeded.` in the README picture table guard.
- Toolbar replay passed in a real window at 250aae9, Windows: section 3.
- Full run at f2884bf, not repeated: section 4. It names f2884bf, which is not in the head's history (`ship` lists
  that line in `off:`). Accepted: the line claims nothing at the head, says it was not repeated and states what it
  still covers ("the other files of this change are unchanged since", section 0).
- The two failures of that run: `work/ci-47952430995.log` holds `page.goto: Timeout 30000ms exceeded.` (viewer-graph)
  and `STEP failed: trust-001-s1-restricted-edit ...: the file does not hold the edit`.
  "Already failed the same way without this change": `gh run view --job 146269424145 --log-failed` (head 0210e91d,
  another branch) -> `STEP failed: trust-001-s1-restricted-edit (3230 ms): the file does not hold the edit`. The
  cause (read before the save finished): `work/debugger/diagnosis.md`; the line says "can".
- `just preflight` not run locally at 250aae9, box unchecked; static and security stages passed in CI: section 5.

## Observation, not failing

The rendered HTML puts the note "This change was then stacked ... head is now 250aae9." inside the "Changelog" task
item: `pr-body.md` has no blank line before it. The text and its line breaks show and nothing is lost or made false.
A blank line, or the note moved above the list, would tidy it at the next body edit.

## Not covered

No real-window run with a deliberately failing assertion (answer 4: not required). The performance probe was
compiled, not run. No background task was started by this pass.

VERIFIED
