## Summary

On a machine with no surface server and no Chief of Staff, a Griller could not work: `file`, `triage` and `summary set` were refused, and its card told it to wait. It now files and grills the inbox and the backlog locally, says nothing is published, and a surface server started later publishes the same files, with no import and no separate format.

## Deliverables

- A `--unpublished` flag on `file`, `triage --inbox` / `--priority` and `summary set`.
- A new help topic, `griller-offline`, and three lines in the Griller's card.

```
no writer + flag + path in 1-inbox/ or 2-backlog/P1..P4  -> written, "not published"
no writer, any other write (flag or not)                 -> refused, as before
live writer, flag or not                                 -> published, as before
server started later                                     -> its writer commits the files
```

## Blast radius

The change is local to the planning surface's write check; a plain `git revert` restores the previous behaviour. A write without the flag behaves as before.

Grade: 1

## Autonomous decisions

- The flag is named `--unpublished`: it says what the write is, since the CLI knows no role.
- The refusal of a command that declares the flag names it only when the paths qualify; other refusals keep their text.
- `docs/use-cases.md` is updated too: it said every command that writes the plan is refused with no surface server, with no exception.

## Known gaps

- No live Griller agent session was run with the server stopped: the flow is covered by tests and by the scenario's commands.
- A seat whose session cannot be told alive is handled by the card (ask the user once); no host behaviour is claimed or tested.
- The board's Griller is allowed `summary set` with any trailing text, so, if its writer stopped during a run, the model could add `--unpublished`; the server itself never passes it.
- The local run of the long gate on Windows did not run at this head: the change on top of the stack owes it; `just scenario` passed in CI on Linux only.
- The server a Griller starts, its watcher and the take-over by a Chief of Staff are not part of this change.

<details>
<summary>Details</summary>

## Changes

- The surface store lets a flagged write through while no writer is live, only when every published path is in the inbox or a priority row; configuration writes never pass.
- The `writer:` lines, `access`, the `writer` and `board` topics and the docs name the exception.
- The board and the board's Griller never pass the flag.

## Human decisions

- An isolated Griller files and grills; the specification waits for a Chief of Staff.
- With no server, or a no to it, the Griller continues locally and says nothing is published.
- The surface server's writer publishes by itself; there is no one-shot publication command.
- Only a caller asking explicitly writes the inbox and the backlog unpublished; the board and every other command keep the refusal.
- A live Chief of Staff on this machine with no watcher: the Griller records nothing.
- A Griller that cannot tell whether the seat's session is alive asks the user once and follows the answer.
- Local grilling only here; the server start is a separate change.

## Impacts

A Griller on a machine with no server now records its work. `writer:` and `access` lines say what is still allowed.

## Test plan

- [x] New or changed tests (writer commands, writer cycle, access, writer lines, help topics, brief sizes) and a scenario step: file with no server, then start one (CI at `9f4b261`)
- [x] Local gates: `just check-changed origin/main`: 1004 passed, 38 skipped (carried from `76f91c2`: clean rebase, patch unchanged)
- [x] Evidence (command transcripts): before at `391df3e`, after at `9f4b261`
- [x] Review: approved (carried from `76f91c2`: clean rebase, patch unchanged)
- [x] Verified at `9f4b261`
- [x] CI green at `9f4b261`

</details>

## Internal references

CR-610, batch-35.
