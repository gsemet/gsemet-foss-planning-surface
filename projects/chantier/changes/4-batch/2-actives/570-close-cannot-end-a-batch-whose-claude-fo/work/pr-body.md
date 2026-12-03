## Summary

`close` refuses while something may still run, and refuses a final cost it cannot price. A transcript that merely could not be read (gone, cut, or undecodable) could therefore leave a batch with no way to close at all, the current Foreman's (the session that steers the batch) first. On the user's explicit yes such a batch can now be closed, and an agent seen running is refused as before.

## Deliverables

No new flag: `--stopped <name>` (the user's word that the agent is stopped) now passes the end check over a transcript that cannot be read, and `--unpriced` passes the unknown cost.

Two roles of a batch appear below, because `close` treats their transcripts differently: the Chief of Staff is the session the user talks to, and a Driver is the agent that carries one change request (a QA driver, one quality check).

| Case | Before | After |
| --- | --- | --- |
| Current Foreman's transcript gone or unreadable (Claude Code) | refused with every flag | refused, naming `--stopped <session id>`; then closes, with `--unpriced` if it cannot be priced |
| A held agent's transcript cannot be read, no live lease | refused; `--stopped` refused | `--stopped <name>` passes |
| The same, while the agent's unit holds a live lease | refused | refused with every flag; the refusal says when the lease ends |
| A held agent that reads as running | passed only by `--stopped` with its own name | the same; the name now covers every file of that agent that has not ended |
| A declared Driver whose calls are in no file | refused | closes; the total reads `at least` and names the Driver |
| Unreadable subagent `.meta.json` (Claude Code, T3 Code) | Python error, no way out | unchanged with no flag; `close --unpriced --yes` closes |
| The same file beside a Chief of Staff subagent only, cost priceable | Python error, `--unpriced` refused | `--unpriced` keeps the total and marks that line unknown |
| Copilot `events.jsonl` that cannot be decoded | Python error | a pricing refusal that `--unpriced` passes |

```mermaid
flowchart TD
    c[close] --> a{an agent reads as running?}
    a -- "yes, not named by --stopped" --> r[refused]
    a -- no --> b{unreadable transcript?}
    b -- "live lease on its unit" --> r
    b -- "not named by --stopped" --> w[refused, prints the command to run]
    b -- "named, or none unreadable" --> p{cost can be priced?}
    p -- "no, without --unpriced" --> w2[refused, flags kept in the printed command]
    p -- "yes, or --unpriced" --> y{--yes?}
    y -- no --> preview[shows what goes]
    y -- yes --> closed[closed]
```

A record of a close that only this change makes possible (past an unreadable transcript or `.meta.json`, or one `--stopped` name covering several running files of an agent) holds no transcript path, session id or error text: the current Foreman is named `the current Foreman`, and the cause of an unreadable transcript is one of fixed wordings. When something else named in a refusal would still block the printed commands, the refusal says to settle it first.

## Blast radius

Grade: 2. `close` loosens a safety check on every host, on the user's word only, and the batch record's wording changes in that case; a plain revert restores the previous behaviour.

## Autonomous decisions

- No new flag: `--stopped` and `--unpriced` carry the force, so the command the user already knows is the one named.
- A forced close never passes an agent seen running; for a transcript that cannot be read, a live lease counts as seeing it run.
- Today's `--stopped` naming an agent that reads as running stays: without it an agent cut by an app restart has no way out.
- `pause` and the budget check are left as they are on an unreadable `.meta.json`; only `close` changes.
- `close` with no flag keeps stopping as before on that file; only the help topics name `--unpriced` for it.
- `--unpriced` is accepted whenever the Chief of Staff's read stops on a `.meta.json`, a batch with nothing to price included: refusing it there would leave no way to close.
- The "no transcript by that name" refusal lists every unreadable name, one under a live lease too (the flag then refuses it, naming the lease).
- The close help topic keeps `agents set <cr> -` as a second way for a missing transcript, and says its calls are then in no total.
- When a close declares an unreadable transcript, identical `stopped_agents` entries are kept once.
- The record keeps no path for every close that only this change makes possible, running agents included; a close that was already possible records what it recorded before.
- One `--stopped` name now covers every file of that agent that has not ended, where it passed only the first before.

## Known gaps

- A held Driver cleared with `agents set` leaves its missing calls out of the total with no `at least` mark, as before.
- An emptied Foreman transcript on a batch with several steering sessions prices as no calls, as before.
- An unreadable `.meta.json` still stops `pause` and the budget check, so a batch not yet paused cannot reach `close --unpriced`.
- `close` with no flag on that file still stops on a Python error that names no command, and names the file only when the file cannot be opened.
- No test covers `pause` printing `Spent: unknown` on a Copilot `events.jsonl` that cannot be decoded.
- With `--unpriced` already given and a held Driver's transcript gone, the refusal offers that flag with the preview command, which then refuses because the batch can be priced and names the right command.
- On Claude Code the line for a Driver whose calls are in no file reads `Driver not read with its workers`: awkward wording.
- The refusal words naming `pause` before the printed commands have no test.
- No real batch was closed this way: the proof is on made-up transcripts.
- The end-to-end scenario ran on Windows and Linux; macOS is covered by `just check` in CI alone.

<details>
<summary>Details</summary>

## Changes

- End check (`rails_idle.py`, `costs/endings.py`): `--stopped` takes a transcript that cannot be read; running agents and live leases are refused; refusals print the command with real names.
- Final cost (new `commands/close_cost.py`, `commands/close_archive.py`, `commands/closing.py`): printed commands keep `--stopped` and `--unpriced`; an unreadable `.meta.json` passes with `--unpriced`; a declared Driver with no calls makes the total a floor.
- Record (`history.py`): no path, `the current Foreman`, fixed causes.
- `costs/transcript_errors.py`, `costs/sessions.py`: the `.meta.json` error is marked so `close` can tell it apart; same type and exit for other commands.
- `costs/copilot.py`: an undecodable `events.jsonl` is a pricing error.
- Help text, the close help topics, docs, scenario and tests follow.

## Human decisions

- `close` keeps refusing to close without a cost, but there must be a force to close anyway.

## Impacts

- A batch that could not be closed over an unreadable file can now be closed, on the user's yes. No visual change.

## Test plan

- [x] New or changed tests (they fail on the previous code): `test_close_stopped_unreadable.py`; at `4e5c55f` 18 of its cases fail and the one control passes, 19 pass with the change
- [x] Local gates at `de5c09e` (Windows): `just check` 3722 passed, 39 skipped; `just eval-dry-run` 34 of 34; `just scenario` passed
- [x] Evidence: before at `4e5c55f`, after at `de5c09e` (carried from `d0170fd`): `close` run on made-up batches for Claude Code, T3 Code and Copilot
- [x] Review: approved at `de5c09e` (carried from `d0170fd`)
- [x] Verified at `de5c09e`
- [x] CI green at `de5c09e`

## Internal references

CR-570 close-cannot-end-a-batch-whose-claude-fo

</details>
