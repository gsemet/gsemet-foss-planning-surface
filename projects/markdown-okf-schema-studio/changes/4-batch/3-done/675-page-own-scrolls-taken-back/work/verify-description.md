# CR-675 description pass 2, PR 792

Result: VERIFIED
Head: 6cb2f6251e48afe9460bb1ae00270937e1431b5f
open: none (1 wording note, no effect on the verdict)

Scope: the two items failed by pass 1, both in the Local gates box of the Test plan, as posted
(`gh pr view 792 --json body,title,headRefOid,isDraft`): head unmoved, draft, body equal to `work/scratch/pr-body.checked-2.md`
(one trailing empty line apart). `git diff --no-index pr-body.checked-1.md pr-body.md` changes that box only.
SHA of every claim below: 6cb2f625. Logs are under `work/`.

## Claim 1: number of failed tests and files (holds)

`gates/preflight-6cb2f62.log`, first line the full head SHA: `tests 8252, pass 8182, fail 3, todo 1`; the three failures are in
`highlight.test.js`, `browserRenderWorker.test.js` and `webStudio.test.js` (the fourth `test at`, `placementCheckCost`, is the todo).
`verifier/evidence/failed-files-alone-6cb2f62.log`: `tests 39, pass 39, fail 0, skipped 0`.
Posted: "failed on 3 tests", "The three test files pass alone". Agrees.

The rest of the box: same log, `gitleaks_scan: gitleaks is missing in .../.venv/` and `FAILURE gitleaks (unpacked VSIX)`;
`gates/security-scan-6cb2f62.log`: `security-scan: passed for commit 6cb2f625... (blocking findings 0, failures 0)`.

## Claim 2: earlier local `just check` runs (holds)

Grep of the failed steps and tests in `gates/just-check-run1.log`, `-run2`, `-run3`, `driver-check-952bf378.log`,
`driver-check2-fa84c0c3.log`, `driver-check-r3.log`:

- timing or load tests: run2 (autosave then final save), run3 (render abort), check2 (rename renders again), r3 (highlight);
- faults since fixed: run1 (`check-markers`, the script list of `test_workflows.py`), 952bf378 (requirements log);
- run1 also had `test_copilot_plugin_publish.py` fail on "Cannot open shim file for read", a local Node shim, avoided with
  `fnm exec` (`r1.md`, "Gates").

Posted: "also failed, on other timing or load tests or on faults since fixed". Agrees as a summary; see the wording note.

## Unchanged

- "CI green": `gh pr checks 792`: all pass or skipping; `gh run view 51454953759`: completed, success, headSha 6cb2f625.
- Every other part of the body: unchanged since pass 1, where it held, at the same head.

Wording: Test plan: "Earlier local `just check` runs also failed, on other timing or load tests or on faults since fixed." -> "Earlier local `just check` runs also failed, on timing or load tests, on faults since fixed, or on a local Node shim."
