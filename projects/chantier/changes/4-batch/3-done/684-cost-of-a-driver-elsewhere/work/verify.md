# CR-684 verification

Result: VERIFIED. C1 to C7 and C9 hold at the pushed head; C10's CI jobs are green.
Head: 268c91a915080b6b57c90ebc2c2bd5215a4b8e60
open: C8 UNVERIFIED (the real run on mediacenter, dropped by the user's decision, O-95)

## How it was proved

All claims are judged at `268c91a915080b6b57c90ebc2c2bd5215a4b8e60`. Base for "before":
`72474399ac441a3310a5037b345778944fc04070`. The flow is `verifier/flow.py h`: a real Board, two
real second clones "Mac" and "PC", made-up T3 Code stores and Claude transcripts, no live planning
folder. Full output: `verifier/evidence/after-head-probe.log` and `before-base-probe.log`; pairs
in `verifier/evidence/before-after.md`. No real second machine was used.

Before, on the base, after the Mac's `note` and `round` from a T3 thread:
`context: not measured`; `CR-102: unknown (unknown: a Driver's thread: its Claude transcript is
gone)`; `status` shows `-` as the amount.

## Claims

C1 holds. Same calls on the main machine and on the Mac, a task worker and a subagent included:
`CR-101: $0.099 (7 calls; ...)` and `CR-102: at least $0.099 (Mac, figures of 01:08; 7 calls;
Driver peak context 182,010 tokens, 0 compactions)`. After two more worker calls on both:
`$0.129` and `at least $0.129` (9 calls each).

C2 holds. 16 request bodies were logged on the Mac. `spend` has `agents`, `models`, `thread`; an
agent has `agent`, `parent`, `type`, `compactions`, `calls`, `unread`; `context` is one number.
The marked sentence, path and title are in no request body and not in `batch.json`. The clone's
path is in neither `spend`, `context` nor `driver_figures`.

C3 holds. The same thread sent again (`gate`) stays at 7 calls, with the later time. CR-103 moved
from PC (4 calls, `at least $0.052`) to the Mac: before the Mac sends,
`at least $0.052 (PC, ...; unknown: a Driver's thread: no figures from Mac)`; after,
`at least $0.078 (PC, ...; Mac, ...; 6 calls)`.

C4 holds. During and after `handback CR-102 ready`: `at least $0.129 (Mac, figures of 01:08)`.
With no figures: `CR-104: unknown (unknown: a Driver's thread: no figures from PC)`. No `$0.00`
line in either probe log.

C5 holds. Store removed, not a database, locked, and provider `codex`: each `round` exits 0, prints
`context: not measured` and is recorded (round 1). `cost` reads `unknown` with the cause:
`T3 Code's store is not found (...)`, `cannot be read: DatabaseError: file is not a database`,
`is locked`, `provider codex: no transcript chantier reads`.

C6 holds. With CR-103's figures older than its hand-back and none for CR-104 (both handed back
from a shell with no thread, then accepted): `pause` exits 0, `close --yes` exits 0 with no
`--unpriced`. The closed record (`verifier/evidence/after-closed-record.log`): CR-103
`cost_usd 0.0781` with the figures' machine and time; CR-104 `cost_usd None` with
`no figures from PC`. No clone path, world path or marked text in it.

C7 holds. A round typed outside a T3 thread: `context: not measured`. From a thread:
`context: 182010 tokens (agent task-mac); autocompact 300000 (T3 Code compacts), maximum 400000`
on `note` and `round`; at 452010 tokens it ends `; maximum reached` (`note`, `round`,
`phase --note`). After large figures: `round CR-109` exits 5,
`error: budget spent: at least $200.46 of $100.0; only the user raises it (order budget)`, the
round stays 1; `take CR-110` exits 5 with the same line.

C8 UNVERIFIED. The real read on mediacenter was not run: the user's decision (O-95, 2026-12-25).
The stores above are made up, so what a real second machine's store holds is not proved.
`docs/proofs/t3code.md` says so.

C9 holds. The CI job `just scenario (ubuntu-latest)` passes at the head (run 51862729739):
`ok remote-driver (github): 15/15 checks`, the unit that holds the check "the CR's cost line
carries the figures its Driver's machine sent ... (CR-684 C9)".

C10 is CI's and the Driver's, not judged by a run of mine. `gh pr checks 744` at the head: `just
check` (ubuntu, windows 1/2, windows 2/2), `just eval-dry-run` (ubuntu, windows) and `just scenario
(ubuntu-latest)` all pass. The Foreman's note: CR-684 is in no stack, no local Windows run owed.
The Windows 1/2 job is the noted infra re-run.

## The PR's claim that the new tests fail on the previous code

Holds. The head's `test_driver_elsewhere_cost.py` run against the base source: `11 failed`
(`verifier/evidence/before-new-tests-on-base.log`). Their pass at the head is CI's `just check`.

## Notes, none a failure

- A thread whose store was not read still shows `Mac, figures of HH:MM` beside its cause.
- The batch's total line repeats `Mac, figures of HH:MM` once for each different minute.

## Probe boards

Each was started by my script as its own child, not as a host background task, on `127.0.0.1` with
`--port 0 --stop-idle`, over a throwaway surface. Each was stopped by `board.stop` and seen ended,
with no entry left in `board.json`. Last runs: head `127.0.0.1:57207` PID 57616, base
`127.0.0.1:53769` PID 37788. The throwaway worlds and the base worktree are removed.
