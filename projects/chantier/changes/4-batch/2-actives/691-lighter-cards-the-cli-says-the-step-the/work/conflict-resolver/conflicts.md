# CR-691 rebase of 3c4b94e onto CR-690 (f3b8c68)
result: done, new head af47f2abb66148bad61a20171dc9956d12e9a521 (not pushed)
gate: `just check-changed origin/chantier/batch-37/cr-690-cost-scorecard-targets-calls-per-driver-`: pass (lint, 714 tests in 49 files, release notes)
also: test_brief_bytes.py, test_help_topics.py, test_cr_path.py: 55 passed; no ceiling raised
open: none

## Hunks (skills/chantier/scripts/cli/src/chantier/commands/context_size.py, the only conflicted file)

1. Imports: union. Base's `observation`, `places`, `CR_DRIVER`, `KIND_ROLES`; CR-691's `AT_MAXIMUM_*`, `OrderRecord`.
2. `limits_text`: base's signature (`cr: CrEntry | None`, for a Driver elsewhere) and its `role, rec` line, with CR-691's `_past_maximum` above it. The step is appended from `rec`, so a Driver elsewhere past the maximum gets its own CR's step and lease.

## Checks against the new base

- Shape table: the parser of the new base and `TABLE` in `test_cli_shape.py` are identical (67 lines each, no new option or choice). No edit.
- Driver briefs, claude host, bytes (base cards, then new head): cr-driver 8297 -> 8055; pruning-driver 11191 -> 11229; release-driver 7980 -> 7860; stack-driver 7982 -> 7849; qa-driver 3445 -> 3355. Same figures as `work/pr-body.md`. Base measured by restoring the five base cards in the worktree for one test run, then restoring HEAD's.
- `scenario/run_scenario.py` merged with no conflict and parses; the scenario itself was not run.

## To note

- Spec section 1 says the step never appears on T3 Code and Copilot. With the base's sent size (a Driver on another machine), a measured size past the maximum gets the step whatever the batch's host. This follows "only when measured"; no test of this rebase covers the step's text on that path (`test_driver_elsewhere_cost.py` checks `maximum reached` only).
