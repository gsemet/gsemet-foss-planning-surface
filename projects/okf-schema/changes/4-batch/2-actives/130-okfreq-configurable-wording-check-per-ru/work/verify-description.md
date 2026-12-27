# CR-130 posted description (PR 112): VERIFIED

Head: c5b8ee38f5a7fd3cc48cdae8895678576845fa6d
open: none

Judged at c5b8ee3: the changes since the copy checked at c4f26d4 (`scratch/pr-body.checked-1.md`), and what round 4 makes the text owe. Text judged: `gh pr view 112 --json title,body,baseRefName,headRefOid`.

- Posted text: `gh pr view 112 --json body -q .body | diff - work/pr-body.md` shows only one final blank line. Title unchanged: "feat(okfreq): configurable wording checks, one level per rule".
- Head and base: PR `headRefOid` and `git rev-parse HEAD` give the SHA above; base `main`; `git merge-base origin/main HEAD` = `origin/main` = 176a5f6, so the removed stacking sentence is right.
- Changed, `SwRS-OKFSCHEMA-OKFREQ-024`, proposed: the file is in `git diff origin/main...HEAD`, `req_lifecycle: proposed`; 021 on main is another requirement.
- Changed, preflight box at c5b8ee3, Windows, Python 3.12: `work/gates/20261227-094810.log` first line names c5b8ee38..., last line "result: pass at c5b8ee38...", "platform win32 -- Python 3.12.10".
- Removed gap, Linux SVG comparison: `work/ci-52086077406.log` has `PASSED ...::test_the_example_svg_is_what_the_command_draws` on preflight 3.12 and 3.13; the test compares bytes where `sys.platform` is Linux.
- Removed gap, Linux CI: `gh pr checks 112`, run 52086077406: preflight (3.12), preflight (3.13), macos, cross-platform (windows-latest) pass.
- Round 4: one test file (`git diff --name-status 5fc0414 c5b8ee3`, `verify.md`). It adds no delivered change, no decision (`coder/r4.md`, chantier log) and no gap to state.
- Remaining gap (`config-merge`) stated; no `UNVERIFIED` claim in `verify.md`; no `STALE` mark; no Review box, image or `issue:` line.
- Rendering: headings, one table, lists and check boxes are well formed.

Wording: none.
