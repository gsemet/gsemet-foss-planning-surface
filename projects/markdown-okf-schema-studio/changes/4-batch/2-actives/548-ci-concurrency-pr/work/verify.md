# Verify CR-548 "Cancel superseded pull request CI runs"

Head: 20970597ef26af7adfb12cc44e96dd2254f8dd1d

Worktree clean at that head (`git status --short` empty); two commits on origin/main: 4ac6ce79, 20970597.

## C1 ci.yml block is the spec's section 1 (judged at 20970597)
`git diff origin/main...HEAD -- .github` shows only: 7 added lines in `ci.yml` between `permissions:` and `jobs:` (comment + `concurrency:` with
`group: ci-${{ github.event_name == 'pull_request' && format('pr-{0}', github.event.pull_request.number) || format('run-{0}', github.run_id) }}` and
`cancel-in-progress: ${{ github.event_name == 'pull_request' }}`), identical to the spec. No `if:` line in the diff. `git diff --name-only` shows no pages.yml or release.yml.
`grep -n concurrency -r .github/workflows`: only `ci.yml:63` and `release.yml:25` (unchanged). No job-level concurrency, pages.yml has none.

## C2 event table evaluated (judged at 20970597)
`uv run --no-sync --group release pytest test/build/test_ci_concurrency.py test/build/test_workflows.py -q` -> `128 passed in 7.44s`.
Tests cover PR 42/43 (ci-pr-42, ci-pr-43, cancel true), push 100/101 (ci-run-100, ci-run-101, false), dispatch 200 (ci-run-200, false), same run id gives the same group (re-run row), and PR 42 with different run ids gives the same group (the known-limit row).
By hand from the YAML: `A && B || C` with A true gives `pr-<n>` (truthy), with A false gives `run-<run_id>`; so PR -> ci-pr-N cancel true; push/dispatch -> ci-run-ID, cancel false. Matches the table.
Before (base ci.yml): copies of test_ci_concurrency.py plus origin/main's ci.yml, pages.yml, release.yml in `work/verifier/evidence/base-copy/` (the worktree untouched), `pytest ... --rootdir=base-copy` -> `8 failed, 2 passed`: the 8 failures are the block test, the 5 per-event cases, the apart/alone test and the no-head-SHA test. The 2 passing ones (no job-level concurrency; pages none, release never cancels) hold on the base too: they are guards of what must stay true, not of the new block. `git show origin/main:.github/workflows/ci.yml` has no `concurrency`.
Note: the spec section 2 names `test/build/test_workflows.py` for the new tests; they are in the new `test/build/test_ci_concurrency.py`, added to the `release-tests` list of the `justfile` (diff shows it) and to CORE-076 `tested_in_files`. Same effect (run by `just check`); a placement deviation, not a gap. The CR's own test evaluator uses a small parser, not `eval`, as the commit 20970597 says (the security CI job is green).

## C3 requirements (judged at 20970597)
CORE-076 diff: scenario S13 added to the front matter and as a section with the 7-row table identical to the spec, the normative sentence "A new push to a pull request SHALL cancel the CI run of its older head; a push to `main`, a dispatch and their re-runs SHALL never be cancelled or queued by another CI run.", and the "Known limit" paragraph (re-run of a superseded head cancels the newest head's run; re-run the newest head). `requirements/tiers/log.md` has the `## 2026-12-06` entry "(CR-548)".
`uv run --no-sync --group requirements okfreq validate --check-links --project-root .` -> `exit=0`, `1256 requirements, 0 errors, 41 warnings`; none of the warnings names CORE-076 (broken-link warnings in other files, not the CR's).

## C4 other diffs (judged at 20970597)
`git diff --stat origin/main...HEAD`: ci.guidelines.md +4, ci.yml +7, how-we-test.md 1 line, justfile 1 line, log.md +9, CORE-076, test_ci_concurrency.py +172.
ci.guidelines.md: only the 4-line addition inside rule 13's first paragraph (cancellation, groups, known limit). how-we-test.md: only `checks` accepts that.` followed by `A newer push to the pull request cancels the run of its older head.` `git diff --name-only origin/main...HEAD | grep -E 'archive|\.agents/changes'` -> empty.

## C5 real cancellation on GitHub: UNVERIFIED
`gh run list --branch chantier/batch-12/cr-548-... --workflow ci.yml --json databaseId,headSha,status,conclusion,event`:
- 47677536055, head 4ac6ce79, pull_request, completed, conclusion failure (created 17:10:54Z, ended 17:20:15Z: the run had ended before the second head was pushed);
- 47679635873, head 20970597, pull_request, completed, success.
So the first run was not cancelled and no run shows `cancelled`: the real supersession was NOT exercised on this PR. The behaviour rests on the evaluated expression (C2) and GitHub's documented semantics; the spec's after-merge observation of pushes to main is also still open. The PR body's Test plan must not claim a cancelled run.
CI at the head: run 47679635873 completed success (checks, security, static, static-windows, visual, visual-2, viewer-graph, report pass; heavy jobs skipped on a PR by design), as reported in the brief; the run's conclusion is read from `gh run list` above.

## Not run
`$CHANTIER handoff` / long gate not run by me: no long gate is defined in the brief (`gate` needs a lease, none in chantier.yaml); the PR body's gate claim was not judged beyond the CI run above.

## Verdict
The change does what the spec says at this head; the only open point is C5, which cannot be captured now and is named UNVERIFIED (not required by the project's rules as a blocker: the spec lists it under "what only GitHub can prove" and the Driver may stage a superseding push).

VERIFIED
