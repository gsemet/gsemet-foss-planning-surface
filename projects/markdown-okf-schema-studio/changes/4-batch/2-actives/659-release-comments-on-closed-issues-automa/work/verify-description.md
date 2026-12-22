# Verify CR-659 PR description (pass description, round 2: failed items only)
Result: VERIFIED. Both failed items are fixed in the posted body and the four other Wording lines are applied.
Head: 976dd908b148460ef9ffae3f6674437d82c03e4b
Posted body: `gh pr view 771 --json body,title,headRefOid` at 976dd908 (the head is unchanged; the Driver edited the body only).
open: none

## Round 2 checks (judged at 976dd908)
- Blast radius, was "cannot fail the run": now "The job runs only after `package` succeeded; a failed post or an unreadable pull request or issue list keeps the run green; `git revert` removes it." True: `scripts/release_comments.py` `main` returns 0 on `Unreadable` (pull request or issue list) and `post_comments` turns a failed post into a warning; the exit-1 cases (`Refused`, unstable tag) are stated in Known gaps.
- Human decisions, was crediting Q9-Q14 to the owner: now only "The owner approved the fixed text of the comment once, for every release." True: `02-answers.md` marks only Q2 "(owner, with AskUserQuestion)".
- Autonomous decisions: now lists Q9 (no `v`), Q10 (green run when unreadable), Q11 (`needs: package`), Q12 (outside `release` environment), Q13 (current version only), Q14 (`comment-issues`), plus Q1, Q3, Q4, Q7 choices; each is "(Chief of Staff)" in `02-answers.md` and in `03-change-spec.md` "Decisions taken after the grill". True; no decision invented or dropped.
- Test plan: now "(the new ones and the plugin-job assertion fail on the previous code)", matching the round 1 base-tree run.
- Known gaps: new `--dry-run` line true (release-process guideline: "the tag must exist", `read_plan`/`commit_range` raise `Refused` when the tag is absent); "The rule that the run stays green covers only the pull request and issue lists." true (`Refused` returns 1 in `main`).
- Rendering, Internal references, no image, no STALE mark: unchanged from round 1 and still true. Diff (15 files, `git diff HEAD~1 --stat`) matches the Deliverables and Changes sections.
- Wording: 0 left.

# Earlier pass (round 1), kept for the record
Result (round 1): NOT VERIFIED. Two faults block: a claim the script contradicts, and decisions credited to the owner that the answers file gives to the Chief of Staff.
Head: 976dd908b148460ef9ffae3f6674437d82c03e4b
Posted body: `gh pr view 771 --json body,headRefOid` at 976dd908: identical to work/pr-body.md (only a trailing newline differs); PR draft, base the CR-658 branch.
open: Blast radius "cannot fail the run"; Human decisions Q9-Q14.
Wording: 6, in this file

## Failed 1: Blast radius: "cannot fail the run"
Posted: "The job runs only after `package` succeeded and cannot fail the run".
Proof against: scripts/release_comments.py `main` returns 1 on a tag that is not stable `vX.Y.Z` and on `Refused` (tag not in the clone, no previous stable tag, git range unreadable: `commit_range`); the PR's own first Known gap says "that run goes red". Checkout or setup-uv steps can fail too. Only a failed post and an unreadable PR/issue list keep the run green.
Fix: say what stays green (see Wording 1).

## Failed 2: Human decisions invented / Autonomous decisions dropped (audit rule 7)
Posted: "The fixed text, the version written without `v`, a green run when the list cannot be read, `needs: package` kept, the job outside the `release` environment, only the current version posting, and the job name `comment-issues` were decided by the owner."
02-answers.md: only Q2 (the fixed text) is "(owner, with AskUserQuestion)". Q9 (version without v), Q10 (green run when unreadable), Q11 (`needs: package`), Q12 (outside the environment), Q13 (current version only) and Q14 (job name) are each "(Chief of Staff)"; 03-change-spec.md, "Decisions taken after the grill": "Q9 to Q14 are the Chief of Staff's answers". Q1, Q3-Q8 (where it runs, how the issues are found, marker, permissions, run summary, failed posts, dry run) are also the Chief of Staff's and appear in no decisions section.
Fix: Human decisions keeps only the fixed text; Autonomous decisions gains the others (Wording 2, 3).

