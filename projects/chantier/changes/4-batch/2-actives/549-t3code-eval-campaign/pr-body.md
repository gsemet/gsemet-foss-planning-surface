## Summary

The eval kit could start a campaign only from a Claude Desktop Code session (or the Copilot app), and a Foreman campaign only at the desk. This PR lets the same campaigns run from T3 Code, and makes a T3 Code run worth the same as a Claude Desktop run: `setup.py` takes a host, `audit.py` reads a T3 Code run's transcripts through T3 Code's own store and fills the same checks, rails and scorecard, and the runbooks and the evals README say, for each host-specific step, what to do on each host. The campaigns ported are `full`, `real-foreman`, `real-direct` and `claude-planted`; `ticket-summary` and `copilot` are left as they are. The PR does not run a campaign: the proving run (`real-foreman`, stack mode) is a separate act after the merge.

## Deliverables

How a T3 Code run is set up, audited and judged (the audit imports the one reader of T3 Code's store that the CLI already has; nothing under the CLI's `src/` changes):

```mermaid
flowchart LR
  setup["setup.py --host t3code"] --> rec["workspace.run.json (host t3code)"]
  setup --> set[".claude/settings.local.json (no set_monitor rule)"]
  run["T3 Code run: operator thread, Foreman, Drivers"] --> batch["batch.json (host t3code)"]
  rec --> audit
  batch --> audit["audit.py (uv run --locked --project)"]
  store["T3 Code store (read-only)"] --> reader["chantier.costs.t3code: open_store, T3Store"]
  reader --> audit
  audit --> score["same checks, rails and scorecard as Claude"]
  audit --> mismatch["host mismatch = failed check"]
  audit --> unreadable["unreadable store = exit 1, cause, no green audit"]
```

The command forms, per host:

| Step | Claude Desktop (unchanged) | T3 Code |
| --- | --- | --- |
| Setup | `uv run --no-project python evals/kit/setup.py <campaign> <workspace>` | same, with `--host t3code` (`full`, `real-foreman`, `real-direct`, `claude-planted`; `ticket-summary` and `copilot` refuse it in one line) |
| Prompt line | `/chantier:chief-of-staff …` | "Invoke the skill `chantier:chief-of-staff` with the argument `foreman` and follow the runbook at <path>…" |
| Audit | `uv run --locked --project <checkout> python evals/kit/audit.py …` (was `--no-project`) | the same command |
| Operator, Foreman, preparation, limits | typed at the desk | launched and run by the Chief of Staff on the owner's yes, unattended, remotely included |

