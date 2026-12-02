# Round 2, set D (docs)

Files touched: `evals/README.md`, `evals/SCORECARD.md`, `evals/{real-foreman,real-direct,full,claude-planted}/RUNBOOK.md`. `CONTRIBUTING.md` needed no change (it names no audit command). Built on round 1's uncommitted changes; nothing committed.

## Checklist

1. done: one audit command, `uv run --locked --project <this checkout> python evals/kit/audit.py <workspace> [--sandbox]`, for both hosts in the README ("The audit" and "The steps" step 4), the `kit/audit.py` row of the kit table (Copilot's runbook keeps its own line), and the real-foreman, real-direct, full and claude-planted runbooks. The `--no-project` forms remain only for setup.py, sandbox.py, merge, copilot_models.py and the Copilot and ticket-summary runbooks (grep: no `--no-project ... audit` left in evals/**/*.md or CONTRIBUTING.md).
2. done: SCORECARD's T3 Code note says J1 fails as on Claude for a `delegate_task` task whose first prompt names no `chantier <role>` (agent-type half `not seen`), J17 `not seen` for a task (no plugin agent file; native subagents keep the row), C10 and J29 by hand, J15 `not seen` when no send is refused. The README's "It scores a T3 Code run as a Claude Desktop one" now adds "but for the rows SCORECARD.md names" with that list; no runbook says otherwise (grep checked).
3. done: the README's `kit/dry_run.py` row names the five cases `t3code-setup`, `t3code-clean`, `t3code-host-mismatch`, `t3code-force-push`, `t3code-store-unreadable`, each with what it covers.

## Gates

- `just check`: pass (3395 passed, 39 skipped; release-notes ok).

## Hand-over

- The SCORECARD note's J1/J17 wording follows the round's brief; if the sibling's `audit.py` change marks them differently, the note follows the code.
