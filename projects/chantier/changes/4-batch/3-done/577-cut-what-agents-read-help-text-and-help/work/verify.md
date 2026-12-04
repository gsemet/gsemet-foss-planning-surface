# CR-577 verification

Head: 6ed73ca81e794be2f9e6e25c88fd20c64acc003f

All claims judged at 6ed73ca. `W` = `uv run --no-sync --project <worktree> chantier` (the worktree's code:
`chantier.__file__` is under the worktree). "Base" = ef3a586, "baseline" = 58942c0, each extracted with
`git archive` under `work/scratch/` and run with `PYTHONPATH` on its own `src` (removed afterwards).

## 1. `help`: several topics (6ed73ca)

- `W help lease ci`: exit 0; headers `topic lease:` then `topic ci:`, each with its readings.
- `W help lease lease`: exit 0, one `topic lease:`; output equal to `W help lease`.
- `W help lease nope`: exit 2, only `error: no topic nope; nothing printed; help lists them all`.
- `W help lease nope leas`: exit 2, only `error: no topics nope, leas (did you mean lease or titles?); nothing printed; help lists them all`.
- `W help lease --for coder`: exit 1, `error: help takes topics or --for, not both` (refused).
- `W help topics` and `W help`: equal output, exit 0/0.
- `W help --batch batch-4 lease`, `W help lease --batch=batch-4` and `W help lease`: equal, exit 0.
  `W help --batch batch-4` equals `W help`.
- `W help --help` says `--batch BATCH  accepted and ignored: help reads no batch`.
- Before, at base: `help lease ci` exit 2 `unrecognized arguments: ci`; `help lease --batch b` exit 2
  `unrecognized arguments: --batch b`; `help nope` exit 1; `help lease nope` exit 2. Matches the PR's table.

## 2. `next stack --lease <n>` (6ed73ca)

`pytest test_usage_forms.py` (in the run of claim 8), `test_the_stack_drivers_card_form_of_next_runs_on_a_stack_batch`:
reads the form from `references/stack-driver.md`, opens a scratch stack batch, `take stack`, runs it: exit 0,
output equals `stack`'s (first line `the stack of batch `, last `context: `); a stale lease gives
`claim lost`. `test_next_stack_on_a_batch_that_is_no_stack_prints_the_cr_form`: passed.

## 3. Kept refusals print the form, no current epoch (6ed73ca)

- `W next --lease 1`: exit 2, `error: next --lease 1 needs the CR: next <cr> --lease 1`.
- `W inbox`: exit 2, `error: inbox --epoch <n>: the steering session's command; <n> is your number as Foreman of the batch (Foreman n°<n>)`.
- `msg steering note` without `--lease`: `test_a_kept_refusal_prints_the_form_to_run_and_no_epoch` (3 cases,
  passed) asserts `needs --lease <n> (the number take printed)` and no `--epoch 1`.
- `W claim --help`: exit 2, `invalid choice: 'claim'`. `W help verifier-review-box`: exit 2 with near matches.
- Lines that lead there: `brief_closing.py` gives `next <cr> --lease <n>` / `next stack --lease <n>` /
  `next --epoch <n>`; `topics/steering-messages.md:3` gives `msg steering … --cr <unit> --lease <n>`.

## 4. The eval kit counts the new forms (6ed73ca)

`evals/kit/behaviour.py` imported, `on_tool_use` + `on_tool_result` on `chantier help lease ci lease --batch batch-4`
answered by argparse's `unrecognized arguments`: `requests 1 topics {'lease': 1, 'ci': 1} usage {}`; then
`chantier verdict --help`: `requests 2 commands {'verdict': 1}`. `cost_scorecard.shell_call` read: one
`help` count per call, each topic updated. `just eval-dry-run`: `work/scratch/dry-run-head.log` ends
`dry run: 35 of 35 cases as expected`; CI `just eval-dry-run (ubuntu-latest) pass`.

## 5. Topic sizes (6ed73ca)

`W help <t> --host claude | tr -d '\r' | wc -c` (printed) and `wc -c` of the file:

| topic | printed baseline = base | printed head | file baseline | file head |
| --- | --- | --- | --- | --- |
| session-shell | 3190 | 2919 | 2778 | 2677 |
| worker-shell | none | 1933 | none | 1561 |
| inspector-audit | 1249 | 990 | 1123 | 864 |
| verifier-description (+ review-box) | 1434 + 570 | 1583 | 1319 + 461 | 1449 |
| pr-extras | 3964 | 1723 | 1896 (+1882) | 1529 |

All equal the PR's table. Guard `test_every_topic_stays_within_its_figure` passed.

## 6. Role start text: none raised, none grown (6ed73ca against ef3a586)

