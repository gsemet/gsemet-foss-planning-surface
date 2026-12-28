## Summary

A worker that waits more than 5 minutes on one foreground command loses its prompt cache, and its next call writes its whole context again, at the user's cost. The five roles that run tests or long checks (Coder, Verifier, Inspector, Debugger, Conflict resolver) now start a command that may last more than 4 minutes once, then wait for it in calls of 4 minutes at most.

## Deliverables

- `help worker-shell` gains one exception to "no background task": who it is for and who is excluded, the hosts, the rules of a sliced wait, and the start and wait forms for Git Bash and Windows PowerShell 5.1.
- The five cards' `Shell:` line and the topic's trigger name a command that may last more than 4 minutes.
- The Inspector may write one thing: the output file of such a command, in `work/gates/`.

```mermaid
sequenceDiagram
  participant W as Worker
  participant S as Background shell
  participant F as work/gates/*.txt
  W->>S: start once
  S->>F: command output
  loop one call of 4 minutes at most
    W->>F: end line there?
  end
  S->>F: wait-end exit=code
  W->>F: read the real exit code
```

## Blast radius

Instructions read by every worker of the five roles. No CLI code changes, and a plain `git revert` restores the previous behaviour.

Grade: 2

## Autonomous decisions

- The wait is a host background shell watched by foreground calls: nothing relies on a wake.
- The output file ends in `.txt`, so it is never shown as the long gate's log.
- The background shell's time limit is capped at 2 hours.
- One page serves the three hosts and names them in its text.
- A repeated clause is cut from the Verifier's card; the size ceilings still crossed are raised.

## Known gaps

- A worker following the page was run on Claude Code only, not on T3 Code; on T3 Code, only direct waits on long commands were measured.
- Linux and macOS were never tried with a real wait.
- Copilot keeps the previous rule.
- The expected cost gain was only simulated; the real gain is smaller than the simulated one, which counted the waits on the long gate, by an amount not computed, since those waits are not sliced.

<details>
<summary>Details</summary>

## Changes

- `skills/chantier/references/topics/worker-shell.md`: the exception.
- `coder.md`, `verifier.md`, `inspector.md`, `debugger.md`, `conflict-resolver.md`, `topics.json`: the trigger.
- `tests/test_worker_slices.py`: reads the shipped page and cards, and checks that the long gate's log is still the one named.
- `test_brief_bytes.py`, `test_help_topics.py`: raised ceilings, each with its comment.

## Human decisions

- Only the five roles wait in slices, only for a command that lasts more than 4 minutes, in slices of 4 minutes at most.
- The chantier gate command is not sliced, and a smaller gain is accepted.
- On a command that hangs, the worker waits to the background shell's limit, then reports no result.
- Copilot keeps the previous rule, and a project's added review step stays outside it.
- No limit on the total wait.
- The rule is on trial: its effect on cost is measured in real use, along with any wait above 80 minutes, and the maintainer then decides whether to keep it.

## Impacts

Workers on Claude Code and T3 Code issue a few more small calls on a long command. A shorter command runs as before.

## Test plan

- [x] New or changed tests (those on the page, the cards and the trigger fail on the previous code; the gate-log test guards unchanged code and passes there)
- [x] Local gates at `7d614f2`: the long `scenario` gate passed on Windows (parts ran over their time budgets)
- [x] Evidence: before at `142ffb2` (the first pushed version), a red test and a wait over 4 minutes; after at `7d614f2` (carried from `d6cdc0e` over a clean rebase), long failing runs in Git Bash and Windows PowerShell 5.1 with the true exit code; at `7d614f2` (carried from `142ffb2`: the start form and the end line are unchanged; since then only the wait loop's bound and a few sentences of the page changed), long passing runs in both shells, a worker on Claude Code and a command that never ends
- [x] Review: approved at `7d614f2` (carried from `d6cdc0e` over a clean rebase)
- [x] Verified at `7d614f2` (carried from `d6cdc0e` over a clean rebase)
- [x] CI green at `7d614f2`

</details>

## Internal references

CR-699, "Workers wait for a long command in slices, so their cache stays warm".
