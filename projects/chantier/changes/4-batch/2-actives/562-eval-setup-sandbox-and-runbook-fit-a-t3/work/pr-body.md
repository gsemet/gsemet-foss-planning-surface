## Summary

A T3 Code eval run could not be audited or priced without improvised steps: the audit's `## Cost` section and its start command went through `uv run --locked`, which tries to rebuild the checkout's virtual environment and fails with `os error 32` when that environment's `chantier.exe` is held by a running process; the T3 Code budget the campaign text gave ($20, raise to $30) was lower than what the last T3 Code run needed ($30 for five change requests); and the runbooks said nothing about a pull request head that GitHub Actions never gave a check. This change fixes the three, so the next T3 Code run starts, is audited and is priced with no step the operator must invent.

## Deliverables

The audit's start and its cost call, before and after:

| | Start command | `## Cost` section |
|---|---|---|
| before | `uv run --locked --project <checkout> python evals/kit/audit.py …` | `uv run --locked --project <checkout> chantier cost` |
| after (Claude, T3 Code) | `uv sync --locked --check --project <checkout>` (must exit 0), then `uv run --no-sync --project <checkout> python evals/kit/audit.py …` | `python -m chantier cost`, a child of the audit's own interpreter: no `uv`, no rebuild |
| after (Copilot) | unchanged (`--no-project`) | unchanged (`uv run --locked --project <checkout> chantier cost`) |

```mermaid
flowchart LR
  A["audit.py"] -->|"host: claude / t3code"| C["sys.executable -m chantier cost"]
  A -->|"host: copilot"| U["uv run --locked --project … chantier cost"]
  S["uv sync --locked --check"] -->|"exit 0"| A
  S -->|"non-zero: outdated environment"| X["stop, said in the report"]
```

The T3 Code budget, which the setup step prints and the campaign text now names: opening budget $30, one raise to $45 on the first `budget:` ask (`order budget --note 45`), a second ask drops the change request that asked (`order drop CR-<n> --note trash`) and the run is then incomplete. Other hosts keep $20 and $30.

Choices: the audit's cost call is a child process of its own interpreter, not a `uv` call, so it needs no environment rebuild; the sync check is a separate documented stop, and who syncs is left to the project's own rule. The kit's `CHANTIER =` line and its own `chantier init` call use `uv run --no-sync` for the same reason.

Proofs on a Windows machine (uv 0.13.6):

- `uv sync --locked --check --project <checkout>` exits 0 on a synced checkout (at `36f7d4b`: `Would make no changes`, `exit=0`, work/verifier/evidence/proof-b-run-36f7d4b.txt) and exits 1 on one made outdated by a changed pin in a scratch copy (carried from `b9f95b2`, on the head before the restack: the restack touches neither the lock nor the check).
- The two documented audit commands, with the environment's `chantier.exe` held open by another process (a no-sharing open from a second process was refused), print a `## Cost` figure at `36f7d4b` (work/verifier/evidence/proof-b-run-36f7d4b.txt: `exit=0`, `batch-01: $0.001 over 90 model calls`); on the head before the restack the old one-command form failed with `os error 32` in the same setup (carried from `b9f95b2`: the move did not touch that half).

## Blast radius

Grade: 1

Only the eval kit (`evals/kit/`) and the eval documentation change; no CLI source, role card, hook or version. A plain `git revert` restores the previous commands and text.

## Autonomous decisions

- The dry-run case for the audit's cost call records the `subprocess.run` argument lists of the audit in its own process, besides the `uv` shim's log: on Windows a `uv.cmd` shim is not found by a bare `uv` argument, so the shim log alone could not catch a regression to a `uv` call.
- On Copilot the audit keeps its `uv run --locked` call, with `uv` resolved by `shutil.which` (as the sandbox helper resolves `gh`) so that a `.cmd` launcher on Windows is found.

## Known gaps

- A stale `uvx` build by version remains, not fixed here: uvx caches this checkout's build by version, so a code change with no version bump gives `unknown field commands` at the first CLI call, which stops the run as before. `uvx --refresh`, `--refresh-package` and `--reinstall` do not rebuild a local source whose version is unchanged on this machine; the remedy is its own item, and the cache is handled by hand before a run.
- The sandbox's `ci` workflow and a head that GitHub Actions never gave a check are not changed: the runbooks only say to wait, say so in the report and, past one hour, stop the run and tell the owner. No workflow is dispatched.
- The scenario is red at this head, in its `direct` unit only (3 checks of 87: `close` exits 2, a Driver that still runs, the unit does not run to its end), on CI (ubuntu) and in the local long gate on Windows. The same 3 checks are red on the change below this one, whose own fix is not in this branch yet; this change touches no file the scenario reads, and the scenario is expected green once this branch is restacked on that fix. The other eight units pass locally (parallel, stack, release, gates, series-deps, surface-board, qa-driver, gitlab).
- Nothing was run against a real T3 Code campaign; the dry run (`just eval-dry-run`) stages the T3 Code batch.

<details>
<summary>Details</summary>

## Changes

- `evals/kit/audit.py`: `cost_call(host, batch, *flags)` picks the cost command by the batch's recorded host, `cost_run` and `real_cost` take the host; the docstring and the T3 Code reader's error text name the two-command start.
- `evals/kit/setup.py`: `open_lines` takes the host and prints `--budget 30` (`--budget 30 --direct`) for `real-foreman` and `real-direct` on T3 Code; the `CHANTIER =` summary line and setup's own `chantier init` use `uv run --no-sync`.
- `evals/kit/dry_run.py`: a new case `audit-cost-no-uv` (documents the held executable, the `uv` shim, the recorded argument lists, a failing child, the Copilot call); `audit_documented` runs the two commands; the setup cases assert the `CHANTIER =` line, `chantier init` and the `open` budgets.
- `evals/README.md`, `evals/full/RUNBOOK.md`, `evals/real-foreman/RUNBOOK.md`, `evals/real-direct/RUNBOOK.md`, `evals/claude-planted/RUNBOOK.md`: the audit start, the T3 Code budget, and the rule for a head with no check.

## Impacts

The audit's start is two commands on Claude and T3 Code; the T3 Code opening budget is $30. No visual change.

## Test plan

- [x] New or changed tests: `audit-cost-no-uv` and the extended setup and `t3code-clean` cases of the eval dry run pass at `36f7d4b` (work/verifier/evidence/eval-dry-run-36f7d4b.txt); the argument check of `audit-cost-no-uv` was shown to fail on a `uv run` cost call (a temporary change of `cost_call`, on the head before the restack, carried from `b9f95b2`: the move kept the CR's lines of `cost_call` and of that check)
- [x] Local gates at `36f7d4b`: `just check` pass (work/scratch/cr-check-36f7d4b.log), `just eval-dry-run` pass (34 of 34 cases, work/scratch/cr-eval-dry-run-36f7d4b.log)
- [x] Evidence: the two proofs above, on a Windows machine, at `36f7d4b` (the failing-environment half carried from `b9f95b2`, the head before the restack)
- [x] Review: approved at `36f7d4b` (the move b9f95b2..36f7d4b, conflict, inspector approved)
- [x] Verified at `36f7d4b` (work/verify.md)
- [ ] CI green at `36f7d4b`: CI at `36f7d4b` has not run yet (its five checks are in progress, no result); carried from `b9f95b2`: four checks passed there (`just check` on ubuntu, macos and windows, `just eval-dry-run`) and `just scenario (ubuntu-latest)` was red in its `direct` unit only (see Known gaps), so CI is not green

## Internal references

CR-562 eval-setup-sandbox-and-runbook-fit-a-t3-code-run

</details>
