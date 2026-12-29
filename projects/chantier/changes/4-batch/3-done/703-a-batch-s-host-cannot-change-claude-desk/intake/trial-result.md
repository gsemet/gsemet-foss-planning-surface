## Driver started with `delegate_task` in a batch recorded on `claude`

Reported on 2026-12-01 by the Chief of Staff of `markdown-okf-schema-studio` (batch-11); not run again here.

- `delegate_task` accepted a CR Driver (async, isolation shared, `claude-sonnet-5-5`, no effort option). Its prompt was the `brief cr-driver` output, unchanged.
- A delegated child does not load the agent file `chantier:cr-driver`: not its tool list, its model or `autoCompactWindow`. The write guard of the `writes:` line was not checked and is probably missing too.
- Not yet proved: the Driver's hand-back reaching the Foreman. Its brief carries the Claude Desktop rows (`SubagentHandback`); on T3 Code its final reply should come back as the task's result.
- Heartbeat: the Foreman uses a T3 Code scheduled task every 55 minutes (`help host-heartbeat`) instead of the `claude` row's `/loop`. This works.
- Cost and budget: the spend of a `claude` batch is read from the Foreman's transcript and its `subagents/` folder. A Driver started by `delegate_task` runs in its own thread, so it and its workers are probably not counted, and a budget cap would not stop them.

## Follow-up, same reporter, 2026-12-01

- Proved: the hand-back of a Driver started by `delegate_task` reached the Foreman, as the task's result.
- Confirmed: after that Driver's run (its inspector included), the cost recorded for its change request and for the batch had not moved. The spend of a Driver started by `delegate_task` is not counted, so a budget cap does not stop it.

## Read in the code (2026-12-01, `b600ec4f`)

`commands/cost/sessions.py`: a batch recorded on `t3code` has no cost at all (`cost pricing is not yet implemented for T3 Code`; the Chief of Staff's part reads `not measured on this host`). A budget cannot be enforced there from measured spend.
