## Summary

Starting a worker took guesswork: the printed `workers:` line had no provider or model options on T3 Code, a `phase` command had to be typed before each worker, and after `handback` the way to end the turn had to be looked up. A worker now starts with one command copied from the Driver's brief.

## Deliverables

- The `workers:` line carries `--lease <n> --hold` when the lease is live and, on T3 Code, in a brief written with `--offered`, the exact `--provider` and `--offered` values. Where the values are not known, it shows placeholders and says where to find them. Claude Code and Copilot get neither option.
- `brief <role> --lease <n>` records the worker's step (with `--hold`, `--note` and `--pass matrix`). Without `--lease` it records nothing, as before.
- An accepted `handback` prints how the host ends the turn.
- Cards, `CONSTITUTION.md`, help text and `docs/agents-and-models.md` follow.

```text
before: phase <cr> coder --hold --note … --lease 1
        brief coder <cr> --offered ???
after:  brief coder <cr> --lease 1 --hold --provider claudeAgent --offered claudeAgent/<model>
```

## Blast radius

The change is in what `brief`, `take`, `round`, `handoff` and `handback` print and in one new recording path of `brief`. It stores no new data format; a plain `git revert` restores the previous behaviour, but the role cards change with it, so both must be reverted together.

Grade: 2

## Autonomous decisions

- `brief` prints its whole output (it joins the commands exempt from the ten-line cut), so that the step and `context:` lines are not dropped.
- The lease check and the note handling moved to `brief_parts.py`, to keep `brief.py` within its size limit.
- The "never end before `handback` is accepted" rule stays in the Driver cards, without the lookup command.
- `topics/lost-silent.md` follows the same card change; no study Driver card exists at this base.
- Four scenario checks expected the earlier `handback` output; they were updated in `scenario/run_scenario.py`.
- The size budget of the role cards (`REFERENCES_TOTAL`) went from 740300 to 740400.

## Known gaps

- CI is red at `65d4308`: `just check` on Ubuntu and on Windows (shard 2/2) fails one test, `test_step_folds.py`, on the step-recording sentence of `topics/cr-path.md`.
- **UNVERIFIED:** no behaviour check of the specification has run on the final head.
- The expected saving in calls and commands is not measured by this PR.

<details>
<summary>Details</summary>

## Changes

- `commands/facts.py`, `commands/brief.py`, `playbook/choice.py`: the options of the `workers:` line, using the same matching rule as the model choice.
- `commands/brief.py`, `declare/brief.py`, `commands/driver_notes.py`: the step, lease, hold and note of a worker's `brief`. The roles that record a step are read from `roles.yaml` and the phase list.
- `commands/next_lines.py`: the host's hand-back rows after `handback`.
- `scenario/run_scenario.py`: the checks follow the new output and the step `brief` records.

## Human decisions

- The details follow the recommendations of the study of calls, on the project owner's word; no restatement was asked.

## Impacts

A Driver copies one command per worker. `phase` run by hand works as before.

## Test plan

- [ ] New or changed tests (they fail on the previous code)
- [x] Local gates at `65d4308`: `just scenario` passed on Windows
- [ ] Evidence: a real run in a throwaway project
- [x] Review: approved at `65d4308`
- [ ] Verified at `<sha7>`
- [ ] CI green at `<sha7>`

</details>

## Internal references

CR-687, "A worker's start in one command, with no guess".

🤖 Generated with [Claude Code](https://claude.com/claude-code)
