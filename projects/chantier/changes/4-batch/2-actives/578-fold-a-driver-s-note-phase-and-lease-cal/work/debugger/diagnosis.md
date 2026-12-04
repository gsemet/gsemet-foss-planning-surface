# surface-board red at 97fcbb6: caused by this change (stale scenario expectation, not a flake)

## Cause
The failing check wants `rows[CR-101]["phase"] == "coder r1"`; the log's read data holds `"CI"`.
`remote_board` runs `driver_round` for CR-101 (`scenario/run_scenario.py` 1066-1071): `round`, commit,
`gate`, raw git push, `ship <cr> <link> --lease 1`. At the head, `ship` calls `record_own_phase(..., "ci")`
(`commands/delivery.py`), so the phase is `ci`, shown as `CI`. That is the specified behaviour
(03-change-spec.md section 1: `ship` records `ci`). The scenario's expectation was not updated.

`gate` is not involved here: the harness calls it with no `--lease`, so it records no phase.
`push` is not involved: the scenario pushes with plain git.
The other three parts of the same condition hold in the log's data (CR-102 `waits for the user`,
CR-103 phase none and the only `next_to_start`).

## Proof
Reproduction (from the worktree; BASE = `git archive 1e2d475 skills agents com.github.copilot
.claude-plugin pyproject.toml hooks config` extracted to an empty folder, removed after the run):

    uv run --no-sync --project <worktree> python <this folder>/probe.py <worktree> [BASE/skills/chantier]

| CLI | after round | after gate | after ship |
|---|---|---|---|
| head 97fcbb6 | coder | coder | ci |
| base 1e2d475 | coder | coder | coder |

The probe replays the case's setup with two CRs, not the whole unit; the unit was not rerun.

## Place to fix
`scenario/run_scenario.py` about line 4312-4317, in `remote_board`: the expected value of `rows[one]["phase"]`
becomes `"CI"`, and the check's name says `CI` instead of `coder r1`. No CLI change. `coder r1` after
`round` stays covered by the check at line 1351. Then the long gate is owed again at the new head.
