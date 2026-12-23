# CR-670 verification

Result: VERIFIED
Head: 420e6429c27e693f9b5c5461247528afae19f304
open: none
Delta pass after the rebase 442adef..420e642 (claim 0). Claims 1 to 8 are carried from 442adef.
CI at 420e642 at the end of this pass: `visual-2` and `visual-4` still pending; the other pull request jobs that run pass.
Not judged in this pass: the PR description.

## 0. The rebase changed nothing of the change (judged 420e642)

Run in the worktree at `420e642`, tree clean before and after; base `7ac71c07` = `origin/main`, contained in the head, no merge commit. No full check, unit suite or browser test run, nothing pushed (timing measurements of another change were in progress).

- `diff` of `git diff ea6babe 442adef` and `git diff 7ac71c07 420e642`, `index` and `@@` lines normalised: one hunk differs, the context lines above the CR's entry in `requirements/tiers/log.md` (the end of the CR-672 entry in place of the date heading). Every added and removed line of the 22 files is the same (857+, 96- both times). `git diff --stat 442adef 420e642` lists only main's own two files (`log.md`, `SwRS-MDOKFSTUDIO-DIAG-008.md`, 13+, 1-).
- Log form (`requirements/guidelines/project.guidelines.md`, lines 28-29): one `## 2026-12-23` heading, newest first; under it both `###` entries, main's (DIAG-008) then the CR's (DELIV-048, DELIV-019), each separated by a blank line; `git diff 7ac71c07 420e642` of the log is 8 added lines only, the restored blank line included.
- `uv run --no-sync --group requirements python scripts/requirements_log.py --check requirements/tiers/log.md`: `requirements-log: passed`, exit 0.
- `uv run --no-sync --group requirements python scripts/check_requirement_ids.py origin/main`: `check-requirement-ids: passed (1 ids added, 15 refs compared)`, exit 0.
- Forge: `gh pr checks 789`, run 51429358587 (headSha `420e6429`, in progress): embed, security, static-windows, viewer-graph, visual, visual-scope pass; static, visual-2, visual-3, visual-4 pending; real VS Code jobs skipped. Read again after the verdict: static and visual-3 pass too, visual-2 and visual-4 pending. `mergeable: MERGEABLE`, draft.
- Gates: no long gate in the project's rules (`handoff CR-670`); the only `just check` note is at `442adef`.

# Claims of the pass at 442adef

"The head" below means `442adef`. The `Wording:` lines were that pass's, before the description was posted and its description pass recorded VERIFIED at 442adef; the hung run of the last section was seen then and not looked for again.

All commands ran in `<worktree>` (batch-16-CR-670) at `442adef`, tree clean before and after. Base: `origin/main` = `ea6babe6`, contained in the head.
Gate cited: `work/scratch/check-final3.log`, first line `check: format passed (1.2 s)` (the log records no SHA; see claim 7). Forge: `gh pr checks 789` at `442adef` (run 51408114517, headSha checked): checks, embed, report, security, static, static-windows, viewer-graph, visual-scope, visual, visual-2, visual-3, visual-4 pass; real VS Code jobs skipped.
No image was captured, and none was in scope to look at.

## 1. Plugin publish tests with either node (carried from 442adef: the rebase changes no line of the change, claim 0)

`uv run ... python -m pytest test/build/test_copilot_plugin_publish.py -q`

- scoop shim first (`shutil.which('node')` = `<home>\scoop\shims\node.EXE`): `22 passed in 203.50s`
- `fnm exec --using=24 --` (first node = `...\node-versions\v24.24.0\installation\node.EXE`): `22 passed in 88.74s`
- Control, `origin/main`'s test file with the shim first, in a throwaway clone: `10 failed, 12 passed`, `Cannot open shim file for read.`

## 2. CFM test (carried from 442adef: the rebase changes no line of the change, claim 0)

`out/embed/host/` missing (checked), Chromium installed, after `npm run compile`. `node scripts/node-test.mjs unit out/test/site/cfmSpec.browser.test.js`, `DEBUG=pw:browser`.

