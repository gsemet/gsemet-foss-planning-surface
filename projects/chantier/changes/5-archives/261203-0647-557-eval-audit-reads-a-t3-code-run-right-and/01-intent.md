# Eval audit reads a T3 Code run right and runs without a venv rebuild

The eval audit and kit report wrong failures and cannot always run. Eval run 6 (real-foreman, T3 Code, 2026-12-02) failed 13 checks; several are the kit's own misreadings, and the run cannot count toward a release until the audit reads the run right.

Fix, all under `evals/` (the kit, README, RUNBOOKs, sandbox rules):
1. The check "the agents the batch's log records are found through T3 Code's store" compares the log's `thread:delegated-task:` ids with the store's `node:delegated-task:` ids and finds none. Resolve one to the other. The "agent events that name no agent" are `agents set <x> -` clears and are not agents: skip them.
2. J5: a merged PR whose base is another batch PR's head branch, merged in one stack merge into the default branch, is right. Read the stack merge, not the PR's base alone (same finding as run 4).
3. J14: the audit looks for `git worktree remove` in the steering transcripts, but AGENTS.md gives the cleanup to the CLI. Read the CLI's cleanup lines or the end state of the merged CRs' worktrees.
4. The audit's `## Cost` section calls the CLI through `uv run --locked`, which tries to rebuild the checkout's venv and fails (os error 32) when the venv's `chantier.exe` is held. Call the CLI the way the run does, in-process or with `--no-sync`; the audit command in the README and the RUNBOOKs says so.
5. J1 matches the brief line with a final period; accept the line without it.
6. The sandbox's `ci` workflow gets a `workflow_dispatch` trigger, and the sandbox rules say a run can be started on a head that has no check (GitHub Actions incident of run 6).
7. The setup step names the stale uvx build: uvx caches the checkout build by version, so after a code change without a version bump the operator fails with `unknown field commands`. The runbook's setup says how to refresh it before the operator starts, without touching the main checkout's files.
8. The real-foreman runbook's T3 Code budget: run 6 needed $30 for 5 CRs (run 4: $9.88); the opening budget on T3 Code is $30, the table says so.

`just eval-dry-run` owed.
