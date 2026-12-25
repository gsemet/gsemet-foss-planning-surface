## Summary

A change request's Driver can work from another machine, but only the path where everything goes well held. This PR makes it hold when something goes wrong: several long gates want the same machine, the Board is away when a gate ends, the Driver is silent or only waiting, the clocks differ, or a worktree is left behind there. In each case the user and the steering session read what is true, and no gate result is lost.

## Deliverables

- **Long gates elsewhere** run `long_gate.parallel` at once on that machine, then in arrival order. A gate waits instead of being refused, and `gate --stop` works there. While one runs or waits, its command renews the lease every 5 minutes, and `status` says `gate running on <name>` or `gate queued on <name>`.
- **A result the Board did not get** is kept on the Driver's machine. `gate <cr> --resend --lease <n>` sends it, runs no gate, and the Board records each run once. Each gate run has its own id, even two within one second.
- **What `status` and `next --epoch` say** of a Driver elsewhere: working (`heard N min ago`), waiting for an answer, silent past its lease, and clocks more than 60 s apart.
- **A ready or blocked hand-back** from elsewhere wakes the steering session's watcher.
- **The end of a batch and `close`** print a `cleanup:` line with what is left on that machine, and no removal command when work there is not pushed.

```text
Driver's machine                         Board (main machine)
  gate begin  ------------------------->  checks, gives long_gate.parallel
  wait for a slot, run  --queued/running-> renews the lease (every 5 min)
  keep result, send end  -------------->  records once per run id
  (Board away: gate --resend later) ---->
```

## Blast radius

The change sits mostly on the path of a Driver on another machine; lease lines, the gate lock and queue, and `status` are shared code. A revert is possible; a result still kept on a second machine would then have to be run again.

Grade: 2

## Autonomous decisions

- A gate elsewhere that still waits for a slot is not stopped by `--stop`, as on the main machine: the Driver ends its `gate` command.
- The scenario unit `remote-driver` has a budget of 110 s instead of 90 s, for its two new cases.
- The hand-back's wake-up uses an existing `msg@1` journal line, so the published types do not change.
- Two scenario checks that failed by timing on a loaded machine are steadied here (the remote `status` comparison and the order of two waiting long gates); both failures reproduce without this change.

## Known gaps

- **UNVERIFIED:** no real second machine was used. A second clone on one machine, a stopped Board and test seams stand in for it, so a machine's sleep, a real network loss and real clock drift are not proved.
- Two other checks of the scenario's `gates` unit compare the recording order the same way and could fail by timing; not reproduced, left unchanged.
- Two gate runs within one second are proved by tests only: one command makes one run, so no real flow reaches that case.
- No before and after by a real run for a gate elsewhere, its kept result, `--resend` and the cleanup line: the second clone's worktree path was too long for Windows. Tests prove them, and the CI scenario also runs the gates and the resend; the cleanup line is proved by tests only.
- The local Windows long gate did not run at this head; the pull request on top of the stack owes it.
- The `delivery-time` help topic still gives the run id as `<yyyymmdd>-<hhmmss>-<pid>`; a gate run elsewhere also puts the fraction of the second in it.

<details>
<summary>Details</summary>

## Changes

- `clients/gate_step.py` (new): the gate on the Driver's machine, its slot and queue in the clone's `chantier/elsewhere/`, the lease renewal, the kept results and `--resend`.
- `commands/served_steps.py`: the Board begins a gate, records its end once per run id, and refuses a result whose lease was taken over.
- `core/environments.py`, `board/cli_run.py`: the time each machine and each CR there was last heard, and the clock difference.
- `status/away.py`, `core/lease_line.py` (new): the waiting, silent and lease lines.
- `commands/tidy.py`, `commands/closing.py`: the `cleanup:` lines.
- `scenario/run_scenario.py`: the remote case and the two timing fixes.
- The `remote-driver`, gate and lease topics, `CONSTITUTION.md`, `docs/gates.md`, `docs/server-api.md`, `scenario/README.md` and the protocol schema.

## Human decisions

- An unreachable Driver, a lease that lapses while it waits and clocks that differ are seen and said clearly.
- What holds when things go wrong is delivered after the path that works, on its own.

## Impacts

- A second gate on a Driver's machine now waits where it was refused.
- A client says its machine's UTC time with each command; every stamp and lease decision still uses the Board's clock.

## Test plan

- [x] New or changed tests
- [x] Long gate: `just scenario (ubuntu-latest)` green at `36e8427`; no local Windows run, another PR of the stack sits on this one
- [x] Evidence: before at `abae305`, after at `0a335d7`, carried to `36e8427` (the commit added since changes only the gate's run id); one id per gate run: before at `e2d6164`, after at `36e8427`
- [x] Review: approved at `36e8427` (carried from `d2f9bbc`)
- [x] Verified at `36e8427`
- [x] CI green at `36e8427`

</details>

## Internal references

CR-682, batch-37. Stacked on CR-687's branch.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
