# CR-673 description pass: VERIFIED

Head: 462e7ae4a35dabd90b730eb52d62bfe29d8d4738
open: none

Judged: the body and title posted on https://github.com/gsemet/markdown-okf-schema-studio/pull/794 (draft). All claims at `462e7ae`; the code claims rest on `verify.md`. Wording notes below, none changes the verdict. No image in the body.

## 1. The posted body is the file, and it renders

SHA `462e7ae`. `gh pr view 794 --json body` against `work/pr-body.md`: `git diff --no-index --ignore-space-at-eol` shows one line only, the final newline added by `gh --jq`. `gh api .../pulls/794` (full+json) `body_html`: the headings, two tables, lists, code spans (`: ; ( ) "` included), seven checked boxes and the links to #790 and #793 render. `headRefOid` is `462e7ae4a35d...`: the head has not moved.

## 2. The body matches the diff at the head

SHA `462e7ae`. `git diff 771f1f60 HEAD` (20 files): corpus, both Chromium tests, the browserless test, the new list, `visual-scope.sh`, `ci.yml`, requirements, contributor documentation and comments are all named; the shard move is in Impacts. No claimed change is missing.
On the forge, against the base branch, the PR also holds #790's replayed commits and #793's commit (`git log origin/<#790 branch>..HEAD`: 9 commits, 4 of this change; #791's commit is part of #790's branch). The Summary says so. `gh pr list`: #790 at `cc2e3a2`, #793 at `9f63a42`, `mergeable: CONFLICTING`.

## 3. Stated facts

SHA `462e7ae` unless a line says otherwise.
- Guide tested nothing, refusals, verdict table, `checks` cases, existing assertions, no product change, no case removed, no time limit changed: `verify.md` claims 1 to 11.
- Duration table: `gh run view 51473419657` (`cc2e3a2`) 413, 379, 356, 402 s; `51508501862` (`462e7ae`, `workflow_dispatch`, success, `checks` success) 439, 360, 446, 448 s.
- "shard 4 took 430 s in one run and 592 s in the next": `gh run view 51498131829` (`aa193c3`) equality (4) 430 s; `51500829983` (`9d7df50`) 592 s. Both before the move.
- Guide's Studio to-dos "before and after #793": report of run 51498131829 (`aa193c3`, without #793), downloaded to `scratch/verifier-desc-51498131829`: suite of `review-comments.md` `tests="9" failures="9" skipped="9"`, "after undo ... content, token 254", insert point before a paragraph. After: `verify.md` claim 8. Not the to-do's reason: `divergenceOf` says the Studio loads a new document, while the failing assertion comes after the path assertion of the undo passed.
- Picked paragraphs of `docs/how-we-test.md`: `node verifier/probe_picks.cjs 771f1f60`: 2 editable paragraphs before, 5 after; first and last picks differ.

## 4. Checked boxes, gaps, decisions

SHA `462e7ae`.
- New tests: `verify.md` claim 1; `evidence/gap-caught-before.log` and `gap-caught-after.log`.
- Requirements: `verify.md` claim 10; `@tests_req` added for DELIV-035#S5 and WORK-015#S13, `scripts/visual-scope.sh` carries `@implements_req` DELIV-035; `just requirements-update`: `work/coder/r1.md` item 8.
- Changelog: no `CHANGELOG.md` line in this change's diff.
- Local gates: `work/gates/check-aa193c34.log` ends `check: passed`, `EXIT=0` (`aa193c3`, before the rebase); `evidence/ci-equality-shard-4.txt`: `ci-equality: passed, exit 0` (`cc2e3a2` plus the uncommitted change).
- Review: `log CR-673`: "inspector approved at 462e7ae4a35d..." (move from `9d7df50`).
- Verified: `log CR-673`: verdict VERIFIED, head `462e7ae4a35d...`. CI green: run 51508501862.
- Gaps: the `**UNVERIFIED:**` claim of `equality` alone on real CI is there; `verifier/evidence/before-after.md` has no uncaptured pair; no failed claim.
- Decisions: the two autonomous ones are the Chief of Staff's test design (`02-answers.md`) and the to-do cases left as they are (specification, evidence 7); the three human ones are in `02-answers.md`. None dropped. No `issue:` line.
- Project rules (`pull-request.guidelines.md`): section order, "No visual change" with its reason, internal reference only in its last section.

## Wording

Wording: Deliverables: "Pull request that changes a path of the visual list" -> "Pull request that changes a path of `scripts/visual-scope-paths.txt` (the visual list: what the visual jobs depend on)"
Wording: Human decisions: "A change to a test document only runs the equality tests alone, not the whole visual stage." -> "A pull request that changes only a shipped test document runs the equality tests alone, not the whole visual stage."
Wording: Autonomous decisions: "which are to-dos, differ after undo" -> "which are marked to-do (reported without failing the run), differ after undo"