Choices made: the T3 Code audit reads each agent's role from the first prompt after T3 Code's prefix (the store has no role field); it counts the steering session once when two recorded ids resolve to one transcript; a thread on a provider other than Claude is a failed check with its cause, never a silent skip; a check that reads a Claude-only fact (the agent type, the agent file's window) is reported `not seen` with its reason, never passed vacuously.

## Blast radius

Grade: 1. The change is the eval kit and its documents; no CLI file, card or test changes, and the default Claude and Copilot paths of `setup.py` and `audit.py` keep their output (the dry run's existing cases pass unchanged). A plain `git revert` restores the previous kit.

## Autonomous decisions

- The documented audit command for the Claude and T3 Code campaigns is one form, `uv run --locked --project <checkout> python evals/kit/audit.py …`, with `--locked` as the dry run and the situation quiz have it, so the command fails instead of re-locking the checkout during an eval. The Copilot form is unchanged.
- J17 (the agent file's context window) is reported `not seen`, with its reason, for a T3 Code task, which runs no plugin agent file; native `chantier:` subagents keep their J17 check. A T3 Code task whose first prompt names no `chantier <role>` fails J1, as it does on Claude.
- The exact wording of the prompt line that starts the operator's skill on T3 Code is a proposal; the proving run fixes the form.

## Known gaps

- **UNVERIFIED:** every T3 Code host row the port relies on for a run (`start-foreman`, `run-watcher`, `message-session`, folder trust, the settings file, `allow-rules`) is `untested`; the first run puts them to the test and marks them in its own report PR.
- **UNVERIFIED:** the form of the prompt that starts the operator's skill on T3 Code, and whether T3 Code's Claude provider reads the workspace's `.claude/settings.local.json`; proved by the first run.
- The T3 Code equivalent of Claude Desktop's Auto-fix is unknown; the runbooks say so and the run records what it saw.
- On T3 Code, J29 and C10 stay `by hand` and J15 is `not seen` (no Claude Code counterpart to read).
- The `claude-planted` runbook does not restate what a complete run is; its change request that is meant to end in the trash makes a Claude Desktop run on it incomplete by design, as before.
- When two steering ids share one transcript, the audit keeps the earliest start time; a tied task not reached from a steering thread has no parent and fails J2.

<details>
<summary>Details</summary>

## Changes

- `evals/kit/setup.py`: `--host claude|t3code`, defaulting to the campaign's own; the host goes in the run record, the summary and the prompt line; on `t3code` the settings carry the same allow rules and `CHANTIER_CONFIG_HOME` (and `claude-planted`'s `PATH`), without the Claude Desktop monitor rule.
- `evals/kit/audit.py`: a T3 Code loader (steering transcripts by T3 thread id or session id, deduped; Drivers and workers by the batch's `agent` events and the store's task and child threads, recursively; native subagents as before), the T3 prompt prefix stripped on `t3code` only, the host-match check, models and run table for `t3code`, an unreadable store exits non-zero with its cause; the import of the store reader is lazy, so a Claude run audited from the old `--no-project` form and the behaviour measure's `import audit` keep working.
- `evals/kit/dry_run.py`: a staged T3 store and transcripts, and the cases `t3code-setup`, `t3code-clean`, `t3code-host-mismatch`, `t3code-force-push` and `t3code-store-unreadable`.
- `evals/README.md`, the four runbooks, `evals/SCORECARD.md`, `CONTRIBUTING.md`: a step per host, the preparation and the launch condition on T3 Code, the operator's rules, spend, how an unattended stop reaches the owner, the verdict, the report and the host-rows section.

## Human decisions

- A T3 Code run proves the same as a Claude Desktop run, with the full audit, the judge and the cost; both hosts stay supported, a step per host in each runbook, the report naming its host.
- The operator does everything on the sandbox alone, as on Claude Desktop; the opening budget is $20, one raise to $30, then a later budget ask drops the change to the trash; a run may go unattended and stops by itself.
- A run counts toward a release only if it is complete and passes; a change dropped to the trash after a second budget ask makes it incomplete; a judge row `not run` does not.
- The audit runs in the project's own environment and reuses the CLI's T3 Code store reader; it carries no second copy.
- The owner's yes to launch covers the whole preparation, the sandbox reset included, on the named eval sandbox only; the main checkout does not change during a run.
- `ticket-summary` is not ported; the report and claims files keep the names `main` has today.

## Impacts

Maintainers can start and audit an eval campaign from T3 Code. Nothing changes for a Claude Desktop run except that the runbooks gained a T3 Code column and the audit command of `full` and `claude-planted` gained its `uv` line. No visual change.

## Test plan

- [x] New or changed tests (they fail on the previous code): the dry run's five `t3code` cases (`t3code-setup`, `t3code-clean`, `t3code-host-mismatch`, `t3code-force-push`, `t3code-store-unreadable`); no test under `tests/` and no CLI file changed
- [x] Local gates at `5207dfd`: `just check` pass; `just eval-dry-run` pass, 31 of 31 cases; the long gate `just scenario` on Windows pass
- [x] Evidence: read-only trial of the new audit on a real T3 Code batch at `5207dfd`: with `uv run --locked --project . python evals/kit/audit.py` on a copy of a running batch's record and its transcripts, both recorded steering ids are found, the 41 agents the log names are all found through the store (114 tasks walked, 144 native subagents read), no "Not audited" line; exit 1 on the batch's own findings (it is still running, the staging sits in a planning repository) and on five role-less tasks (J1)
- [x] Review: approved at `5207dfd` (recorded at the round's tree, committed as `5207dfd`)
- [x] Verified at `5207dfd`
- [x] CI green at `5207dfd`: `just check` on macOS, Ubuntu and Windows, `just eval-dry-run` and `just scenario` on Ubuntu, all pass

## Internal references

CR-549 t3code-eval-campaign (batch-33). Spec and answers in the CR's folder; investigation `work/investigator/investigation.md`; coder reports `work/coder/r1-A.md`, `r1-B.md`, `r1-C.md`, `r1-D.md`.

</details>
