## Summary

A measured eval run showed the agent that drives one change spending about 19 of its 61 model calls on bookkeeping alone: writing a note, recording the step it is on, and renewing its claim on the work. Each call reads the whole context again. The commands that agent already runs now record the step and renew or extend the claim, and one call can carry a note, with the record keeping the same facts.

## Deliverables

| Before, one call each | Now |
| --- | --- |
| `phase <cr> gate <name>`, then `gate <cr> <name> --lease <n>` | `gate` records `gate <name>` when the run starts or is queued |
| `phase <cr> pr`, then `push <cr> --lease <n>` | `push` records `pr` once the claim passes, before git runs |
| `phase <cr> ci`, then `ship <cr> <pr> --lease <n>` | `ship` records `ci` once the PR is recorded |
| `note <cr> "..."`, then `phase <cr> <next>` | `phase <cr> <next> --note "..."` |
| `phase ...` or `ship ...`, then `lease <unit> hold` | `phase ... --hold [N]`, `ship ... --hold [N]` (45 minutes by default, 1 to 90) |

```text
chantier phase <cr> verifier --note "inspector APPROVE at <sha>" --hold --lease <n>
```

- Every fold goes through the same claim check as the standalone command: a stale number exits 3 `claim lost` and records nothing; `--hold` without `--lease` exits 2.
- A phase is recorded only for the change's own claim while the change is live: stacking and QA agents' commands record none.
- The lease lines an agent reads no longer ask for a renewal at each wake: any command with `--lease` renews it.
- The one-line trigger of the `session-shell` help topic names command chaining and a leading assignment again.

Card bytes (LF), before at `71600ca`:

| File under `skills/chantier/references/` | Before | After |
| --- | ---: | ---: |
| cr-driver.md | 5,163 | 5,143 |
| concepts.md | 30,903 | 30,898 |
| foreman.md | 5,050 | 5,040 |
| griller-skill.md | 4,267 | 4,260 |
| qa-driver.md | 1,928 | 1,923 |
| release-driver.md | 4,847 | 4,822 |
| stack-driver.md | 5,451 | 5,400 |
| topics/ci-beside-gate-t3code.md | 2,461 | 2,473 |
| topics/ci-beside-gate.md | 2,059 | 2,071 |
| topics/ci-wait.md | 551 | 576 |
| topics/cr-prompt.md | 1,393 | 1,403 |
| topics/cr-review-step.md | 841 | 878 |
| topics/cr-ship.md | 3,142 | 3,201 |
| topics/lease.md | 1,427 | 1,386 |

## Blast radius

The CLI commands every driving agent runs, and the cards that tell it which to run. A wrong fold would leave a step or a lease unrecorded; a plain `git revert` restores the previous behaviour.

Grade: 2

## Autonomous decisions

- The QA driver's card changes only for the restored help trigger and the words cut to pay for it (its screenshot rule reworded); its lease routine stays as it was.
- The stack driver's long-wait line keeps `lease stack hold`: none of the commands it waits on takes `--hold` for the stack's claim.
- The `session-shell` trigger words were restored and paid for by cuts in the same cards, so no start text goes past its budget.
- The size caps of seven help topics are raised by a few bytes each, for the `--lease`, `--hold` and restored trigger words; the cards together are no larger, and no agent's start text grows.
- The gate checklist line in a driving agent's start facts now carries `--lease <n>`, so copying it records the step.

## Known gaps

- The measure of the change (an agent under 25 chantier commands and about 40 model calls) is not proven here: it is read in the cost eval run that follows this set of changes.
- One line of the shipping help topic still shows `ship <cr> <pr link>` without `--lease`; copied as is on a claimed change, the command is refused, so nothing is lost silently.

<details>
<summary>Details</summary>

## Changes

- `commands/driver_notes.py`: one function records a command's own phase and hold; `phase` gains `--note` and `--hold`.
- `commands/gate.py`, `commands/push.py`, `commands/delivery.py`: the folded phases; `ship` gains `--hold`.
- `commands/leases.py`, `commands/registry.py`, `declare/driver.py`, `declare/delivery.py`, `near_misses.py`: the options and the shared refusals.
- `core/phases.py`: the hold bounds, moved from `core/leases.py`.
- `core/leases.py`, `commands/driver.py`: the lease lines.
- `playbook/context.py`: `phase --note` listed among the commands that print the context line.
- Role cards and help topics, `topics.json`.
- `scenario/run_scenario.py`: the board's read-data check expects phase `CI` after `ship`.
- Tests: `test_step_folds.py` (new), `test_leases.py`, `test_context_limits.py`, `test_help_topics.py`.

## Human decisions

- Fewer bookkeeping calls, by folding them into commands that already run: no new command.
- The record keeps the same notes, phase fields and events; the board, status, cost and audit read them unchanged.
- No safety check of the claim is weakened.
- `gate` records its phase when the run is queued; `push` records `pr` even when git then refuses the push.
- `verdict` stays unchanged.
- The QA driver keeps renewing its claim at each wake.

## Impacts

Agents run fewer commands for the same record. No visual change.

## Test plan

- [x] New or changed tests (`test_step_folds.py` and the adjusted files)
- [x] Local gates at `c76ed4c`: `just check` (3822 passed, 39 skipped), `just eval-dry-run` (35 of 35)
- [x] Long run: `just scenario` passed locally on Windows at the top of the stack (CR-579), which holds this change; not run at `c76ed4c` itself
- [x] Evidence: the same-facts tests, in `just check` at `c76ed4c`
- [x] Review: approved at `c76ed4c` (the conflict resolution of the restack; the rest as approved before it)
- [ ] Verified at `c76ed4c`
- [x] CI green at `c76ed4c`

## Internal references

CR-578 fold-a-driver-s-note-phase-and-lease-cal (short name: bookkeeping). Stacked above CR-576.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

</details>
