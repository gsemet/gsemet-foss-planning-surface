# CR-727 verification: VERIFIED

Head: 2a6d6c2c015699d38f10b55694bf9f2099c7e185

Delta pass after a restack (base 17dedea9 -> efc0202f, CR-717). C5 judged again at this head; C1 to C4, C6 and C7 carried.
CI of PR #869 at this head: still pending when this proof ended (not waited for).

open: none

## Delta

- `git range-diff 17dedea9..3c37a9b efc0202f..2a6d6c2`: `1: 3c37a9b5 = 1: 2a6d6c2c`.
- `git diff 3c37a9b 2a6d6c2 -- scripts/check_main_paths.py test/build/test_check_main_paths.py justfile docs/how-we-test.md requirements/guidelines requirements/tiers/strs requirements/config.yml pyproject.toml uv.lock`: empty.
- The new base changes SwRS files and the diagram tooling, which `just requirements-lint` reads: C5 judged again.
- `git diff --stat efc0202f HEAD`: 7 files, nothing under `src/`. `gh pr view 869`: head 2a6d6c2c, base efc0202f, draft, MERGEABLE.

## Claims

C1: a declared path with no section, an empty section, no heading for it, or a paragraph only fails: proven. carried from 3c37a9b: script and test file unchanged.
- `pytest test/build/test_check_main_paths.py -v` at 3c37a9b: 26 passed (`tests-head.txt`). The five `..._without_a_written_path_fails` cases (the fifth: empty section with no blank line) assert the message, path id, line, `main` = 1 and the stderr summary.
- The same test file against the base script of that pass: 11 failed, 15 passed; all five cases are among the failures (`tests-base-script.txt`).

C2: states without a step, `Option` bullets only, and one good plus one bad path fail: proven. carried from 3c37a9b: script and test file unchanged.
- Same run: `no step`, `Option bullets only`, `no numbered state`, `unindented bullet only`, `test_only_the_path_without_steps_is_reported` (one problem, on S2) and `test_empty_path_does_not_borrow_the_steps_of_the_next_one` pass on the head and fail on the base script.

C3: a path with a state and a step passes, also with CRLF: proven. carried from 3c37a9b: script and test file unchanged.
- `test_declared_path_with_a_state_and_a_step_passes[LF]` and `[CRLF]` pass; the helper writes `\r\n` bytes for CRLF. They pass on the base script too, as expected of a passing case.

C4: on the bundle of 1b846272 the new check reports exactly the three paths of "Today": proven. carried from 3c37a9b: a fixed commit's bundle and an unchanged script.
- `git archive 1b846272 requirements` into `scratch/verifier-1b846272/`, then `check_main_paths.py` on it: `main paths: 3 problem(s)`, exit 1 (`c4-check.txt`):
  - `.../markdown-extensions/StRS-MDOKFSTUDIO-MDEXT-001.md:65: path S1 has no steps in Main paths`
  - `.../myst/StRS-MDOKFSTUDIO-MYST-001.md:57: path S1 has no steps in Main paths`
  - `.../workspace/StRS-MDOKFSTUDIO-WORK-009.md:86: path S1 has no steps in Main paths`
- The base script on the same bundle: `108 StRS checked, 745 SwRS citations, all valid`, exit 0. 108 StRS declare 184 paths.

C5: `just requirements-lint` passes on the head, on a base holding CR-710 and CR-714: proven (2a6d6c2).
- `git merge-base --is-ancestor <sha> HEAD`: exit 0 for 29a0c903 (MyST walks), b4ad6197 (Markdown extension walks) and efc0202f (base).
- Its six `uv run` steps, run one after the other (`requirements-lint-2a6d6c2.txt`), all exit 0: `754 requirements, 0 errors, 44 warnings`; `0 indexes would change`; `0 requirement OKF projections would change`; `0 files would change`; `main paths: 108 StRS checked, 757 SwRS citations, all valid`; wording check silent.
- Its last step, `check:diagrams`: this worktree's `node_modules` still holds Mermaid 12.4.1, so the script was run from the CR-717 worktree (at efc0202f, same script blob ec9c097d) on this worktree's `requirements`: `use case diagrams: 108 StRS checked, all parse (Mermaid 13.0.0)`, exit 0 (`check-diagrams-2a6d6c2.txt`).
- The recipe runs `check_main_paths.py` as a plain step, so its exit 1 (C4) stops the recipe.

C6: the use case page of WORK-009 shows the three states of S1, with its walk and acceptance: proven. carried from 3c37a9b: no StRS file changed by the restack.
- `just requirements-chunks`: exit 0; text of `out/requirements-chunks/workspace/StRS-MDOKFSTUDIO-WORK-009/index.html` (`c6-work-009-page.txt`): path S1 has three items ("A Markdown file shows in a text editor, with the caret on a line" with WORK-049 and its Option, "The Studio tab shows the line" with WORK-047, "The Studio tab of the other file shows the target" as goal).
- Paths, S1: tested by `test/walks/workspace.test.ts`, accepted by `test/integration/openAtLineStudio.test.ts`.

C7: the existing tests pass unedited: proven. carried from 3c37a9b: script and test file unchanged.
- The base branch's test file of that pass, unchanged, against the CR's script: 13 passed (`tests-old.txt`).
- The diff of the test file removes only the helpers' signature and call lines (to take `scenarios`), no test line.

## Other parts of the specification

carried from 3c37a9b: the CR's patch is identical (range-diff `=`).
- WORK-009 S1 text is verbatim the block of section 3; `req_lifecycle: proposed`; id, title and test markers unchanged. It follows the order of `walk WORK-009 S1` in `test/walks/workspace.test.ts`. The owner's agreement (Q1) is in `02-answers.md`.
- Documentation of section 4 is in the diff (guideline, `docs/how-we-test.md`, `justfile` comment, dated log entry); the script's docstring states the rule.

## CI and gate

- `gh pr checks 869` at 2a6d6c2: embed, security, static, static-unit, static-windows, static-windows-unit, viewer-graph and visual-scope pending; the real VS Code jobs skipped. No CI result at this head is claimed.
- Last full results, at 3c37a9b (carried, not proof of this head): all PR checks pass; `before first push at 3c37a9b: just check: pass`.

## PR description

Not judged in this pass (not given). The posted body still dates its `just check`, review and CI lines at 3c37a9b; its two earlier wording fixes are applied.
