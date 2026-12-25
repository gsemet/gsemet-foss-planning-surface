# Verify CR-680: VERIFIED

Head: 59ecf6a845af39e3bc6e99373d317b569561292a

Result: C1 to C8 pass, and the Chief of Staff's cap of 10,000 bytes is applied.
open: none
For the Driver: `handoff` now records CR-679's branch as this CR's base; a restack there needs C1 again (see "Note for a restack").

## Claims

Base of the CR for every comparison: `b0979ffb` (CR-676's branch, the PR's base on the forge). Outputs are in `verifier/evidence/`. No claim is carried: this is the first pass.

C1 pass (59ecf6a): nothing is lost or added in the move.
Command: `python -X utf8 verifier/check_move.py <worktree> b0979ffb 59ecf6a verifier/evidence/pr-729-body.md`, output `c1-c4-check-move.txt`.
"No setup": 918 words before, 932 after, 3 edits, each a "see `CONSTITUTION.md`" now naming its section (`login` and `logout`; The forge calls of the batch's commands; The end of a batch's last CR); all three sections exist. "Package": 492 words before and after, 0 edits. Each paragraph break ends a sentence; no wrapped line reads as a list, heading, quote or code in Markdown. Outside the two new sections, the only changes of `CONSTITUTION.md` are the introduction (names the two subjects) and two index lines.

C2 pass (59ecf6a): `AGENTS.md` holds the two bullets and the changed pointer, nothing else.
Same output: both bullets equal the specification's word for word; three changed ranges against the base (the first bullet, the pointer sentence of "The CLI's scope", the second bullet). `git diff b0979ffb..59ecf6a -- AGENTS.md` shows the same. No Markdown link to `CONSTITUTION.md`.

C3 pass (59ecf6a): `git show <sha>:AGENTS.md`, LF, no CR byte: 16,914 bytes at `b0979ff`, 8,084 at `59ecf6a` (at most 9,000).
Chief of Staff's default (`02-answers.md`): `AGENTS_BYTES` goes from 18,000 to 10,000 in `test_help_topics.py`, and `test_agents_md_stays_short` passes (`c7-tests.txt`).

C4 pass (59ecf6a): both names are a heading and an index line of `CONSTITUTION.md`, placed after "The scope of the CLI and how a tool is added"; the index equals the `##` headings in order.
The new test passes in the worktree (2 cases, `c7-tests.txt`). It fails when renamed: `python -X utf8 verifier/rename.py <scratch copy of 59ecf6a> <worktree>` (`c4-rename.txt`): each heading and each index line renamed in turn gives exit 1, "1 failed, 1 passed". The scratch copy was removed; the worktree was not edited.

C5 pass (59ecf6a): `chantier rules` on scratch exports of the Markdown files of `b0979ff` and `59ecf6a` (`c5-rules-before.txt`, `c5-rules-after.txt`): the same nine files, `CONSTITUTION.md` (present in both exports) in neither.
The files appear under `surface:` because the scratch repositories sat inside the planning surface. The CLI that ran is the main checkout's; `git diff --stat 98be76df 59ecf6a` on `commands/rules.py` and `plugin_files.py` is empty.

C6 pass (59ecf6a): `python -X utf8 verifier/search.py <worktree> 59ecf6a` (`c6-search.txt`), 1794 tracked text files, wrapped lines joined, release notes and results aside.
No "no setup" bullet, no "one Python package" bullet, none of the launcher or `evals/README.md` phrases. The one "as AGENTS.md says" hit (`evals/README.md`) is about the closing cost eval, a rule that stays in `AGENTS.md`. The three texts of part 3 name `CONSTITUTION.md`, "The package and how it runs", as code. `git grep AGENTS\.md` shows no other mention that means a moved rule.

C7 pass (59ecf6a): the tests of part 4 pass, with `test_command_names.py`, the new test and the size test: 25 passed (`c7-tests.txt`).
Run here by the card's way out: the CR changes what these checks cover. Only those tests were run; `git status --short` was empty after. `git diff b0979ffb..59ecf6a` on the tests changes only the file read and one variable's name: asserted words and counts are unchanged; `test_command_names.py` is not edited.

C8 pass (59ecf6a): PR 729 read with `gh pr view 729` (`pr-729-body.md`): it quotes two bullets, each equal word for word to `AGENTS.md` at `59ecf6a`, and gives "16,914 bytes before, 8,084 after" (`c1-c4-check-move.txt`, C8). The rest of the description was not judged.

## Gates

- `gh pr checks 729` at head `59ecf6a845af39e3bc6e99373d317b569561292a` (`gh pr view 729 --json headRefOid`): all 6 jobs pass: `just check` ubuntu and windows 1/2 and 2/2, `just eval-dry-run` ubuntu and windows, `just scenario (ubuntu-latest)`.
- Long gate on Windows: `work/gates/20261224-230700.log`, first line "gate CR-680 branch chantier/batch-37/cr-680-shorter-agents-md-the-detail-of-two-bull head 59ecf6a845af39e3bc6e99373d317b569561292a"; `handoff CR-680`: "[x] long gate passed", "pass just scenario at 59ecf6a". Not run again.

## Note for a restack

Not a failure at this head. `handoff CR-680` names `cr-679-initialise-a-new-project-on-a-planning-s` as the base, while the PR and the branch are still on CR-676's. CR-679 (`1250da9a`, off `98be76df`) adds two passages to the old "no setup" bullet of `AGENTS.md` (`init`'s `git ls-remote` and forge tool login status; the files `init` creates). If CR-680 is restacked on it, both must go into `CONSTITUTION.md`, "No setup, the files written and the network", and C1 must be judged again against the new base.

## Images

None: the change cannot be seen.
