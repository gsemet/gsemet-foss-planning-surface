# Conflicts: CR-561 rebased onto CR-560 (a9707e08)

Rebase of `chantier/batch-33/cr-561-end-of-batch-cleanup-runs-from-pause-and` onto
`origin/chantier/batch-33/cr-560-t3-steering-wake-is-30-minutes-help-stac` (a9707e08); 3 commits,
new head 4fd8da44df36a2359c043e37bbce28e877529392 (was a4fdd58). No push.

## Commit 1/3, 315ff52d -> 1fb9d3eb (feat(batch): clean merged worktrees from pause ...)

`skills/chantier/scripts/cli/tests/test_brief_bytes.py`, `BRIEF_BYTES`:
- base: coder 4_100, conflict-resolver 4_000, debugger 3_800, inspector 4_500, investigator 4_000, verifier 5_600.
- CR-560 raised each worker by 100 and verifier to 5_700; CR-561 raised verifier only, to 6_300.
- Choice: CR-560's figures for every role, and verifier measured with both CRs' text:
  6,378 bytes (`pytest tests/test_brief_bytes.py -s -k stays_within`, `brief-bytes role=verifier
  bytes=6378`), so 6_400. Every other measured role fits CR-560's figures (coder 4191,
  conflict-resolver 4123, debugger 3869, inspector 4529, investigator 4074).

## Commit 2/3, e3954e6 -> c775718b (fix(evals): the harnesses accept the CLI's own cleanup ...)

CR-560's base (2126a0d8) had already replaced J14's transcript check ("the steering session
removed the merged CRs' worktrees", `GIT_WORKTREE_REMOVE`) with an end-state check
(`cleanup_checks`: each merged CR's worktree and branch are gone). That check passes whether the
steering session or the CLI removed them, and has its own dry-run case (`audit-cleanup`). The
CR-561 intent (J14 accepts the CLI's cleanup) is already met there, so the transcript-side pieces of this
commit had nothing left to apply to. Without `GIT_WORKTREE_REMOVE` they would have crashed.

- `evals/kit/audit.py`, the `claude_checks` hunk: HEAD kept (no transcript removal check). The
  auto-merged `CLEANUP_COMMANDS` constant was removed as well. After the transcript check went, nothing used it.
- `evals/kit/dry_run.py` (auto-merged, edited): the `audit-claim-call` extension removed (it
  used `audit.GIT_WORKTREE_REMOVE` and `CLEANUP_COMMANDS` and the old check's text), together with
  its docstring line and its return text. `Batch.finish()` keeps CR-561's change (the branch is
  deleted only when it still exists).
- `evals/SCORECARD.md` J14 row: HEAD's end-state wording ("worktrees removed at the pause") plus
  CR-561's ", by the steering session or the CLI".
- `scenario/run_scenario.py`: auto-merged, CR-561's change kept.
- Note: the commit message still says the audit's J14 passes on the CLI's cleanup "with a dry-run
  case for each branch". After the rebase that is CR-560's end-state check, not this commit's. I
  left the message as it was, since rewording it is a commit edit and outside my role.

## Commit 3/3, a4fdd58 -> 4fd8da44 (fix(scenario): the direct unit holds its Driver's agent ...)

No conflict.

## Fast gate

`just check` (Bash, NO_COLOR unset, in the worktree, at 4fd8da44): exit 0;
`3590 passed, 39 skipped in 156.58s`, `release-notes: ... ok`. Log:
work/scratch/cr-check.log. `just eval-dry-run` not run here (the Driver owes it, eval kit touched).
