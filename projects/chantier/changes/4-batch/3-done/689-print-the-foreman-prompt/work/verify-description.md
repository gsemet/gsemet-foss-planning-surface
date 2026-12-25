# CR-689 description check (PR 739, body as posted)

Result: VERIFIED. No blocking fault; 5 wording fixes below.

Head: ecf3b0e2a8e98d026bc1dcb7643a5cf1d28bce2d

open: none

## Checks, all at ecf3b0e2a8e98d026bc1dcb7643a5cf1d28bce2d

- Posted text: `gh api repos/gsemet/chantier/pulls/739 --jq .body` diffed with `work/pr-body.md`: same but for one trailing empty line. `gh pr view 739`: head ecf3b0e, base main, state OPEN, rechecked before the verdict.
- Renders: `body_html` has the headings, the list, the fenced block, the `<details>` fold with its summary and the six checked task items. No image; "No screenshot:" reason present.
- Diff `git diff 78da278..ecf3b0e`: every non-test file is under Changes, and each Deliverables and Impacts statement matches it. Tests are covered by the Test plan.
- Summary's eval claim: `evals/results/real-foreman-2026-12-17-run13.md`, finding 3, "The Foreman's prompt was built by hand".
- Deliverables, decisions, `foreman-start.md` 3151 to 2761 bytes: `verify.md` C1, C5, C6, C8, C10.
- Autonomous decisions: match `work/coder/r1.md` and the two defaults in `02-answers.md`. No `issue:` line, so no ticket.
- Known gaps: `Needs:` refusal proven in `verify.md` C5.
- Box "tests fail on the previous code": reproduced here, as no record was on file. `git archive 78da278` under `work/scratch/db` (removed after), overlaid with the head's `test_brief.py`, `test_brief_foreman.py`, `test_open_empty_batch.py`, `test_session_titles.py`; command and result:
```
<main checkout>/.venv/Scripts/python.exe -m pytest -c <db>/pyproject.toml --rootdir <db> -o pythonpath=skills/chantier/scripts/cli/src -p no:cacheprovider -n 4 -q --tb=no -rf <the four files>
13 failed, 73 passed in 186.84s
```
  Failed: the 5 cases of `test_brief_foreman.py`, the 3 of `test_open_with_no_cr_is_born_paused`, 4 foreman-prompt cases of `test_brief.py`, `[direct]` of the session titles test.
- Box "Local gates": `work/conflict-resolver/conflicts.md` (`just check-changed origin/main` passed, new head ecf3b0e); `work/gates/20261225-151039.log` (`result: pass at ecf3b0e...`, `just scenario`).
- Box "Evidence": `verify.md` "How it was run" and C1, `work/verifier/evidence/probe.log` (base 78da278, head ecf3b0e, throwaway repository).
- Box "Review": `log CR-689`, "move 49aaba2..ecf3b0e (conflict) inspector approved at ecf3b0e...".
- Box "Verified": `log CR-689`, `verdict result=VERIFIED head=ecf3b0e...`.
- Box "CI green": `gh pr checks 739`: check (ubuntu, windows 1/2 and 2/2), eval-dry-run (ubuntu, windows), scenario (ubuntu), all pass.
- Project rules (`rules`: AGENTS.md, CONTRIBUTING.md) refuse nothing here. No `STALE` mark.

## Wording

Wording: Known gaps: "**UNVERIFIED:** the brief file's `Needs:` line for a Foreman is not exercised:" -> "The brief file's `Needs:` line for a Foreman has no test and prints only from a batch record edited by hand:"
Wording: Known gaps: "the batch's closing cost eval is its first real run" -> "the next cost eval is its first real run"
Wording: Autonomous decisions: "The Foreman's part of `brief` moved to its own module, to keep files under the size limit." -> "The Foreman's part of `brief` moved to its own module, and its new tests to their own file, to keep files under the size limit."
Wording: Test plan: "run at `78da278` with the new test files, they fail" -> "run at `78da278` with the head's test files, 13 cases fail and 73 pass"
Wording: Test plan: "the printed output of both compared by the CLI on a throwaway project" -> "the output the CLI printed at each compared, on a throwaway project"