- `STUDIO_REQUIRE_CHROMIUM` unset: exit 0 in 5 s; `tests 4, pass 0, fail 0, skipped 4`, each `# the web host bundle is missing in <worktree>\out\embed\host (run `npm run bundle` then `npm run bundle:web-host`)`; no browser launched.
- `=1`: exit 1 in 6 s; `fail 4`, each `Error: out/embed/host/ is not built: run `npm run bundle` and `npm run bundle:web-host``. 5 browsers launched (pids 5624, 45656, 43908, 48756, 44260); afterwards all gone, no child of them alive.
- Built: job `viewer-graph` at the head, artifact `reports-viewer-graph-attempt-1`: the 4 `cfmSpec.browser.test.js` cases are present; suite `tests 57, pass 57, fail 0, skipped 0`.

## 3. A hung test is stopped and named (carried from 442adef: the rebase changes no line of the change, claim 0)

a. Head runner: `node scripts/node-test.mjs unit out/test/build/testFileLimit.test.js`: exit 0, 44 s, `pass 2, fail 0`.

b. The same compiled test against `origin/main`'s `scripts/node-test.mjs` (copy under scratch): exit 1, 258 s, `pass 0, fail 2`, both `'no end' !== 1`.

c. By hand, real Chromium: `STUDIO_TEST_FILE_LIMIT_MS=45000`, the head runner, three files (never-ending test with a Chromium open; failing test leaving one open; a passing one). Exit 1 after 49 s:

```
node-test: hung-with-chromium.test.mjs is still running after the limit of 45 s for a test file: stopping it and every process it started (running test: never ends with a Chromium open)
node-test: left-open-chromium.test.mjs is still running after the limit of 45 s for a test file: stopping it and every process it started
✔ adds two numbers
node-test: FAILED, stopped at the limit of 45 s: hung-with-chromium.test.mjs, left-open-chromium.test.mjs
```

Each hung file held `node.exe` + 4 `chrome-headless-shell.exe`: 10 pids recorded while open, 0 alive afterwards, 0 children of them, no `node-test-watch-*` folder left in TEMP.

d. CI, Linux and Windows: the runs' artifacts `reports-static-attempt-1` and `reports-static-windows-attempt-1` hold `unit/tests-unit.xml` and `check/unit.log`. Both show, on each system:

```
✔ a test file over its time limit is stopped with its processes and named, the others run to their end (Linux 21.5 s, Windows 22.8 s)
✔ when the processes cannot be listed, the file over its time limit is still stopped and named (21.2 s, 21.7 s)
ℹ tests 8028  ℹ pass 7604  ℹ fail 0  ℹ cancelled 0
```

So the Linux stop of the tree is verified (child and grandchild detached, none left). No real Chromium on Linux: neither claimed by the specification nor shown.

Limit: `FILE_LIMIT_MS = 30 * 60_000` (1800 s). That no sound file is stopped with the bundle built rests on `work/coder/r1.md` (955 s run, no file stopped, slowest 926 s, measured before the commit): judged on the record, not rerun; consistent with the 852 to 994 s the specification gives, all under 1800 s. The round 2 changes do not touch the limit.

## 4. `just changelog-refs` on the real CHANGELOG.md and GitHub (carried from 442adef: the rebase changes no line of the change, claim 0)

