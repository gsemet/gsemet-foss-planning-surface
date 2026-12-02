# CR-562 conflicts

Rebase of 701db8ef onto 3ea99091 (one commit, now ae0e70f9). One file conflicted: `evals/kit/dry_run.py`, two hunks. Every other file applied cleanly.

## Hunk 1: module docstring, the `t3code-setup` and `t3code-clean` case lines
- Base (CR-557): `t3code-clean` gained the store ids (`thread:delegated-task:<key>` in the log, `node:delegated-task:<key>` in the store, the CR Driver's brief line with no final period), no `name no agent` line, a task left out of the store fails the found check; audit run as `uv run --locked --project`.
- This CR: `t3code-setup` gained "through `start`, `CHANTIER =` and `chantier init` with `uv run --no-sync`, `--budget 30` ..."; `t3code-clean` named the audit as `uv sync --locked --check --project`, exit 0, then `uv run --no-sync --project`.
- Kept both: this CR's `t3code-setup` line whole; the base's `t3code-clean` line whole, with only its audit form replaced by this CR's.

## Hunk 2: end of `case_t3code_clean` (return string)
- Base: the "task left out of the store" check (`batch.missing`, `audit_t3_process`), the return string for it, then the new `case_audit_stack_merge` and `case_audit_cleanup` (all kept as the base has them).
- This CR: only a changed return string (`uv sync --locked --check`, exit 0, then `uv run --no-sync --project`).
- Kept the base's whole block (check and the two cases) and put this CR's audit form into its return string; the base's wording after it (Driver tasks with `thread:`/`node:`, workers, judge, left-out task) stays.
- `audit_documented` (this CR's check + `uv run --no-sync`), `audit_t3_process` (base) and the `audit-cost-no-uv` case merged by git with no conflict; no uvx refresh anywhere.

BOM: `dry_run.py` starts with `"""`, as before; the worktree copy keeps its CRLF working form (autocrlf), the blob is LF.

## Fast gate
Command: `uv run --locked python evals/kit/dry_run.py` (NO_COLOR unset, from the worktree, 8 min 38 s). Result: exit 0, `dry run: 34 of 34 cases as expected` (t3code-setup, t3code-clean, audit-stack-merge, audit-cleanup and audit-cost-no-uv among them). `just check` not run, as told.

`git rebase --continue` run (GIT_EDITOR=true): rebased, head ae0e70f9, tree clean.
