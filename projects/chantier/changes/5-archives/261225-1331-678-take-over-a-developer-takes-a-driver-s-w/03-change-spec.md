# Take over: a human takes a Driver's work, then hands it back

## Goal

A Driver is blocked, or goes round after round without converging. The user wants to take the work in hand: open a session where the Driver's worktree is, ask the Driver what it knows, change the code and even the specification, then give the CR back. A new Driver then brings the result to the expected quality, without undoing what the user chose.

Today the nearest order is `order hold`. It stops the Driver, takes the CR out of the stack, gives nobody the hand, and records nothing of what a human does meanwhile.

This CR adds a **handover**: `order handover <cr>` gives the hand to the user, `order return <cr>` gives it back.

## Decisions

From `02-answers.md`:

- **Q1**: only the user triggers a handover, on their word. chantier may propose one, and never opens one.
- **Q2, Q9**: the Driver stays alive, paused. It answers the user's session, in both directions, by messages between the two threads, also from another environment. It writes, commits and pushes nothing.
- **Q3, Q6**: the user works in an agent session, local or on a remote environment, on the same worktree and branch. Nothing moves.
- **Q4**: the user pushes the branch. A new Driver takes the CR back with `take --note "resume: ..."`.
- **Q5**: `handover` is an explicit state, on the Board and in `status`. The Driver's lease is suspended: it does not expire, never looks dead, and its write commands are refused. One hand writes, the user's.
- **Q7**: no archive and no export command. The user asks the Driver for what they need.
- **Q8**: the new Driver checks everything again at the pushed head: review, long gate, verdict.
- **Q10, Q11**: the user may add or change things, the specification included. Their session writes a dated handover note in the CR (what, why). At the return the specification is amended to match, and the new Driver reads the amended text as its reference.
- **Q12**: an addition outside the first specification is kept and proved like the rest, and the report marks it as the user's addition.
- **Q13**: when the Driver cannot be reached, the user goes on with `handoff` and `log`. The Driver is marked unreachable, its lease stays suspended, and the return is the usual one.

- **Q14**: grilled enough; destination, the running batch.
- **Q15**: a handed-over CR frees its Driver's slot, in the batch and on the surface. At the return the new Driver takes the first free slot, before queued CRs.
- **Q16**: the user's own session amends the specification, before `order return`, and shows it to the user for approval. No spec-writer.
- **Q17**: the user's session asks how many rounds to grant and uses the existing `order rounds`. A return never restores the count; at the round limit, `order return` prints the command.
- **Q18**: direct conversation with the paused Driver on T3 Code only. On Claude Code and Copilot, the unreachable path (`handoff` and `log`).
- **Q19**: only a `working` or `blocked` CR is handed over. A `ready` CR is taken back first; a release CR never is.
- **Q20**: the CR keeps its place in the stack. The CRs above wait for the return, and nobody else rebases or pushes its branch meanwhile.

## What changes

### 1. `order handover <cr>`: the user takes the hand

`order handover <cr> [--note "<why>"]` is an order like the others: the user's word, recorded at once, from any session where the user gives it.

**From which state** (Q19): a `working` CR, or a `blocked` one. Every other case is refused (exit 2), nothing written, with its way out:

| CR | Way out named |
| --- | --- |
| queued | nothing to take over yet |
| ready | take it back first (`take <cr> --note ...`) |
| held | `order unhold <cr>` first |
| parked | clear its wait first |
| a release CR | none: its irreversible steps keep their own approvals |
| already handed over | the order that did it, and `order return <cr>` |
| a CR whose worktree does not exist | nothing to take over yet |

**What the record keeps** on the CR until the return: the order, the time, the state it came from with its blocked reason, the worktree's head and fingerprint (`worktree_print` in `rails_round.py`), the specification's checksum, and the Driver's agent id. When the id was already cleared at a blocked hand-back, it is the last one the events name.

**Two moments, so that two hands never write at once:**

1. *Requested.* The order is recorded. From here the CLI refuses the Driver's write commands. The steering session sends `[foreman→driver <cr>] pause handover: <O-n>`. The Driver stops its workers, its long gate and its background tasks, commits nothing new, leaves the worktree as it is, and answers `paused: handover; worktree clean|dirty: <files>`.
2. *Given.* The steering session records `order done <O-n>`. The user's session may write from then on.

A Driver that does not answer the pause is stopped by the host's means (`host stop-driver`) before `order done`, and marked unreachable. A CR that was `blocked`, with no Driver at work, is given at once.

