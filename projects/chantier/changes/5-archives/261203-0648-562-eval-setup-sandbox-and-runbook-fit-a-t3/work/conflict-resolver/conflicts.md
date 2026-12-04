# Conflicts: CR-562 rebased onto CR-561's head 4fd8da4

Rebase `git rebase --onto 4fd8da44 e3954e6e`: CR-562's own commit b9f95b2 replayed as 36f7d4b on 4fd8da4.
Only `evals/kit/dry_run.py` conflicted; the other seven files (README, the runbooks, `audit.py`, `setup.py`)
merged cleanly. Git merged `audit_documented` (CR-562's `uv sync --locked --check` then `uv run --no-sync`)
and the `CASES` and `FUNCTIONS` lists (CR-561's `audit-stack-merge` and `audit-cleanup`, CR-562's
`audit-cost-no-uv`) without a conflict.

## Hunk 1: the module docstring's `t3code-setup` and `t3code-clean` lines

- `t3code-setup`: CR-562's line kept (HEAD's line plus `through start, CHANTIER = and chantier init with
  uv run --no-sync, --budget 30 for real-foreman and real-direct`); HEAD had nothing else.
- `t3code-clean`: the two lines merged into one: CR-561's (HEAD's) checks kept (the `thread:`/`node:` task keys,
  the CR Driver's brief line with no final period, no `name no agent` line, a task left out of the store
  fails the found check), with CR-562's audit command (`uv sync --locked --check --project`, exit 0, then
  `uv run --no-sync --project`) in place of `uv run --locked --project`.

## Hunk 2: the end of `case_t3code_clean`, and the two new cases after it

- HEAD's side kept whole: the missing-from-store check at the end of `case_t3code_clean`, and CR-561's
  `case_audit_stack_merge` and `case_audit_cleanup`, which the merged `FUNCTIONS` names.
- In the return line, the audit command is CR-562's wording: `audit (uv sync --locked --check, exit 0,
  then uv run --no-sync --project)` in place of `audit (uv run --locked --project)`, since the case now calls
  the merged `audit_documented`, which runs those two commands. The rest of HEAD's line (the `thread:`/`node:`
  keys, the brief line, the task left out) stays.
- CR-562's shorter return line dropped: HEAD's longer one already says everything it said.

The file kept its encoding (no BOM, as before the conflict); it compiles (`python -m py_compile`).

## Fast gate, in the worktree at 36f7d4b

- `just check`: pass (exit 0; 3590 passed, 39 skipped; release notes ok). Log: work/scratch/cr-check-36f7d4b.log
- `just eval-dry-run`: pass (exit 0; dry run: 34 of 34 cases as expected, `t3code-clean`, `audit-stack-merge`,
  `audit-cleanup` and `audit-cost-no-uv` included). Log: work/scratch/cr-eval-dry-run-36f7d4b.log
