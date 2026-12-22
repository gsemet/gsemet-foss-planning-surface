# Verify CR-659 (delta pass at 317a39d, after round 1 VERIFIED at 976dd90)
Result: VERIFIED. The delta is the rebase onto CR-655 plus one blank line in requirements/tiers/log.md.
Head: 317a39d7128ea8387206c4fd2f1b2c5291fbdebd
open: none
Wording: 0 (PR description not judged in this pass)

## Delta at 317a39d
- Rebase patch identical: `git diff 90b7ca9 976dd90 -- scripts .github test justfile` vs `git diff ac5b8bd 317a39d -- scripts .github test justfile` (index lines removed): `diff` prints IDENTICAL, 864 lines each. `git diff 976dd90 317a39d -- scripts .github test` lists only CR-655 files (fastMystToHtml, commentEscape*, mystCommentEscape, and test_workflows.py's commentEscapeInChromium names): nothing of the CR's own behaviour changed.
- range-diff: patch 1 (ci: comment on the issues...) differs only in the log.md context (CR-655 entry above it); new patch 2 `docs: keep the requirements log valid after a rebase`.
- `uv run --no-sync python scripts/requirements_log.py --check requirements/tiers/log.md`: `requirements-log: passed`.
- `just requirements-lint`: exit 0, `use case diagrams: 108 StRS checked, all parse`.
- `pytest test/build/test_release_comments.py test/build/test_release_comment_job.py test/build/test_workflows.py -q`: `174 passed in 13.02s`.
- `gh pr checks 771` at 317a39d: static, static-windows, security, embed, viewer-graph, visual 1-4, visual-scope, checks, report pass; the heavy jobs skipping (draft PR, as designed).
- Claims 1 to end below: carried from 976dd90: the CR's patch is identical.


## Claim 1: new tests pass at 976dd908 (the CR adds them: the "way out" of the normal pass)
Command: `uv run --no-sync python -m pytest test/build/test_release_comments.py test/build/test_release_comment_job.py test/build/test_workflows.py test/build/test_guideline_isolation.py -q` in the worktree at 976dd908.
Output: `183 passed in 34.40s`. Also `test/build/test_release_copilot_plugin_job.py`: `2 passed in 0.16s` (it was changed: jobs == {package, comment-issues}).
`justfile` `release-tests` now lists test_release_comments.py and test_release_comment_job.py (git diff HEAD~1 -- justfile).
Deviation: the spec put the job checks in `test_workflows.py`; they are in the new `test_release_comment_job.py` (5 tests: needs package / no condition, no environment, only issues:write + package/default permissions unchanged, checkout fetch-depth 0 + persist-credentials false, script run with tag and no --dry-run). `test_workflows.py` only extends `test_release_checkout_does_not_persist_credentials` to every job. Same coverage, same recipe: accepted.
10 failures of test_copilot_plugin_publish.py: at 976dd908 `10 failed, 12 passed in 237.52s`; on clean main (clone, branch main, e4516b2a) `10 failed, 12 passed in 115.79s`. Same 10 (shim, environment): not the CR's.
`@implements_req SwRS-MDOKFSTUDIO-DELIV-047` x4 in the script, `@tests_req ...#S1`/`#S6` in the tests.

## Claim 2: three dry runs, equal to the recorded evidence, read-only
Commands (worktree, 976dd908, origin/main = e4516b2a, package.json 1.18.0): `uv run --no-sync python scripts/release_comments.py <tag> --dry-run`, tags v1.18.0, v1.17.0, v1.16.0. Exit 0 each, stderr empty. Outputs in `work/verifier/evidence/dry-<tag>.out`; `diff` against `evidence/dry-run-<tag>.md` (below its first line): identical for all three.
- v1.18.0: range v1.17.0..v1.18.0 (93 commits), 39 PRs read, issue #605 would be commented, skipped 0.
- v1.17.0: "v1.17.0 is not the current version (v1.18.0 on origin/main): nothing was posted.", 29 PRs, #413 would be commented.
- v1.16.0: same Q13 line, 39 PRs, #636 would be commented.
Real comments (gh issue view, read only): #413 closed 2026-12-12, 0 comments; #636 closed 2026-12-09, 0 comments; #605 closed 2026-12-18, 2 comments (prototype branch note, "specified and queued"), none a "Released in". So no skip is expected for any: the reports match.
Closing links (gh pr view --json closingIssuesReferences): PR #689 -> #413, PR #652 -> #636, PR #742 -> #605, all MERGED, all same repo.
Judgement on the spec's "empty v1.18.0": the spec is out of date, the script is right. PR #742 ("Fixes #605") merged 2026-12-18T18:07Z, inside v1.17.0..v1.18.0 (tag v1.18.0 published 2026-12-19). The empty line "No issue was closed by this release." is covered by test_release_comments.py (`test_a_release_that_closes_no_issue_says_so`, `..._no_pull_request_says_so`, passing in claim 1). Nothing was posted: dry-run code path only GETs; the only write is `gh api --method POST` in `post_comments`, skipped when `dry_run` (script lines 301, 348, 361).

## Claim 3: requirements
`just requirements-lint` at 976dd908: `739 requirements, 0 errors, 43 warnings` (none mentions DELIV-047 or DELIV-002; one pre-existing EDIT-140 title-length shown), exit 0, `use case diagrams: 108 StRS checked, all parse`.
`just requirements-ids-check`: `check-requirement-ids: passed (2 ids added, 103 refs compared)`.
SwRS-MDOKFSTUDIO-DELIV-047 (scope delivery, derives from StRS-...-DELIV-002, scenarios S1-S6 as the spec lists), StRS-002 `derived_by` updated, delivery index updated, dated entry in requirements/tiers/log.md (2026-12-22).

## Claim 4: release.yml diff (git diff HEAD~1 -- .github/workflows/release.yml: 26 lines added, none removed)
- new job `comment-issues`: `needs: package`; no `environment:` key; `permissions: contents: read, pull-requests: read, issues: write`; `grep -n "issues:"` finds only line 134, in this job.
- `package` job and top-level `permissions: contents: read` and `concurrency` untouched (not in the diff).
- checkout: pinned SHA with tag comment (`# v7.0.1`), `fetch-depth: 0`, `persist-credentials: false`; `astral-sh/setup-uv@36300bab... # v10.4.2`; env `RELEASE_TAG: ${{ inputs.tag || github.ref_name }}`, `GH_TOKEN: ${{ github.token }}`; run `uv run --no-project python scripts/release_comments.py "$RELEASE_TAG"` (no --dry-run, no `if:`).
- Note (not a fault): `--no-project` in CI where the spec's local command uses `--no-sync`; the script imports nothing, per the job comment.
CI at 976dd908 (gh pr checks 771): static, static-windows, security, embed, viewer-graph, visual 1-4, visual-scope, report, checks all pass; the rest skipped. PR draft, base the CR-658 branch, head = 976dd908.

## Claim 5: guideline edits match the specification (git diff HEAD~1 -- .agents CONTRIBUTING.md AGENTS.md)
- release-process step 8: list copied from the `comment-issues` run summary (commented, skipped, failed, or "No issue was closed by this release."), no longer by hand. Step 9 rewritten: workflow posts fixed text approved once, no list or approval, reads summary and one comment, failed posts by hand with the same text and marker, unreadable list -> script by hand, --dry-run first, dry run is the way to check before release, only current version posts, recovery dispatch posts itself, by hand only if publication finished outside the workflow. Step 6 gains a mention of the job.
- pull-request.guidelines "GitHub issues": the one exception stated, `comment-issues` job of `release.yml`.
- CONTRIBUTING "Recovery and Release Notes": the three bullets (re-run or recovery dispatch also runs comment-issues; by hand with --dry-run after an outside publication; older tag posts nothing).
- change-requests-lifecycle "Planning a release": workflow posts, text approved once; only the Chief of Staff posts any other text. It keeps its role name (allowed there). The other three name no process role (test_guideline_isolation passes, claim 1).
- AGENTS.md: unchanged (no new just target).
Cosmetic, not a fault: release-process.guidelines.md step 6 line is longer than the file's wrap, and the "(the tag must exist). Only the" line break in step 9 is short.

## Non-dry-run path
Checked only through tests (recorded gh answers): `test_a_failed_post_is_a_warning_and_the_other_issues_are_commented`, `test_a_second_run_posts_nothing`, `test_a_list_that_cannot_be_read_posts_nothing_and_stays_green`, `test_a_tag_that_is_not_the_current_version_posts_nothing`, `test_the_report_goes_to_the_step_summary_and_to_standard_output`: all in the 183 passed. No real post made; no background task started (the slow pytest run was a host background task and completed; nothing left running).
Not proven here (out of this CR, evidence 6): the real token, permissions and posting at the next release.
