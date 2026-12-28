# CR-661 description check: VERIFIED

Head: 4430b71b0f0d15feac2b0ad1da995183382ddd3f
Checked: the posted title and body of https://github.com/gsemet/chantier/pull/697
failed: none
Wording: none

## Proofs

- Posted text: `gh pr view 697 --json body` matches `work/pr-body.md` (`diff`, trailing blank lines and CR ignored: SAME); head `4430b71`, base `main`, draft.
- Renders: `gh api repos/gsemet/chantier/pulls/697` as `body_html`: all headings, lists, the Details fold and the six checkboxes render; Internal references is last, outside the fold. No image.
- Matches the diff: `git diff origin/main...HEAD` at `4430b71` is `scripts/changed_tests.py` and three test files; Deliverables and Changes claim what it holds and nothing more.
- Byte-figure claims: `verify.md` claims 1, 2, 3 and 5 (`4430b71`, base `1c95153`).
- Known gap on `AGENTS.md`: probe at `4430b71`, `select(<worktree>, {path})` of `scripts/changed_tests.py`: `AGENTS.md` 40 of 274 files and neither byte test; `README.md` the same; `references/coder.md` 42 and both. `test_help_topics.py` line 227 checks the size of `AGENTS.md`.
- Test plan: new tests fail on the base's script (`verify.md` claim 4); before and after in `verifier/evidence/`; review "r2 approved at 1c95153, committed as 4430b71" (`log CR-661`); verdict VERIFIED at `4430b71` (same log).
- CI green at `4430b71`: `gh pr checks 697`: all 8 listed checks pass, `just check (macos-latest, 2/2)` included. The `UNVERIFIED` claim of `verify.md` claim 6 is closed by that pass, so Known gaps owes no line for it.
- "Local gates: None": the template's form where the PR's CI is the pre-push gate (`AGENTS.md`); no long gate is owed (specification).
- Decisions: `02-answers.md` holds D1, Q1 and Q2, all three under Autonomous decisions; none is the user's, so no Human decisions section. The specification has no `issue:` line.
