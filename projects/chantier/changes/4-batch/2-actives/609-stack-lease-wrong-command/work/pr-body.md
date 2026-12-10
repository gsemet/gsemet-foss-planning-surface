## Summary

Two faults of the stack's lease, both seen in real stack batches. A command run on one change with the stack's lease number answered `claim lost: … stop now`, although nothing was lost. And a stack lease gone stale with nobody holding it needed a forced take-over; while the ended stack agent was still recorded, the advised `take stack --reclaim` was itself refused.

## Deliverables

- For a change in the stack's chain, `ship`, `gate`, `note`, `round`, `handback`, `phase`, `push`, `lease <cr> renew|hold`, `msg steering` and the release steps refuse the stack's number with a text of their own (exit 2, nothing recorded) that says it is the stack's and what to run. On a handed-back change, `round`, `handback` and `phase` still refuse on the change's status, as before. When the number was also that change's own ended lease, the text keeps the "stop" instruction for its former holder.
- `take stack` takes over a not confirmed stack lease with no `--reclaim` when no stack agent is recorded, and `agents set stack -` ends the stack lease whether it is live or not. A live lease is still refused.

## Blast radius

Several commands share the lease claim path; a plain revert restores the previous behaviour, and the record's format does not change.

Grade: 2

## Autonomous decisions

- The refusal's words live in a new module, `core/lease_stack.py`, because `core/leases.py` would have passed the 400-line limit.
- `next <cr> --lease` and `access <cr> --lease` answer the stack's number as the other commands do.
- A change's own lease that is not ended but not confirmed gets the same "its Driver runs it" ending as a live one.
- `push` keeps saying `pushed … but nothing was recorded` when the lease ends in the middle of a push.

## Known gaps

- `take stack` can now take over from a stack agent that was started but not yet recorded; its next command then reads `claim lost` and it stops.
- The `agents set` help still says `-` ends the unit's live lease; for the stack it now also ends a not confirmed one.

<details>
<summary>Details</summary>

## Changes

- `core/leases.py` and `core/lease_stack.py`: the refusal for a stack number on a change's command; the stale stack lease is returned with no `--reclaim`.
- `commands/agents.py`, `commands/driver.py`, `status/due.py`: the stack lease is ended on `agents set stack -`; the `lease:` line says `ship`, `gate` and `note` take no `--lease`, and the due lines name the route that runs.
- `commands/access.py` and `commands/next_advice.py` answer the stack's number the same way; `commands/push.py` keeps its "pushed, but nothing was recorded" line.
- Cards `stack-gate`, `stack-gate-t3code`, `lease`, `lease-steering` say the same.
- Size figures: `lease` 3052 to 3269, `stack-gate` 1477 to 1521, `stack-make` 3321 to 3365.

## Human decisions

- Both faults are corrected here: no forced take-over for a stale stack lease, and the refusal names the command to run.
- One refusal covers a number that is both the change's ended lease and the stack's live one, and `note` refuses as `ship` and `gate` do.
- Once the host shows the stack agent ended: `agents set stack -`, then `take stack`. `--reclaim` is only for a live lease, on the user's word.
- Only the stack lease changes; the other leases keep their rules.
- The risk of taking over a stack agent not yet recorded is accepted.

## Impacts

A stack run no longer reads a false "claim lost" on a change's command, and a stale stack lease no longer needs an answer from the user. `ship`, `gate` and `note` still do not accept the stack's number.

## Test plan

- [x] New or changed tests (they fail on the previous code)
- [ ] Local gates at `57d482a`: None: the PR's CI is the pre-push gate
- [x] Review: approved at `57d482a` (carried from `59ddceb`)
- [x] Verified at `57d482a`
- [x] CI green at `57d482a`

</details>

## Internal references

CR-609 "stack lease: a clear refusal, no forced take-over", batch-35. The pending `owed-local-long-gate` change edits the same two `stack-gate` topics and size figures: whichever lands second sets the figures again on the rebased head.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
