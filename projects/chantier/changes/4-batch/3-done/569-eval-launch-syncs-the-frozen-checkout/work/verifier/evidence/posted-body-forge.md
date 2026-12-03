## Summary

An evaluation run of chantier, launched from chantier's own checkout, could stall, test the wrong code and leave its sandbox behind. In the 2026-12-03 run the audit waited about 5 hours on a blocked environment sync, a cached `uvx` build served an older CLI than the commit under test, and a sentence meant for chantier's own checkout kept the sandbox's checkout from ever being fast-forwarded. This change fixes the launch instructions and the agent cards. No CLI code changes.

## Deliverables

A launch now has one more preparation step, on every host, before the operator (the session that plays the user in a run) starts:

```mermaid
flowchart TD
  H["checkout at the head under test, no tracked change"] --> S["sync, only with no process holding the environment"]
  S --> C["uv sync --locked --check exits 0"]
  C --> B["uvx --from the checkout serves that code"]
  B --> O["operator starts"]
  S -. "pending or failed" .-> X["operator does not start"]
  C -. "non-zero" .-> X
  B -. "non-zero" .-> X
```

| Trap in the run | Now |
| --- | --- |
| The sync was blocked at audit time, unattended | The sync happens at launch, while the user is there; a pending or failed sync stops the launch |
| A stale cached build served an older CLI | An inline `python -c` check passes only on the checkout's own source folder, or on a copy equal to it byte for byte |
| "The main checkout must not move" reached the sandbox's Foreman (the session that steers the run's batch) | The sentence names chantier's own checkout and goes only to the session steering a batch on chantier; any other checkout is still fast-forwarded |

The impactful choices: no process is stopped without the user's yes, the launch has no fallback (no cache cleaning, no other way to run the CLI), and the check is a command in the documentation rather than a script.

## Blast radius

Documentation, agent cards and text checks only; a plain `git revert` restores the previous instructions.

Grade: 1

## Autonomous decisions

- The scope is documentation, runbooks, cards and their text checks, with no CLI code: both traps are in what the sessions are told to do.
- The sync runs after the checkout is at the head under test and before the operator starts; a process is stopped only on the user's yes, by the session that started it, and that session starts its board and watcher again after.
- The rule on when a session may offer to stop its own board stays as it was: a launch needs no special case.
- The build check is an inline `python -c` command: no new script to maintain.
- The check accepts the checkout's own source folder or a byte-equal copy, whatever folder holds it: where the build lives depends on how it was built.
- The rule that chantier's sessions never run `uvx --from <checkout>` names this check as its one exception: it runs no chantier command.
- The command quotes the checkout path in both places: unquoted, it fails on a path with a space.
- The step about a board left from an earlier run gives the stop command itself, for the user to run by hand: the sync instructions give it for one kind of board only.
- The list of what the check does not cover also names a host that runs a copy of the plugin, which the check does not look at.
- The correction on the run report says "the CLI the run's sessions and board ran": the run's own setup and audit tools ran from the checkout. It also dates the stale build (15:59Z on 2026-12-02), so that the time is not read as the day of the correction.
- The size cap that a test puts on the start brief of the Chief of Staff (the agent that keeps the backlog and launches the work) goes from 9,400 to 9,600 bytes, to hold the longer sentence together with the words that `main` added to the same card meanwhile.

## Known gaps

- No real evaluation was launched with the new step, so stopping and restarting a board on the user's yes was not exercised: a new run is out of scope.
- The build check was run on Windows only (bash and PowerShell), not on macOS or Linux.
- Whether a host asks the user before running the check command is not known: no permission rule that chantier proposes covers it. A refusal stops the launch.
- A board that the launching session's watcher started runs detached, so stopping a background task does not stop it, although the instructions name that means (the sync instructions word it the same way). That board then stays running, and the launch waits.
- One sentence of the step about an earlier board reads badly ("as `sync-checkout.md` says how"): a wording defect, left as it is.
- In the correction on the run report, the parenthesis about the two commits keeps the agreed wording, which can be read the wrong way round: `882959a` is the commit before the rebase merge, and `55ae4bba` is the merged one.

<details>
<summary>Details</summary>

## Changes

- `evals/README.md`: the new preparation step (head, sync, processes, served build), the reworded "no board left running" step, the T3 Code launch, the staged campaign, and the operator's rule at a merge.
- The `real-foreman`, `real-direct`, `full`, `claude-planted` and `ticket-summary` runbooks point at the step.
- Cards: the Chief of Staff's sentence for an eval, the main-checkout steps, and the sync moments (also in the Claude Code host page's row for the sync's permission rule).
- `AGENTS.md` and `CONTRIBUTING.md`: the new sync moment and the one exception.
- `evals/results/real-foreman-2026-12-03-run7.md`: a dated correction note.
- Text checks: `test_card_homes.py`, the eval kit's `dry_run.py`, and the brief size cap in `test_brief_bytes.py`.

## Human decisions

- The user asked to fix what the failed evaluation run showed, and asked for the open points to be decided with the cautious default, without further questions.

## Impacts

Whoever launches an evaluation does one more step before the operator starts, and may be asked before a board or watcher is stopped. No visual change.

## Test plan

- [x] New or changed tests (they fail on the previous code): new text checks in `test_card_homes.py` and in the eval kit's dry run, run against the previous documents at `4e5c55f`, where they fail
- [x] Local gates at `7803b54`: `just check` (3676 passed, 39 skipped) and the long `scenario` gate on Windows pass; `just eval-dry-run` passed (34 of 34 cases) just before the last change, which touches one test file
- [x] Evidence: the build check as shipped, in a throwaway uv cache on a clone and on an export, in bash and PowerShell, at `7803b54`: it passes on both, and fails on a stale copy and on an extra file; before, at `4e5c55f`, the launch had no such step and the new text checks fail
- [x] Review: approved at `7803b54`
- [x] Verified at `7803b54`
- [x] CI green at `7803b54`

## Internal references

- CR-569 eval-launch-syncs-the-frozen-checkout

</details>

🤖 Generated with [Claude Code](https://claude.com/claude-code)