**What the command prints**: the line for the steering session, then one block for the user to paste in the session they open. The block holds the CR and its title, the worktree and branch, the CR's folder, the specification, how to reach the Driver (or, on a host where the user's session cannot, that it cannot, and to use `handoff` and `log`), the `CLI ($CHANTIER):` line, and `Read $CHANTIER help cr-handover first`. chantier starts no session: the user creates it (Q10).

### 2. While the CR is handed over

**The lease** (`core/leases.py`) gains the state `suspended`. It has no expiry and is never `not confirmed`. `lease <cr>` prints `lease 3 of CR-12: suspended since 14:05 UTC (handover O-7)`. Only the return, a drop or a merge ends it. `agents set <cr> -` clears the agent and leaves the lease suspended.

**Refused on the CR, with or without `--lease`**: `round`, `note`, `phase`, `gate`, `push` (also `--unit stack`), `ship`, `verdict`, `handback`, `msg`, `lease renew|hold`, `wait add|clear`. One text:

`CR-12 is handed over to the user (order O-7, since 14:05 UTC): nothing recorded; only their order return CR-12 gives it back`

- The check reads the CR's state, not the lease number. Several of these commands accept a call with no `--lease`, and a `blocked` CR with its Driver recorded can hand back `ready` without one.
- `gate <cr> --stop` stays allowed: the pause needs it.
- `take`, `park` and `order hold` are refused the same way, `--reclaim` included.
- Allowed, read-only, and renewing nothing: `handoff`, `log`, `lease <cr>`, `next <cr>`, `access <cr>`, `status`.
- `order note`, `order rounds`, `order drop` and `order merged` stay the user's. A drop or a merge ends the handover.

**Slot** (Q15): the CR holds no slot, in the batch or on the surface, from the order on (`rails.held`, `core/surface_slots.py`, `core/slot_series.py`). After the return it takes the first free slot, before any queued CR: the return is one more ground in `status/takeable.py`, beside the unheld CR's. If no slot is free, it waits for one.

**Stack or series** (Q20): the CR keeps its place, unlike under `order hold`. Only the user's session rebases or pushes its branch: the Driver, the stack driver and a conflict resolver do not. The CRs above it wait to be restacked until the return, and a `rebase:` that falls due on the CR waits for it too.

**No false alarm**: a handed-over CR is never shown as a lost Driver, a stale lease, a free slot's takeable CR or an ask waiting for the user. The batch does not end while one is open.

### 3. Talking to the paused Driver

The paused Driver keeps its thread and its context. A message from the user's session starts `[handover→driver <cr>]` and names the thread to answer. The Driver answers there, `[driver <cr>→handover]`.

It may read files, `handoff`, `log` and git (`status`, `diff`, `log`, `show`), so it can explain its choices and supply its notes, logs or unpushed diff. It edits nothing, starts no worker, and refuses a request to write by saying the user has the hand.

A new host row, `message-paused-driver`, in the three `references/hosts/*.json`, says how:

| Host | Means | Mark |
| --- | --- | --- |
| T3 Code | `t3_thread_send` to the Driver's thread, with its `environmentId` when it is on another linked environment; the Driver answers the same way | untested until C9 |
| Claude Code | only the session that started a Driver can message it, so the user's session cannot (Q18): the unreachable path | untested |
| Copilot | the unreachable path (Q18); a direct message was never tried there | untested |

The steering session still pauses the Driver by its own means on every host (section 1). Nothing relays the user's questions through the Foreman.

**Unreachable (Q13)**: when the host has no direct message (Claude Code, Copilot), refuses it, or no answer comes, the session tells the user and runs `order handover <cr> --unreachable --note "<the host's text, or no answer>"`. It adds the mark to the open handover, changes nothing else, and is shown wherever the state is. The user goes on with `handoff` and `log`.

### 4. What the user's session does

New topic `topics/cr-handover.md`, the page the pasted block names. It is advice to a session where the user is in command:

- Write only once `handoff <cr>` says the CR is given. Work in the worktree named, by absolute paths and `git -C`.
- Read the specification, `handoff` and `log`, then ask the Driver what is missing.
- Commit on the CR's branch and push it with git. Rebase rather than merge. After a rebase, `--force-with-lease` on this branch only. chantier's own `push` is the Driver's and stays refused.
- Write `work/handover-<YYYYMMDD-HHMM>.md` in the CR's folder: each thing added or changed, why, and where it departs from the specification. One note per handover, completed as the work goes.
- Before the return, this session amends the specification itself, from the note, and shows the text to the user for approval (Q16). No spec-writer is started. A section `## Amended by the user, <date>` lists each addition or change. A sentence it replaces is corrected in place. Each addition gets its own new evidence id; no id is renumbered or reused. `02-answers.md` gets the user's decisions, then `summary lint` and `summary set`.
- Before the return, tell the user how many rounds the CR has left, ask how many to grant the new Driver, and record the answer with `order rounds <cr> --note <n>` (Q17).
- Give the CR back on the user's word only.