In a throwaway clone under scratch, detached at `442adef`, `origin` = GitHub, removed afterwards (a clone, not a worktree, so that the second run's commit touches nothing of the project). Outputs: `verifier/evidence/changelog-refs-run1.txt`, `changelog-refs.diff`, `changelog-refs-run2.txt`, `changelog-refs-no-github.txt`.

- Run 1: exit 0, `12 line(s) updated`, a title printed for each of the 12 lines; diff 12 insertions, 12 deletions.
- Counted on the result: 12 lines, each exactly 1 `commit <sha>` and 1 `PR #<n>`.
- PR #758 line: `(commit 45380b62, PR #758).`, named once. CR-663 line: `(commit 1a2297ed, CR-663 ..., PR #781)`; the commit is the later rewording's, the known blame limit of the specification.
- The grip-drag line had no group and got `(commit 69a3126a, PR #760)` from GitHub.
- Run 2 after committing there: exit 0, `No line to update`, `git status` clean.
- GitHub refusing (`GH_TOKEN` invalid): exit 1, `GitHub did not give pulls/786: gh: Bad credentials (HTTP 401)`, file unchanged.
- `test/build/test_changelog_refs.py`: head `18 passed`; against `origin/main`'s script `7 failed, 11 passed` (the 7 new ones).

## 5. The gate reads the same everywhere (carried from 442adef: the rebase changes no line of the change, claim 0)

`git grep -n preflight -- AGENTS.md CONTRIBUTING.md .agents` and `git grep -n "PR #" -- .agents CONTRIBUTING.md`, plus the diff of those files.

- The rule and its version-PR exception are in constitution section 4, `AGENTS.md` "Completion gate", the lifecycle guideline, `ci.guidelines.md` rule 7, `CONTRIBUTING.md` (checks before a PR, "How to Release" step 4) and `release-process.guidelines.md` step 5. No other hit requires `just preflight` with green PR CI.
- `PR #`: the only instruction says it "is added by the release, not by the author"; the other hits are examples, and an unrelated QA charter line. Nothing asks the author for it.

## 6. Requirements log test (carried from 442adef: the rebase changes no line of the change, claim 0)

`git rev-parse origin/main:test/build/test_requirements_log.py HEAD:...` = `2d133e23` twice; `scripts/requirements_log.py` unchanged too. `pytest test/build/test_requirements_log.py test/build/test_guideline_isolation.py`: `18 passed`. `requirements_log.py` on a copy of `log.md`: `requirements-log: unchanged`.

## 7. `just check` at the head, and processes (carried from 442adef: the rebase changes no line of the change, claim 0)

- `check-final3.log`: 18 steps passed, `unit` 898.0 s, `total wall time 919.3 s`, `check: passed`, `exit=0`. Written 19:33; HEAD has been `442adef` since 18:43:14 (`git reflog`) and the tree is clean, so it ran on the head.
- The two red runs ended (no hang), one failure each in `unit` (8229 tests, 8161 pass): `a long hostile line is checked in linear time` (`took 1148 ms`), then `a final save with a real change in a CR LF file ...` (patch count 0 instead of 1 after 4486 ms). Neither file is in the diff. Run alone at the head: `tests 34, pass 34, fail 0` (59 ms and 87 ms). The PR body's account holds.
- The fnm whole check (1044 s) and the scoop one (840 s) are the coder's, before the commit, as the PR body says; at the head only the targeted fnm run of claim 1 is mine.
- Processes naming `batch-16-CR-670` (command line or program path) at 20:1x, my shell excluded: 0.

## 8. PR body draft (`work/pr-body.md`), requirements (carried from 442adef: the rebase changes no line of the change, claim 0)

Timings 919 s, 840 s, 1044 s, 926 s match the logs and records. Known gaps match `SwRS-MDOKFSTUDIO-DELIV-048`'s known issues (the third one is not listed). DELIV-048 is new, DELIV-019 updated, markers in code and tests, log entry dated; no `CHANGELOG.md` line. `requirements-lint` and the id check are in the green `static` job.

Wording: Deliverables: "Each line gains its commit item only, for example `(PR #758).` becomes `(commit 45380b62, PR #758).`;" -> "Each line gains its commit item, for example `(PR #758).` becomes `(commit 45380b62, PR #758).`; the one line that named no pull request (dragging a comment grip) also gains `PR #760`;"
Wording: Known gaps: "**UNVERIFIED:** the stop of the process tree on Linux, until CI has run." -> ""
Wording: Known gaps: "Both are written as known issues in the requirement." -> "Outside Windows, when `ps` cannot run, only the file's own process is stopped. All three are written as known issues in the requirement."
Wording: Autonomous decisions: "where no file was stopped." -> "measured before the commit (`ea6babe` plus the change), where no file was stopped."
Wording: Test plan: "- [ ] CI green" -> "- [x] CI green at `442adef`"

## Outside this change: a hung run is alive on this machine

At 20:15, a `just unit` tree started at 19:10:15: root `sh.exe` PID 1416 (`sh -cu "fnm exec -- npm.cmd ... run test:unit"`, its parent gone), runner `node.exe` 42364, test process 33992, file process 30732 running `out\test\site\cfmSpec.browser.test.js` with `chrome-headless-shell.exe` under the tree. Its runner passes no `--import ...node-test-watch.mjs`, which this head's runner always adds for `unit`: it is a run of code without this change, not of this worktree. It is the very hang this CR fixes. I did not start it and did not stop it.
