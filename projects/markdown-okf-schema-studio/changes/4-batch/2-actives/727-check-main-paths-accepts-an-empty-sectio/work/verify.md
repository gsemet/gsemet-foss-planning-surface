# CR-727 verification: VERIFIED

Head: 3c37a9b5719ffeb6633fc1bd36add586a9f4df4c

C1 to C7 shown at this head; PR #869 description checked against the diff, 2 wording fixes (end of file).

open: none

## Claims

All judged at 3c37a9b. Commands run in the worktree; the base is `chantier/batch-16/cr-723-go-to-the-first-match-after-a-replace-al` (17dedea9). Outputs are in `verifier/evidence/`.

C1: a declared path with no section, an empty section, no heading for it, or a paragraph only fails: proven (3c37a9b).
- `pytest test/build/test_check_main_paths.py -v`: 26 passed (`tests-head.txt`). The five `..._without_a_written_path_fails` cases (the fifth: empty section with no blank line) assert the message, path id, line, `main` = 1 and the stderr summary.
- The same test file against the base script: 11 failed, 15 passed; all five cases are among the failures (`tests-base-script.txt`).

C2: states without a step, `Option` bullets only, and one good plus one bad path fail: proven (3c37a9b).
- Same run: `no step`, `Option bullets only`, `no numbered state`, `unindented bullet only`, `test_only_the_path_without_steps_is_reported` (one problem, on S2) and `test_empty_path_does_not_borrow_the_steps_of_the_next_one` pass on the head and fail on the base script.

C3: a path with a state and a step passes, also with CRLF: proven (3c37a9b).
- `test_declared_path_with_a_state_and_a_step_passes[LF]` and `[CRLF]` pass; the helper writes `\r\n` bytes for CRLF. They pass on the base script too, as expected of a passing case.

C4: on the bundle of 1b846272 the new check reports exactly the three paths of "Today": proven (3c37a9b).
- `git archive 1b846272 requirements` into `scratch/verifier-1b846272/`, then the head's `check_main_paths.py` on it: `main paths: 3 problem(s)`, exit 1 (`c4-check.txt`):
  - `.../markdown-extensions/StRS-MDOKFSTUDIO-MDEXT-001.md:65: path S1 has no steps in Main paths`
  - `.../myst/StRS-MDOKFSTUDIO-MYST-001.md:57: path S1 has no steps in Main paths`
  - `.../workspace/StRS-MDOKFSTUDIO-WORK-009.md:86: path S1 has no steps in Main paths`
- The base script on the same bundle: `108 StRS checked, 745 SwRS citations, all valid`, exit 0.
- Counted on it: 108 StRS declare 184 paths.

C5: `just requirements-lint` passes on the head, on a base holding CR-710 and CR-714: proven (3c37a9b).
- `git merge-base --is-ancestor origin/main HEAD`: true (origin/main c055fb2f), which holds 29a0c903 (MyST walks) and b4ad6197 (Markdown extension walks); MYST-001 S1 and MDEXT-001 S1 now have steps.
- `just requirements-lint`: exit 0; `main paths: 108 StRS checked, 757 SwRS citations, all valid`; `0 indexes would change`, `0 requirement OKF projections would change`, `0 files would change` (`requirements-lint.txt`). The recipe runs the script as a plain step, so its exit 1 (C4) stops the recipe.

C6: the use case page of WORK-009 shows the three states of S1, with its walk and acceptance: proven (3c37a9b).
- `just requirements-chunks`: exit 0; text of `out/requirements-chunks/workspace/StRS-MDOKFSTUDIO-WORK-009/index.html` (`c6-work-009-page.txt`): path S1 has three items ("A Markdown file shows in a text editor, with the caret on a line" with WORK-049 and its Option, "The Studio tab shows the line" with WORK-047, "The Studio tab of the other file shows the target" as goal).
- Paths, S1: tested by `test/walks/workspace.test.ts`, accepted by `test/integration/openAtLineStudio.test.ts`.

C7: the existing tests pass unedited: proven (3c37a9b).
- The base branch's test file, unchanged, against the head script: 13 passed (`tests-old.txt`).
- `git diff base...HEAD` on the test file removes only the helpers' signature and call lines (to take `scenarios`), no test line.

## Other parts of the specification (3c37a9b)

- `git diff --stat base...HEAD`: 7 files, nothing under `src/`.
- WORK-009 S1 text is verbatim the block of section 3; `req_lifecycle: proposed`; id, title and test markers unchanged. It follows the order of `walk WORK-009 S1` in `test/walks/workspace.test.ts`. The owner's agreement (Q1) is in `02-answers.md`.
- Documentation of section 4 is in the diff (guideline, `docs/how-we-test.md`, `justfile` comment, dated log entry); the script's docstring states the rule.

## CI and gate

- `gh pr checks 869` at 3c37a9b: checks, report, static, static-unit, static-windows, static-windows-unit, security, visual 1 to 4, equality 1 to 4, viewer-graph, embed and visual-scope pass; the real VS Code jobs are skipped on a pull request.
- `before first push at 3c37a9b: just check: pass` (`handoff CR-727`); log `just-check-3c37a9b.log`, first line `check: format passed (0.4 s)`, summary all passed, `total wall time 905.3 s`.

## PR description (as posted, head 3c37a9b)

- Title, sections and code blocks match the diff; no image; no `issue:` ticket.
- "exactly the three paths": C4. "26 passed, new failure cases fail on the previous code, earlier tests unedited": C1, C7. "just requirements-update, no behaviour change": C5, diff. "No user-facing change": nothing under `src/`. "just check passed at 3c37a9b": gate above. "CI green" is unchecked.
- Autonomous decisions match the code (`STATE`, `step_pattern`, `next(...)`, the stderr line). Human decision matches `02-answers.md`.
- "Review: approved at 3c37a9b": log note `r2 inspector approved at 4a0406b`, then the two `phase=rebase` moves to 3c37a9b. The CR's added and removed lines are identical to the reviewed patch in six files; in `requirements/tiers/log.md` the reviewed patch only has extra lines (CR-723's entry, then below this branch) (`review-carry.txt`).

Wording: Deliverables: "Run on the bundle as it was before the missing steps of the other use cases were written" -> "Run on the requirements as of commit 1b846272, before the missing steps of the other use cases were written"
Wording: Test plan: "26 passed in `test/build/test_check_main_paths.py`, the earlier tests unedited" -> "26 passed at 3c37a9b in `test/build/test_check_main_paths.py`, the earlier tests unedited"
