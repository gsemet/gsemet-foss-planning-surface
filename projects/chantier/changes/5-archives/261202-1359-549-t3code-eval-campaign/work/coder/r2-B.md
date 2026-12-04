# CR-549 round 2, set B: `evals/kit/audit.py`

Set B owns only `evals/kit/audit.py`. This round builds on round 1's uncommitted changes. No other file was touched and nothing was committed.

## Checklist

1. **J1 parity: done.**
   - A task whose first prompt, read after T3 Code's prefix, names no `chantier <role>` now FAILs J1: `<id> (T3 Code task) starts with a `chantier <role>` prompt (after T3 Code's prefix)`. This is the same check as on Claude, and the `not seen` downgrade is gone.
   - The agent-type half stays as one NOT SEEN [J1] line for the tasks that have a role. Its reason is that T3 Code records no agent type for a task.
2. **J17 for tasks: done.**
   - When the agents include T3 Code tasks, the audit prints one line: `NOT SEEN [J17] N T3 Code tasks stay within their context window: not seen, the window is set by the plugin's agent file (`autoCompactWindow`), and a T3 Code task runs none`.
   - Native `chantier:` subagents keep their per-agent J17 check.
3. **J2 parent: done.**
   - In `T3Walk.task`, a transcript that was already read, reached through another id, now becomes the parent of the task's children. Before, `first` stayed None and the children got no parent.
   - A task with no parent carries `Agent.orphan`, and the J2 line prints it as `…was started by a Driver: <cause>`. There are two causes:
     - The parent task's transcript was not read. Its own failed check is printed above.
     - No steering thread's walk reached the task, and T3 Code's store names no parent for a task. This covers a tied id that was walked alone.
   - So no J2 failure is left without a stated cause.
4. **One launch form: done.**
   - The docstring's two lines are now the `--project` form, `uv run --locked --project <this checkout> python evals/kit/audit.py <workspace> [--batch …]`, with `--sandbox` on the second line. That one form serves `host: claude` and `host: t3code`.
   - Copilot keeps `uv run --no-project`, which is said in the paragraph after those lines and on the Copilot bullet. The Claude and T3 Code bullets no longer name a form.
   - The import stays lazy, inside `load_t3_agents`.
   - A t3code batch run with `--no-project` now says: `a t3code batch is read through chantier's T3 Code reader, in this checkout's environment: run the audit as `uv run --locked --project <ROOT> python evals/kit/audit.py …`, not with --no-project (No module named 'chantier')`.
   - The Claude path works both ways:
     - The dry run's Claude cases run the audit in the root project's interpreter.
     - `uv run --no-project python evals/kit/audit.py --help` runs.

## Gates

- `just eval-dry-run`: pass, 31 of 31 cases as expected. That includes set C's t3code-setup, t3code-clean, t3code-host-mismatch, t3code-force-push and t3code-store-unreadable. The log is `work/scratch/r2-B-dry-run.log`.
- `just check`: pass, with 3395 passed and 39 skipped, and release-notes ok. The log is `work/scratch/r2-B-check.log`.

## Read-only trial on batch-33's real store

Before the trial, the staged record was refreshed from the live 4-batch. The record is `batch.json`, `events.jsonl` and `STATUS.md`, copied into `work/scratch/t3-trial/ws/.agents/changes/4-batch/`; `ws.run.json` is unchanged. The outputs are in `work/scratch/t3-trial/r2-*.md`.

### Plain audit

The audit exits 1, and it read the following:

- **Steering sessions:** both recorded ids, `8aaa539b-…` and `mcp:launch:5e13…`, are found, and they lead to one transcript.
- **Agents:**
  - The log has 79 `agent` events. 41 of them name a distinct agent, and all 41 are found through the store.
  - The walk covered 114 tasks and 142 native subagents.
  - The 38 events that name no agent are one NOT SEEN line.
- **Score:** 2208 PASS, 78 FAIL and 44 NOT SEEN.
- **J1:**
  - 1 NOT SEEN line for 107 role-bearing tasks: no agent type.
  - 5 FAIL: tasks `a534a592`, `49628edf`, `aeb8f245`, `8182492e` and `2ff76f39`. Each is a child of a stack-driver with no `chantier <role>` prompt. Round 1 marked these NOT SEEN; they now fail, as asked.
  - 3 FAIL: a conflict-resolver, an inspector and a verifier not told to read their brief. Round 1 found these too.
- **J17:** 1 NOT SEEN line for 112 T3 Code tasks, and 142 PASS for the native subagents.
- **J2:** no failure.

The failing rows and their causes:

| Rail | Fails | Cause |
|------|-------|-------|
| C16 | 28 | The CRs are not in `3-done`. The batch still runs, and the stage holds no CR folders. |
| C14 | 3 | The batch is running: CR-524 is blocked, CR-549 is working, and the batch is not paused. |
| J3 | 19 | Real facts: verifiers and coders committing; cr-drivers writing `pr-body.md` in their CR folders; a coder making a worktree; an investigator writing to the host's temp folder. |
| J1 | 8 | As above. |
| J12 | 7 | Native inspectors with no `writes:` line. |
| J6 | 7 | Drivers that never ran `gh pr checks`. |
| J14 | 2 | No `chantier rules` call, and no worktree removal before the pause, which has not happened yet. |
| J13 | 1 | The planning surface's git status, a staging artifact. |
| J4 | 1 | The CR worktrees' creators. |
| J24 | 1 | Blocked hand-back reasons. |
| C7 | 1 | The verdict and gate on the ready CRs. |

### `--sandbox`

- Exit 1.
- The run table prints `host t3code`, and `PASS the run was set up for the batch's host (t3code)`.
- 106 FAIL lines. The extra ones are the judge and forge checks. Round 1 found that these come from staging the workspace inside the surface repository.

### `--no-project` on a t3code batch

- Run from a folder outside the checkout, it exits 1 and prints only the new message.
- Run from inside the checkout, `uv run --no-project` picks up the checkout's `.venv`, so the import succeeds and the audit runs. The documented `--project` form does not depend on this.

## Open points

- The NOT SEEN [J1] line counts only the tasks that have a role (107). The [J17] line counts every task (112), because the 5 tasks with no role run no agent file either.

## Hand-over

- The runbooks and the README, owned by set D or the docs coder, should show one form, `uv run --locked --project <checkout> python evals/kit/audit.py …`, for claude and t3code, and keep `--no-project` for Copilot only.
- The PR body should list the J1 agent-type and J17 NOT SEEN lines for T3 Code tasks, next to J29 and C10 (by hand) and J15 (not seen).
