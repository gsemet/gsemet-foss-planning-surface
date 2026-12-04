# Fold a Driver's note, phase and lease calls into other commands

Short name: `bookkeeping`. Destination: the running batch batch-33, in the stack of the eight CRs
of 2026-12-03, which ends with the cost eval.

## Goal

Change 5 of the cost study of 2026-12-03 (`end-every-batch-with-an-eval-that-measur/intake/cost-study-2026-12-03.md`, section 5): a CR Driver spends about 19 of its 61 model calls on `note` (7.6), `phase` (6.8) and `lease` (4.4), each one a model call that reads the whole context again ($0.02 to $0.03). The goal is fewer bookkeeping calls, by letting the commands a Driver already runs record the phase, renew or hold the lease and carry a note, with the record keeping the same facts (bookkeeping-Q1, Q2). The owner's direction for the program: lower cost without losing precision; a longer run is acceptable.

Done when a CR Driver of this batch's closing cost eval runs under 25 chantier commands and about 40 model calls (the request's measure).

## Decisions (from `02-answers.md`)

- bookkeeping-Q1: this is change 5 of the cost study, fewer bookkeeping calls.
- bookkeeping-Q2: the record keeps the same facts: the same `notes` entries, the same `phase`, `phase_detail` and `phase_at` fields, the same `note`, `phase` and `lease` events in `events.jsonl`. The board (`board/crs.py`, `board/times.py`), `status` (`status/steps.py`, `status/views.py`, `status/markdown.py`), `cost` and the eval audit (`evals/kit/audit.py`, which reads `note` events and the CR's `notes`) read them as before, unchanged.
- bookkeeping-Q3: fold into commands that already run; no new command. No safety check of the lease is weakened: every fold goes through `leases.claim` (`core/leases.py`) exactly as the standalone command does (a stale number exits 3 `claim lost`, a missing required number exits 2, a late one logs `lease-late`).
- bookkeeping-Q4: it applies to the Driver roles that make these calls, measured on the CR Driver; Q7 below narrows it for the QA driver.
- bookkeeping-Q5: `gate` records the phase `gate <name>` when the run is queued, not only when it starts (section 1).
- bookkeeping-Q6: `verdict` stays unchanged (no `--note`).
- bookkeeping-Q7: the QA driver keeps "renew at each wake" (its only context reading): `qa-driver.md`, `topics/qa-results.md` and the lease line `order qa` prints are not changed. The CR Driver, the release Driver and the stack driver change as specified.
- bookkeeping-Q8: `push` records the phase `pr` once its lease claim passes, before git runs (section 1), as the Driver records it today before pushing; a push git then refuses leaves `pr` recorded, as today.
- Spec critic: yes (CLI behaviour and the lease).
- Destination: the running batch batch-33, one stack with the other seven CRs of 2026-12-03, ending with the cost eval.

## Stack order

This CR sits in the stack above `cut-what-agents-read-help-text-and-help-` (`help-cut`). Both edit `references/cr-driver.md` (help-cut cuts its `Rare cases` line and the triggers in it; this CR its "A long wait" line, its `context:` line and, in the `Rare cases` line, the `lease` trigger's words "a wait over 3 minutes" only if they change), and both lower the CR Driver's figure in `tests/test_brief_bytes.py`'s `BRIEF_BYTES`. This CR is built and rebased on help-cut's head:

- `cr-driver.md` at this CR's head is no larger than at help-cut's head (5,209 bytes at 58942c0, help-cut's version at most that); the PR gives its bytes at help-cut's head and at its own.
- The `cr-driver`, `release-driver` and `stack-driver` figures of `BRIEF_BYTES` are no higher than the values help-cut leaves; any line this CR adds to a card is paid for by text it removes from the same brief.

## What changes

### 1. Commands that already run record the phase (CLI)

Today `round` records `coder` and the Driver runs `phase <cr> <step>` before every other step (`references/topics/cr-prompt.md`). Three commands the Driver runs at the start of a step record that step themselves, with the same write `phase` makes (`b.touch(c, phase=..., phase_at=now())`, `phase_detail` set or unset by the same rule, one `phase` event with the same fields), factored into one function shared with `driver_notes.phase` (`commands/driver_notes.py`) so the facts cannot drift:

| Command (Driver's, with `--lease` on the CR's own unit) | Phase it records | Detail | When |
|---|---|---|---|
| `gate <cr> <name> --lease <n>` (`commands/gate.py`) | `gate` | the gate's name | the run started or queued (Q5) |
| `push <cr> --lease <n>`, no `--unit` (`commands/push.py`) | `pr` | none | the lease claim passed, before git runs (Q8) |
| `ship <cr> <pr> --lease <n>` (`commands/delivery.py`) | `ci` | none | the PR recorded |

Rules:
- Only when the lease the command claims is the CR's own and the CR is `LIVE` (`core/records.py`): a stack driver's or QA driver's command (`push --unit stack|O-k`, a `ship` of a CR handed back), a steering session's `gate --first --epoch` and `gate --stop` record no phase, as today ("a stack or QA driver records none").
- A command that is refused records no phase (nothing is recorded on a refusal, as today).
- `phase <cr> <step>` stays, unchanged, for the steps no command starts (`investigator`, `inspector`, `review <name>`, `verifier`, `debugger`, `conflict-resolver`, `rebase`, `release <step>`), and to set a phase by hand.

### 2. One call carries a note: `phase ... --note` (CLI)

`phase` (`commands/driver_notes.py`, `declare/driver.py` `_register_notes`) takes `--note "<text>"`: in the same call it appends the text to the CR's `notes` and logs one `note` event, exactly as `note <cr> "<text>"` does (same `note` field, same order: the note first, then the phase), and prints `ok` and the Driver's `context:` line, as `note` prints it. The usual moment: the end of one step and the start of the next, e.g. `phase <cr> verifier --note "inspector APPROVE at <sha>" --lease <n>`.

- `note` stays, unchanged, for a note with no new step (and `--draft`).
- `playbook/context.py`'s `MEASURED_BY` names `phase --note` among the commands that print the `context:` line.

### 3. The lease is renewed and held by those commands (CLI)

Every command that carries `--lease <n>` already renews the lease (`leases.claim`); nothing changes there. What changes:

- `phase` and `ship` take `--hold [N]` (minutes, 45 when omitted, 1 to 90, the bounds of `lease hold`): after the command's own claim, the lease is held as `lease <unit> hold --lease <n> --minutes N` holds it (`leases.hold`), and one `lease` event with `minutes` is logged, the same event `lease hold` logs. The usual moments: the phase before a worker's run (`phase <cr> inspector --hold --lease <n>`) and the `ship` before CI. `--hold` without `--lease` is refused (exit 2, the text names `--lease`), and a number out of 1..90 is refused with `lease hold`'s text.
- `lease <unit> renew` and `lease <unit> hold` stay, unchanged, for a wake that runs no other command with `--lease` and a wait no such command starts (the stack driver's long waits among them), and for the QA driver as today (Q7).
- The lease line `take` prints for a CR Driver and a release Driver (`core/leases.py` `driver_line`) and the stack line (`commands/driver.py`) stop telling the Driver to run `lease renew` at each wake: they say every command with `--lease <n>` renews it, and `lease <unit> renew --lease <n>` only at a wake that runs none. The line `order qa` prints (`commands/orders.py`) is unchanged (Q7).

### 4. Cards

- `references/topics/cr-prompt.md`: `phase` only before the steps no command starts; `gate`, `push` and `ship` record theirs; at a step's end and the next's start, one `phase <cr> <next> --note "<what the step found>"` in place of a `note` then a `phase`; `--hold` on the phase before a worker's run. Wherever it names the `gate` command, the form is `$CHANTIER gate <cr> <name> --lease <n>`, the lease always given (else no phase is recorded).
- `references/topics/cr-ship.md`: its `phase` then `note` pairs become one `phase --note`; the matrix probe's `phase <cr> verifier matrix probe` stays; its long-gate step names the command `$CHANTIER gate <cr> <name> --lease <n>`, the lease always given; `ship --hold` before CI.
- `references/topics/lease.md`: renewal by any command with `--lease`; `--hold` on `phase` and `ship`; `lease renew` and `lease hold` only when no such command runs; the QA driver renews at each wake, as today (Q7).
- `references/cr-driver.md`: the "A long wait" line names `--hold` on the command that starts the wait first; the `context:` line names `phase --note` with `round` and `note`. The line "Every `APPROVE` is noted at once with its head" stays: the note may ride on the next `phase`. Its size: see "Stack order".
- `references/topics/cr-review-step.md`: its `phase` then `note` pairs become one `phase --note`.
- `references/release-driver.md`: `phase <cr> release "<step>"` before each step no command records, with `--note` and `--hold` named once; its "A long wait" line as the CR Driver's.
- `references/stack-driver.md`: its "A long wait" line names `--hold` where the waiting command takes it, else `lease stack hold` as today.
- `references/concepts.md`: the Lease entry and the `phase` paragraph say which commands record the phase and renew or hold the lease.
- Not changed: `references/qa-driver.md`, `references/topics/qa-results.md` (Q7), and the host rows under `references/hosts/` (none says to renew at each wake).
- The cards grow by no more than they lose (the cost-eval rule: text read must go down, not move); the PR gives the bytes of each card touched, before (at help-cut's head) and after.

## Out of scope

- `help` and `brief` calls (5 and 5 per Driver in the study): change 4, its own CR (`cut-what-agents-read-help-text-and-help-`).
- `next`: it stays read-only and renews no lease (AGENTS.md, `next`).
- `verdict` (Q6).
- The QA driver's lease routine (Q7).
- The record's shape, the board, `status`, `cost`, the eval audit: unchanged (bookkeeping-Q2).
- Dropping notes or phases: nothing is dropped, only carried by fewer calls.
- The closing cost eval itself: its own CR (`end-every-batch-with-an-eval-that-measur`).

## Evidence

Tests (`skills/chantier/scripts/cli/tests/`, in-process, few and parametrized, beside `test_lease_commands.py`, `test_lease_hold.py`, `test_leases.py`):

1. Same facts: for each fold (`gate`, `push`, `ship` recording their phase; `phase --note`; `phase --hold`, `ship --hold`), the CR's record fields and the events it appends equal, field by field (timestamps aside), those of the standalone calls they replace (`phase`, `note`, `lease hold`) on the same prepared state. A queued `gate` records `gate <name>` (Q5); a `push` whose git step fails after the claim keeps `pr` recorded (Q8).
2. No weakened check: each fold with a stale lease number exits 3 `claim lost` and records nothing (no phase, no note, no hold); `--hold` without `--lease` exits 2; `--hold 0` and `--hold 91` are refused with `lease hold`'s text; a late lease logs `lease-late`.
3. No phase for others: `push --unit stack`, `push --unit O-k`, a `ship` of a CR handed back, `gate --first --epoch` and `gate --stop` leave the CR's `phase` unchanged.
4. `phase --note` prints `ok` and the `context:` line.
5. The shipped cards at the head under test (read from the files, not a copy):
   - `references/topics/cr-prompt.md`, `references/topics/lease.md` and `references/cr-driver.md` hold no instruction to run `phase` before `gate`, `pr` or `ci`, nor to run `lease ... renew` at every wake for a CR Driver;
   - in `references/topics/cr-prompt.md` and `references/topics/cr-ship.md`, each card names the `gate <cr>` command at least once, and every occurrence of `gate <cr>` that is not `gate <cr> --stop` carries `--lease <n>`.
6. `tests/test_brief_bytes.py`: no figure of `BRIEF_BYTES` above the value at help-cut's head.

Gates: `just check`; `just eval-dry-run` (a change under the CLI's `src/`), whose `dry_run.py` world keeps passing with the audit reading the same `note` events; the long gate `scenario` per the stack rules of AGENTS.md.

Measure (the done-when): in the batch's closing cost eval, a CR Driver's chantier commands under 25 and its model calls near 40, against run 8's 61; the eval report gives the counts of `note`, `phase` and `lease` calls per Driver beside run 8's 7.6, 6.8 and 4.4.

## Questions for the Chief of Staff

None: the writer's questions (Q5, Q6) and the critic's (Q7, Q8) are answered in `02-answers.md`.
