## Summary

The scripted scenario (`just scenario`, the long gate) builds its own world for each unit by copying the developer's environment and removing the host variables it must not inherit. It removed the GitHub Copilot session variable but not `T3CODE_THREAD_ID`. Run from a T3 Code session, the world therefore still looked like a T3 Code thread, and the check "preflight refuses Claude in VS Code (P1)" in the `parallel` unit failed: preflight answered `P1 ok host is a T3 Code thread` instead of refusing. Eight of the nine units passed and 310 of the 312 checks of `parallel`; only that one check (two counted lines) was red, on Windows, at `5776b305`. The scenario now removes `T3CODE_THREAD_ID` as well, so the long gate gives the same result from any host.

## Deliverables

One line of the scenario's world setup (`scenario/run_scenario.py`, `World.__init__`):

```python
for var in ("CHANTIER_ROOT", "CHANTIER_BATCH", "CHANTIER_PLUGIN_ROOT",
            "COPILOT_AGENT_SESSION_ID", "T3CODE_THREAD_ID"):
    self.env.pop(var, None)
```

Why it matters: the host is detected in this order, so a leaked T3 Code variable wins over the entry point the check sets.

| `CHANTIER_HOST` | `T3CODE_THREAD_ID` | `CLAUDE_CODE_ENTRYPOINT` | host detected before | host detected now (world) |
| --- | --- | --- | --- | --- |
| empty | inherited from the session | `claude-vscode` | `t3code` (P1 passes: check red) | `claude` (P1 fails as the check expects) |

## Blast radius

Grade: 1

A test-harness change only: nothing the CLI, the cards or the plugin ship is touched. A plain `git revert` restores the previous behaviour.

## Autonomous decisions

- The long gate is not run again at this head: the batch's stack waiver for this change names the stack's top gate as its proof. The `parallel` unit, the only one that failed, was re-run alone under the same T3 Code session (see Test plan).

## Known gaps

- No full `just scenario` at this head: waived for this change request by the batch's stack rule; the stack's top gate covers it.

<details>
<summary>Details</summary>

## Changes

- `scenario/run_scenario.py`: `T3CODE_THREAD_ID` joins the variables removed from each scenario world's environment.

## Impacts

No visual change. A developer or a maintainer running `just scenario` from a T3 Code session now gets the same result as from any other host.

## Test plan

- [x] No behaviour change in the product: the fix is in the scenario's own setup
- [x] Local gates at `0ba8328`: `just check` pass (2970 passed, 19 skipped); `just scenario --unit parallel` under a T3 Code session: 311/311 checks, on the identical uncommitted diff
- [x] Evidence: before at `5776b30` (red long gate, `parallel` 310/312), after at `0ba8328` (`parallel` 311/311)
- [x] Review: approved at `5776b30` on the uncommitted diff, committed unchanged as `0ba8328`
- [x] Verified at `0ba8328`
- [x] CI green at `0ba8328` (`gh pr checks 497`: just check on ubuntu, macos and windows, just scenario and just eval-dry-run on ubuntu, all pass)

## Internal references

CR-527 windows-long-gate-on-main-after-any-cr-leaves-a-batch; red gate log `work/gates/20261201-205124.log`; round report `work/coder/r1.md`.

</details>
