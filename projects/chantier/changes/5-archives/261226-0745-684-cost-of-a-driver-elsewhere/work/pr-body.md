## Summary

A batch's cost was incomplete as soon as one change's Driver ran on another machine: its spend was an `unknown:` part, the total read `at least`, and its context size read `not measured`. That machine now reads the Driver's own spend and sends figures to the Chantier Board, which prices them with the batch's prices. No text of a session leaves the machine.

## Deliverables

- The Driver's machine reads its own T3 Code thread and the agents it started, read-only, and sends figures with `round`, a gate's end, `ship` and `handback`. No command is added, and a failed read never fails the command: its cause is sent.
- The change's line in `cost` and `status` reads `at least $X (Mac, figures of HH:MM)`, during the change and after its hand-back. With no figures it reads `unknown: a Driver's thread: no figures from Mac`, never $0.00.
- `close` and `pause` are not refused for old or missing figures, and the batch's budget counts the figures received.
- `round`, `note` and `phase --note` print the Driver's `context:` line from the size received.

```text
Driver's machine                      Board (main machine)
T3 Code store + transcripts --read--> figures per call --> batch.json --> cost, status, budget
   (read-only)                        (numbers, no text)    priced with the batch's prices
```

No screenshot: the change is in command text. The same flow with made-up stores, on a second clone named `Mac`, before at `7247439` and after at `268c91a`:

```text
before  unknown: a Driver's thread: its Claude transcript is gone
        context: not measured
after   at least $0.099 (Mac, figures of 01:08; 7 calls; ...)
        context: 182010 tokens (agent task-mac); autocompact 300000 (T3 Code compacts), maximum 400000
```

## Blast radius

Cost figures and the `cli.run` payload between machines are shared code: the cost readers, the budget check and the batch record change. A revert is possible; the figures already stored in a running batch's `batch.json` would then be ignored.

Grade: 2

## Autonomous decisions

- Figures are sent per call (model, time, token counts by kind), not only summed per agent: a price depends on each call's size and on the batch's time window, so sums could not give the amount the main machine would.
- The counts the existing cost readers use (calls, compactions and the like) are sent too: numbers only.
- Figures are stored before the command's checks run, so a refused command keeps them.
- A later send does not drop what an earlier one held: calls already received are kept when the Driver's machine can no longer read them (a transcript gone), and a call in both counts once.

## Known gaps

- **UNVERIFIED:** a real read on another machine. It was not run; what each machine's T3 Code store holds for a task delegated across machines is known from made-up stores only.
- **UNVERIFIED:** the whole scenario on Windows. A local run at `8b6dbac` failed: most units timed out with no check run, on a fully loaded machine; the cause is not proven, and the units that finished passed all their checks. It was not rerun: in a stacked batch only the top change owes that run. CI runs the scenario on Linux.
- Only a Driver in a T3 Code thread sends figures, and only transcripts chantier already reads are priced.
- Figures above 2,000,000 bytes for one Driver's thread are not sent, only that cause.
- What the Driver spends to end its turn is not seen, so the line stays `at least`.

<details>
<summary>Details</summary>

## Changes

- `commands/cost/sent.py` reads and builds the figures; `commands/cost/sent_rows.py` turns the stored ones into cost rows; `core/driver_record.py` is the stored record.
- `board/api/protocol.json` holds the new fields; the grill-cost rules moved to `costs/grill.py` to keep a file under its size limit.
- `CONSTITUTION.md` says what is read, sent and kept; `docs/costs.md`, `docs/server-api.md`, `docs/proofs/t3code.md` and the `remote-driver` topic follow.

## Human decisions

- The environments count too: each one's T3 Code store is read, read-only, so the batch's cost stays complete.
- The last figures sent are enough: the line says `at least` and their time, and nothing blocks.
- The Driver's machine observes and the Board records.
- No run on a second machine for this change: it is delivered with that point unverified.

## Impacts

A batch with a Driver on another machine shows an amount for it, and that Driver is told when its context passes the limit.

## Test plan

- [x] New or changed tests (they fail on the previous code)
- [ ] Local gates at `8b6dbac`: the long scenario failed by unit timeouts (see Known gaps); the PR's CI is the pre-push gate
- [x] Evidence: before at `7247439`, after at `268c91a`
- [x] Review: approved at `8b6dbac`, then the regenerated protocol schema at `268c91a`
- [x] Verified at `268c91a`
- [x] CI green at `268c91a`

</details>

## Internal references

CR-684 of batch-37. Point C8 of the specification is UNVERIFIED on the user's decision (O-95).
