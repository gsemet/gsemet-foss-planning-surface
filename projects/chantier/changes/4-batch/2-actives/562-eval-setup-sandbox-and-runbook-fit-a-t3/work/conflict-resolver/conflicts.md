# Conflicts: CR-562 rebased onto CR-561's head (e3954e6e)

Rebase `--onto origin/chantier/batch-33/cr-561-end-of-batch-cleanup-runs-from-pause-and 3ea99091`, one commit (ae0e70f9, now b9f95b2b). Only `evals/kit/dry_run.py` conflicted; the other seven files applied cleanly.

The old base held CR-557's work; the new base does not, and this CR does not bring it in.

## evals/kit/dry_run.py

1. Docstring, `t3code-setup` and `t3code-clean` lines (lines 37-43). HEAD's wording kept, with this CR's own additions only: `; through start, CHANTIER = and chantier init with uv run --no-sync, --budget 30 for real-foreman and real-direct` on `t3code-setup`; the audit named as `uv sync --locked --check --project`, exit 0, then `uv run --no-sync --project` on `t3code-clean`. CR-557's additions (`thread:delegated-task`/`node:` keys, the brief line with no final period, `name no agent`, the left-out task) dropped.
2. End of `case_t3code_clean` (lines 2289-2392). HEAD's return shape kept (no `gone` block, no tasks-left-out check, no `thread:`/`node:`/brief-line text), with the return string naming the audit as `uv sync --locked --check`, exit 0, then `uv run --no-sync --project`. `case_audit_stack_merge` and `case_audit_cleanup` (CR-557's) dropped.

The conflict markers sat on CR-557-touched lines, so I did not pick a side: I rebuilt the file by a three-way text merge of this CR's original commit 701db8ef (made on a tree without CR-557) against its own parent 701db8ef^ and CR-561's head e3954e6e (`git merge-file`, no conflict), and wrote the result to the file. Every other hunk, including the CASES entry `audit-cost-no-uv`, `audit_documented` as two commands, the setup-case assertions (`setup_started`/`setup_checks`, `OPEN_BUDGETS`, the `CHANTIER =` and `chantier init` checks) and the `RECORDER`/shim code, comes through that merge unchanged from 701db8ef.

Checks of the resolution:
- No `audit-stack-merge`, `audit-cleanup`, `case_audit_stack_merge`, `case_audit_cleanup`, `gone` block, `name no agent` or `thread:delegated-task` in the file.
- `git diff 701db8ef -- evals/kit/dry_run.py` shows only CR-561's lines (the cleanup harness changes).
- `git diff --stat origin/chantier/batch-33/cr-561-end-of-batch-cleanup-runs-from-pause-and HEAD`: the same 8 files (README, 4 runbooks, audit.py, dry_run.py, setup.py), 353 insertions, 60 deletions, the same figures as 701db8ef's own diff; no CR-557 text in audit.py, README, the runbooks or setup.py.
- The file has no BOM and LF endings, as before.

## Fast gate

Command, in the worktree, NO_COLOR unset: `uv run --locked python evals/kit/dry_run.py`

Result: exit 0, `dry run: 32 of 32 cases as expected` (took 343 s); no failing lines. This base's list is 32 cases (CR-557's two are not in it).

`just check` was not run here (the task named the dry run as the fast gate); the Driver's pre-push `just check` and `just eval-dry-run` at the rebased head still owe their run.
