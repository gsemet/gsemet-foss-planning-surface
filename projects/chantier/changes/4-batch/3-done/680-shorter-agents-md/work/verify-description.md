# Description of PR 729 (CR-680): VERIFIED

Head: f9f91563012ac702269349cf2bbc3cd447f21251

Result: the description as posted renders, matches the diff and states nothing unproven.
open: none
Wording: 1 (below).

## What was checked

Posted text: `gh pr view 729 --json title,body,headRefOid` (updated 2026-12-24T23:38:18Z), the same text as `pr-body.md`. Only the description was judged.

Same trees as the full pass: `git diff --stat b0979ffb 35cb2da4` (base) and `git diff --stat 59ecf6a f9f91563` (head) are both empty, so what `verify.md` proves at `59ecf6a` against `b0979ffb` holds at `f9f9156` against `35cb2da`.

- Renders: standard Markdown, the template's order, `<details>` with its blank lines, "Internal references" outside the fold, no empty section, no image. No internal reference in the title or above "Internal references".
- Diff (`git diff 35cb2da4 f9f91563`, ten files): every change is stated (the cap under Autonomous decisions), no claimed change is missing. `launcher.py` changes its docstring only.
- Figures (`python -X utf8 verifier/desc_check.py <worktree> 35cb2da f9f9156 pr-body.md`): 16,914 then 8,084 bytes; the two bullets 6,371 + 3,125 = 56.1 % of the base ("more than half"); both quoted bullets are in `AGENTS.md` at the head; `test_help_topics.py` has 399 lines, limit 400 (`test_code_targets.py:15`).
- "They fail on the previous code": `verifier/evidence/desc-tests-on-base.txt`, the new and changed tests on the files of `35cb2da`: 6 failed (they pass at the head's tree, `c7-tests.txt`). Run here because the CR changes these tests; the scratch copy was removed.
- "Word for word ... three edits": `c1-c4-check-move.txt`. "Known gaps": the introduction of `CONSTITUTION.md` in the diff, against the bullet of `AGENTS.md`.
- Local gates: `work/gates/20261224-230700.log`, first line at `59ecf6a`, `result: pass`; `handoff CR-680`: "[x] long gate passed carried from 59ecf6a (clean rebase onto main)".
- Review: `log CR-680`: inspector approved at `b0979ff`, "committed as 59ecf6a", then `carry` to `f9f9156`. Verified: `verdict` VERIFIED at `59ecf6a`, carried by the same record.
- CI: `gh pr checks 729` with head `f9f9156`: all 6 jobs pass.
- Human decision: `02-answers.md`, `short-agents-open` and `eleven-answer`. No `issue:` line, so no ticket. No `UNVERIFIED` claim, no `STALE` mark, no pair left uncaptured.
- "At the bottom of its stack": the PR's base is `main` (`gh pr list`). No PR template file in the repository.

## Wording

Wording: Test plan: "Evidence: before at `35cb2da`, after at `f9f9156` (carried from `59ecf6a`)" -> "Evidence: before at `35cb2da` (carried from `b0979ff`, same tree), after at `f9f9156` (carried from `59ecf6a`)"