The topic is named `cr-handover` because `help handover` already means the Chief of Staff's seat. That page gets one line pointing here, and this one points back.

### 5. `order return <cr>`: the user gives the hand back

`order return <cr> [--note "<one line>"]`, on the user's word, usually from their own session. It reads the worktree and git, and writes only the record.

**Refused (exit 2), each with its way out:**

- the CR is not handed over;
- the worktree has uncommitted work, unless it is exactly as the Driver left it;
- the head moved and is not the pushed head of the branch: push first;
- the head moved and the CR has no `work/handover-*.md` written since the handover: the message gives the path and what it must say.

When the specification did not change although the head did, the command goes through and prints one line asking whether the note's additions are in it. When the worktree is not on this machine, the git checks are skipped, and the output and the event say `not checked: the worktree is not on this machine`.

**What it records**, so that a push made by hand is known to the Board (Q4): an event with the head before and after, the commits between them, the pushed head, the note's path, and whether the specification changed. The suspended lease ends, so the old Driver's number is `claim lost`. The CR reads `blocked`, `returned: order O-<n>`, and is takeable at once, a free slot permitting.

**Proofs (Q8)**: no earlier long gate pass, verdict or review carries over a return, not even across a clean rebase, and whether or not the head or the specification changed. The cut works as `conflict_cut` does for `ship --conflict` (`commands/crs.py`).

**Rounds (Q17)**: the count does not change. At the round limit, the command goes through and prints the `order rounds <cr> --note <n>` command to run.

**Telling the steering session**: `order handover` and `order return` may run in a session that is not the steering one. Both append one `msg@1` line to the project's journal, addressed to the steering session, that wakes its watcher. With no watcher subscribed they print the `not delivered` words of `msg`, and the line to send by hand.

### 6. The new Driver

- The steering session ends the old Driver by the host's means, runs `agents set <cr> -`, then `take <cr> --note "resume: handover <O-n> returned" --epoch <n>`, and starts a new Driver. No round is counted.
- `handoff` and the brief gain lines for a returned CR: the order and date, the user's commits, the note's path, `specification: amended by the user` or `unchanged`, and `proofs: all owed again`.
- `topics/restart.md` gains `resume: handover ...`:
  - Read the note, then the amended specification: it is the reference.
  - What the user added or changed is not a deviation. Never revert it to match the older text. A conflict between the note and the specification is a `blocked question:`, not a guess.
  - Start with an `inspector` on the whole diff against the base. A round follows only for what it finds.
  - Then the long gate, the push, `ship` and a full `verifier` pass, which proves the new evidence ids like the others.
- The report marks the additions: the PR body lists each one under Human decisions as asked for by the user, with no internal reference, and the ready hand-back names them, so the ask to the user does too.

### 7. chantier may propose it

When a CR comes back `blocked rounds:`, is blocked twice, or its Driver ended twice, the ask to the user offers the handover beside the existing ways out (more rounds, another approach, a drop). It says in one sentence what it does. This goes in `topics/escalation.md`, `topics/driver-question.md` and `topics/ask-lines.md`. No command, card or agent runs `order handover` without the user's word.

### 8. Where the state shows

- `status`, `STATUS.md`, `STATUS.json`: `🟡 handover`, with the time and order, then `requested` until it is given and `Driver unreachable` when marked. Now: `The user works on it`. Next: `The user's order return, then a new Driver`.
- `next --epoch`: the pause to send, then the take after the return.
- Chantier Board, Chantier Web and `live`: the word `handover` on the CR's card, row and graph node, in English and French. It is not counted among the CRs that wait for the user. Read the web client's `DESIGN.md` first and keep it true. Update the published protocol schema (`just protocol-schema`).
- `log` and the history: the handover, the unreachable mark and the return.

### 9. Cards, rules and documentation