## Checked and true at 976dd908
- Posted Deliverables match the diff (git diff HEAD~1, 15 files): script behaviour (skips: other repository, open again, automatic or manual comment for this version; failed post and unreadable list exit 0; only `package.json` of `origin/main` posts, else dry run: script `decide`, `post_comments`, `main`); job `comment-issues` (`needs: package`, no `environment:`, `issues: write` only here, `package` and top-level permissions not in the diff); guidelines (release-process step 8/9, pull-request exception, CONTRIBUTING recovery, lifecycle); SwRS-MDOKFSTUDIO-DELIV-047 (verify.md claim 3).
- Dry-run bullets: v1.18.0 #605 via PR #742, v1.17.0 #413, v1.16.0 #636, "not the current version" line, no "Released in" comment on #413/#636: verify.md claim 2 (outputs in work/verifier/evidence, diff against evidence/dry-run-*.md identical, gh read-only checks).
- Known gaps: exit 1 on an unreadable git range: script `commit_range` (Refused -> return 1). 10 failures in test_copilot_plugin_publish.py also on clean main: verify.md claim 1 (10 failed both). UNVERIFIED real run: matches verify.md, spec Evidence 6. No other gap found left out (see Wording 5 for one deviation).
- Autonomous decisions: new tests in test_release_comment_job.py (coder r1: test_workflows.py at the 1500-line limit); `{package, comment-issues}` in test_release_copilot_plugin_job.py (diff). True.
- Test plan boxes: "Requirements" and "Local gates": verify.md claim 3 (`739 requirements, 0 errors`; ids check passed) and claim 1 (183 + 2 = 185 passed), driver notes "before first push at 976dd908". "Review: approved at 976dd90 (carried from fb10a8a)": `chantier log CR-659` has "r1 approved at fb10a8a, committed as 46c068d3", then the rebase and the push of 976dd908; `git show 46c068d3` and `git show 976dd908` have the same stable patch-id f81358d7593eb5f0c23678d90a9f9808cabbc5a8: the head is the reviewed change rebased. "Verified at 976dd90": log `verdict VERIFIED head=976dd908...`. "CI green at 976dd90": `gh pr checks 771` all non-skipped pass (checks, embed, report, security, static, static-windows, viewer-graph, visual 1-4, visual-scope), no STALE mark.
- "New or changed tests (they fail on the previous code)": run now, new proof. Base tree (git archive HEAD~1 of .github scripts test/build .agents ...) in work/scratch, the four test files of the head copied in, `uv run --no-sync --project <worktree> python -m pytest ...`: test_release_comments.py: collection error, scripts/release_comments.py does not exist in the base; test_release_comment_job.py: 5 failed; test_release_copilot_plugin_job.py: `assert {'package'} == {'comment-issues', 'package'}` fails (1 failed, 1 passed); but the changed `test_release_checkout_does_not_persist_credentials` in test_workflows.py passes on the base (it only widens to a job that does not exist there). Box is true for the new tests and the plugin-job assertion, not for that one: Wording 4. Scratch copy removed after the run.
- "Changelog: no user-facing change": diff has no changelog line; coder r1 item 10; a CI-only and guideline change. No image in the PR. No internal reference outside "Internal references" (CR-659, batch-16 only there). No count of commits, files or lines.

## Wording
Wording: Blast radius: "The job runs only after `package` succeeded and cannot fail the run; `git revert` removes it." -> "The job runs only after `package` succeeded; a failed post or an unreadable pull request or issue list keeps the run green; `git revert` removes it."
Wording: Human decisions: "The fixed text, the version written without `v`, a green run when the list cannot be read, `needs: package` kept, the job outside the `release` environment, only the current version posting, and the job name `comment-issues` were decided by the owner." -> "The fixed text of the comment was approved once by the owner, for every release."
Wording: Autonomous decisions: "" -> "- The version is written without the `v`; a list that cannot be read gives a warning and a green run; `needs: package` is kept; the job runs outside the `release` environment; only the current version of `package.json` on `main` posts; the job is named `comment-issues`." (and, if the section is to hold every choice made before coding: the script runs in the release workflow and locally, issues come from each pull request's closing references, a hidden marker prevents a second comment, a failed post is a warning, `--dry-run` posts nothing)
Wording: Test plan: "New or changed tests (they fail on the previous code)" -> "New or changed tests (the new ones and the plugin-job assertion fail on the previous code)"
Wording: Known gaps: "" -> "- `--dry-run` needs an existing tag, so it checks the list before any post, not before the tag exists; the release guideline says so." (delivered wording differs from the specification's "before a release")
Wording: Known gaps: "The specification's exit-0 rule covers only the pull request and issue lists." -> "The rule that the run stays green covers only the pull request and issue lists."