`pytest test_brief_bytes.py -s` at head, base and baseline (20 passed each). Base and baseline give the same
measures. base -> head: cr-driver 8248->8243, release-driver 7630->7625, stack-driver 7813->7800,
qa-driver 3424->3337, coder 4191->4109, conflict-resolver 4123->4041, debugger 3869->3787,
inspector 4529->4460, investigator 4074->3992, verifier 6378->6316, spec-writer 3050->3040,
spec-critic 2862->2852, board-griller 2861->2818, retro-critic 2847->2836, demo-explorer 2888->2806,
chief-of-staff 9503->9495, griller 5638->5630, foreman 6969->6969. Equal to the PR's table.
`BRIEF_BYTES` against `git show 58942c0:...test_brief_bytes.py`: only equal or lower, each the new measure
rounded up. Closing line length change: drivers +9/+9/+10, foreman +4 (PR: "4 to 10"), others shorter.

## 7. The cut table against the removed lines (6ed73ca)

`git diff ef3a586..HEAD -- skills/chantier/references/` read line by line (topic files unchanged between
58942c0 and ef3a586: `git diff --stat` empty). Every removed line of `session-shell`, `inspector-audit`,
`verifier-description`, `verifier-review-box` and `pr-extras` has a row in `evidence/help-cut-table.md` and the
PR body, and the stated home holds it (`worker-shell.md`, worker cards' `Shell:` line, `spec-writer.md`,
`commands/facts.py` `_archive_rule`, `commands/delivery.py`, `verifier-description.md`'s last bullet).
`grep` finds no pointer left to `verifier-review-box`; the verifier's card and topics name `pr-images`
(`W help verifier-description|verifier-before-after|verifier-scratch`). The archive lines are asserted by
`test_external_archive.py` (a Driver's `take`, `handoff`, brief; not a worker's). `take`, `handoff`, `next`,
`help` are in `FULL_OUTPUT`; `ship`'s change lengthens one line, adds none.

## 8. Tests (6ed73ca)

- `pytest test_help_topics.py test_help_pages.py test_usage_forms.py test_external_archive.py test_brief.py
  test_triage_moves.py`: `137 passed`.
- The PR's "they fail on the previous code": the head's five new/changed test files copied onto the base tree:
  `21 failed, 76 passed`.
- `work/scratch/check-head.log`: `3787 passed, 39 skipped`, as the PR says.

## 9. The PR description (6ed73ca)

`gh pr view 572 --json body,title,headRefOid` (head 6ed73ca81e79…). Sections and fold in the template's order,
no image. Its before/after table, byte tables, usage-error table and cut table agree with claims 1 to 7 and
the diff (`git diff ef3a586..HEAD`). Known gaps states the Driver/steering "one command per call" gap; no
`UNVERIFIED` or `STALE` mark. No role as the doer of the work outside Internal references. Review box
`approved at 6ed73ca (carried from 446f628)`: `$CHANTIER log CR-577` holds
`r3 approved at 4f6c355b…, committed as 446f6289`; `git range-diff 4f6c355b..446f6289 ef3a586..HEAD` gives
`1: 446f6289 = 1: 6ed73ca8`. "Verified", "Long run" and "CI green" are unchecked.

## CI and gates

`gh pr checks 572` at 6ed73ca: `just check` ubuntu pass and macos pass, windows pending; `just eval-dry-run`
pass; `just scenario (ubuntu-latest)` pass. No local `just scenario` owed (CRs stack above this one); none run.
The local `just check` at this head covers Windows (claim 8). The cost-eval targets are the batch's end's, not
judged here. No background task started.

## 10. Description pass, body posted again (6ed73ca)

Code not judged again; claims 1 to 8 are `carried from 6ed73ca: same head`. This replaces "unchecked" in
claim 9 and "windows pending" below it.

- `git rev-parse HEAD` and `gh pr view 572 --json headRefOid`: both `6ed73ca81e794be2f9e6e25c88fd20c64acc003f`.
- Posted body (`gh pr view 572 --json body`) against `work/pr-body.md`, `diff`: one trailing empty line only.
  Sections and the fold in order, no image, no `STALE` or `UNVERIFIED` mark.
- "Verified at 6ed73ca": `log CR-577`: `verdict result=VERIFIED head=6ed73ca81e79...`.
- "CI green at 6ed73ca": `gh pr checks 572`: `just check` ubuntu, macos, windows pass; `just eval-dry-run` pass;
  `just scenario (ubuntu-latest)` pass.
- "Long run at 6ed73ca": the same ubuntu `just scenario` pass. "No local Windows run ... only of the top":
  `stack`: `CR-575 -> CR-576 -> CR-577 -> CR-578 -> CR-579`, CR-578 based on CR-577's branch (queued), so
  CR-577 is not the recorded top.
- "Local gates": `work/scratch/check-head.log` `3787 passed, 39 skipped`; `dry-run-head.log`
  `dry run: 35 of 35 cases as expected`.

VERIFIED