- `concepts.md`: the word **Handover**, distinct from the seat's hand-over.
- `cr-driver.md` and `pruning-driver.md`: one line each for `pause handover:`, sending to `help cr-handover-driver`. That new topic says what the paused Driver does and never does.
- `topics/order-verbs.md` and `topics/orders.md`: the two orders and the steering session's part. `lease.md`, `lease-steering.md` and `lost-driver.md`: a suspended lease is no lost Driver. `topics.json` lists the new topics.
- `roles.yaml` and the hosts' rows as above. `just roles` stays green.
- `CONSTITUTION.md`: `lease` (the suspended state), `msg` (the line the two orders append), `push` (the user's own push during a handover is theirs, not chantier's), and the git reads of `order return`. The CLI gains no git write and no forge call.
- `docs/`: `use-cases-foreman.md`, `use-cases-direct.md` and `views.md`.

## Out of scope

- An archive or export of the logs (Q7), and moving the worktree by push and clone (Q6).
- chantier starting the user's session, or a button for a handover on the Board.
- Handing over a release CR, a QA order or the stack driver.
- `batch-takeover` (a whole batch taken over from another machine) and `run-drivers-on-other-t3-code-environment`: separate CRs. This one needs neither.
- The cost of the user's session: it is the user's own and is not added to the batch's spend.
- The SVG diagrams.

## Evidence

Tests read the shipped files at the head under test. A prepared record is used only for a state the commands cannot reach in a test.

- **C1**: `order handover` works from `working` and from `blocked`, in stack, series and parallel. Each refused case of section 1 exits 2, names its way out and leaves the record unchanged.
- **C2**: during a handover, each command listed as refused in section 2 is refused with the text given, with the right lease number, with a wrong one and with none, and records nothing. `gate --stop` and the read-only commands work, and renew nothing.
- **C3**: past the usual lease life and past a `lease hold`, the lease still reads `suspended`. `status`, `next --epoch` and the watcher report no lost Driver, no stale lease and no takeable CR for it.
- **C4**: the CR is shown as `requested`, then as given after `order done`. A CR handed over from `blocked` with no Driver at work is given at once.
- **C5**: a handover frees the slot in the batch, on the surface and in the Board's slot history. With a queued CR waiting, the returned CR takes the first free slot before it; with none free, it waits. In a stack, the CR keeps its place through a handover and a return, and until the return no restack of it or of the CRs above it is asked for, and `push --unit stack` on it is refused.
- **C6**: `order return` on a real git worktree: each refusal of section 5; a normal return with commits pushed by plain git, whose event names both heads, the commits and the note; a return with nothing changed; a return whose worktree is not on this machine.
- **C7**: after a return with a new head, an earlier gate pass and verdict do not let `handback ready` through, a clean rebase included. The same holds with the head unchanged, the specification amended or not. The round count is the same before and after the return; at the limit, `order return` prints the `order rounds` command, and once it is run the new Driver can start a round.
- **C8**: both orders wake the steering session's watcher in Foreman and in direct mode, and print `not delivered` and the line to send when none is subscribed.
- **C9**: a real run on T3 Code, transcripts kept, on a scratch project. A Driver at work is paused. A session opened by hand with the pasted block asks it a question and gets the answer in its own thread. The Driver refuses a request to write. The session adds a feature the specification did not have, writes the note, amends the specification, pushes and returns. A new Driver keeps the addition, proves it under its new id, and names it in the PR body as the user's.
- **C10**: the unreachable path, on a Driver whose thread was ended: the mark is recorded and shown, the lease stays suspended, and the return and the new `take` work.
- **C11**: `order drop` and `order merged` during a handover end it and leave no suspended lease.
- **C12**: Chantier Web shows the state in English and French, with before and after screenshots taken as `.agents/guidelines/screenshots.guidelines.md` asks.
- **C13**: `just scenario` gains one handover and return in its run. The byte figures of `test_brief_bytes.py` are set for the cards that changed, and the PR gives the size of the references before and after.
- **C14**: no shipped card, topic or command starts a handover without the user's word: the Verifier reads each place that names `order handover` at the head.

Host matrix for talking to the paused Driver:

| Host | What is shown |
| --- | --- |
| T3 Code, same environment | C9 |
| T3 Code, another linked environment | a message and its answer, when a linked environment is available; else `UNVERIFIED`, in Known gaps |
| Claude Code, Copilot | the unreachable path by the CLI (C10); the host rows stay marked untested |

Gates: `just check`, as the project's rules ask it of each role; the long gate, since the CLI, the cards and the scenario change, with the local Windows `scenario` run where `AGENTS.md` asks for it; `just mod` only if `hooks/` or `types/` changes, which nothing here needs.

## Notes for the batch

CR-676 (a study is an exploratory session) edits some of the same cards and command files. Neither needs the other's result, so this is no dependency.

## Questions for the Chief of Staff

None: Q15 to Q20 answer the six points the first draft left open.
