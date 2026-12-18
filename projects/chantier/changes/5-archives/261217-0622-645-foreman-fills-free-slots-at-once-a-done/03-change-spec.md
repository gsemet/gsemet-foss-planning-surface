# Foreman fills free slots at once; idle slot alarm

Short name: `free-slots`. Decisions: `02-answers.md`, Q1 to Q16; a later answer replaces an earlier one where they differ. Q16 holds the Griller's own choices after a second critic pass, made on the user's "do everything automatically so that it goes in the current batch"; they are not the user's own answers.

## Goal

When a slot of the running batch is free and a CR can be taken, the Foreman takes it at once, by itself, with no go from the Chief of Staff. Only the record keeps a CR back: an unmet `after`, a hold or a park. A hold can be recorded on a queued CR too. If a slot still stands free for 20 minutes, the Chief of Staff is woken once. The batch's retro draft shows how long slots stood idle.

In batch-36 at least one of two slots stood free for 6 h 09 while CRs were queued, and both for 1 h 22 of it, although `next` printed a take line and the Foreman's card asked for every free slot to be filled (see Evidence).

## Order and base

- In batch-36, recorded `after` CR-642 (`order after`; the CR's `depends.json` already names it): both change `status/due.py`, `commands/next_advice.py` and the watcher, and this CR uses CR-642's `core/slot_series.py` and `core/surface_words.py`.
- CLI paths below are relative to `skills/chantier/scripts/cli/src/chantier/`, as they stand on CR-642's branch (read at 26320f66). Cards are under `skills/chantier/references/`.
- CR-640 (queued in batch-36) also changes `tests/test_help_topics.py` (card size figures) and perhaps `status/advice.py`. CR-637 renames the board in `AGENTS.md` and the cards. The backlog CR lighter-context also changes the `next` and `take` bullets of `AGENTS.md`. None is a dependency: whichever lands second rebases.

## Terms

- **Holds a slot**: a `working` CR and an open QA order, as `rails.held` counts today. No change to that count.
- **Holds no slot**: the stack driver, the demo driver (today's `demo-explorer`, and the role of the backlog CR `demo-driver-show-the-owner-what-a-stack-`), a ready CR and a blocked CR. No slot is ever reserved for a blocked CR.
- **Cleared CR**: a blocked CR that can go on, as the record shows it. "Latest hand-back" is its latest blocked one. The grounds:

  | Ground | What the record shows | `--note` of the take |
  |---|---|---|
  | round granted | an `order` event of kind `rounds` for the CR, later than its latest hand-back, and a round left under its limit (`records.round_limit`) | `rounds exception: <cause>` when the CR got an `order note` that starts `rounds exception:` later than its latest hand-back (an older one does not count); else it is the user's own grant: `escalate: rounds` |
  | wait cleared | it had a wait, none is open (`waits.open_counted`), and the last one was cleared after its latest hand-back; a parked CR included | `wait cleared: <what>` |
  | unheld | `order unhold` of a CR held while working (`topics/hold.md`) | `unhold: <O-n>` |
  | context | its latest hand-back says `context: …` or `context: closing: …` (`topics/lost-context.md`) | `resume: context` or `resume: closing` |

  - A wait that has landed on the forge counts once the record shows it cleared, not before.
  - Context, the exception of `lost-context.md`: a second end of the same kind with nothing new since the first (no head, round or note; for `closing`, no step note) is a question to the Chief of Staff, not a take. Such a CR is not cleared.
  - A CR cleared on one ground but held, or with another wait open, is not cleared.
  - The text of `blocked_reason` does not tell a granted round: it is mostly free text, and `order rounds` leaves it unchanged. An `order note` or a raised budget clears nothing.
- **Takeable CR**: a cleared CR, or a queued CR with every `after` met, that `take` would accept for a free slot. A held CR, a parked CR with a wait still open, and a CR the budget or amount limits stop are not takeable; a parked CR whose waits are all cleared is. A cleared CR whose old agent is still recorded is takeable; the line then names the step that comes first (part 2).
- **Order of the takeable CRs**: the cleared ones first, then the queued ones, each group in batch order.

## What changes

### 1. One list of the takeable CRs

`status/words.py` gets one function that returns the takeable CRs in order, each with why it is takeable (queued, or its ground). Every reader of "which CR is next" uses it; none has its own rule:

- the due list (part 2) and the alarm (part 4);
- the board's "next" tag (`board/crs.py`: `next_to_start` in `_row`, `held_back` in `cr_rows`), so the tag goes to a cleared CR when it is first. The web client shows the field it gets (`js/ui/parts.js`, `js/views/batch.js`); it is checked, and changed only if its words are wrong for a blocked CR;
- the idle-slot reason and the surface's hold-back sentence (`surface_words.idle_text`, `take_held_back`), which judge the first takeable CR;
- CR-642's `Load.ready` (`core/surface_slots.py`): a project with a cleared CR counts as having a CR ready to start, so its reservation and its wake line name that CR. Today that code reads a project's `events.jsonl` only when it has a queued CR ready; it also reads it when the project has a blocked CR, since the grounds come from the events.

`stack_final.py` decides whether a stack delivered as `final` can still move, so it follows the same rules:

- `can_start` is false for a held queued CR: it does not keep the batch moving, and the final ask names it as held;
- `comes_back` is true for a cleared CR of any ground, besides the cases it has today (a `waits:` reason, an open pipeline wait), which stay. It then needs the events, which `holds` already has;
- `moving` follows from the two.

`next_to_start` leaves out a held queued CR, which it does not do today.

`take` itself does not change: the same refusals and the same slot cap. A cleared CR that finds the slots full waits for the first free one; no third Driver is started on two slots.

### 2. `next`: the take line

In `status/due.py::_takes`, the line naming one CR becomes one item naming them all. Example, with one of two slots held:

```
due: a free slot (1 of 2 held): take now, in this order, as far as the slots go: CR-637 (cleared: round granted), CR-638, CR-640 (`take CR-637 --note "escalate: rounds" --epoch 3`). The user's priority note on a CR goes before this order. Only an unmet `after`, a hold or a park keeps a CR back; in doubt, send `chain <cr> after <cr>: <reason>` and take the next one.
```

- Every takeable CR is listed, with no cut. A cleared one carries its ground: `round granted`, `wait cleared`, `unheld` or `out of context`.
- The command is the first CR's, in full, with the `--note` of the table above.
- When `take` would refuse the first CR because an agent is still recorded on it (`rails.check_take`), the command is preceded by ``first `agents set <cr> - --epoch <n>` ``.
- `next` does not sort by the user's priority (`order note`) or by a `deliver by` order: the Foreman applies them among the listed CRs.
- In direct mode there is no one to send a `chain` to. The last clause reads ``in doubt about a dependency, record it (`order after`) and take the next one``.
- It stays one item, so the `due <n>` count of the state line and the `(+N more…)` of the `next:` line keep their meaning. `advice.first_due` prints it whole.
- With no free slot (a batch with `order slots --note 0` included), or no takeable CR, there is no take line, as today.
- When the surface's limit holds the project back (`surface_words.take_held_back`), CR-642's sentence is printed and there is no take line, as on its branch.

### 3. `next`: the stack driver's line

The `take stack` line gets the words `it holds no slot: start it now, even with every slot held`. When it is due does not change. `take stack` already runs no slot check; a test keeps it so.

The line also shows with the batch at 0 slots (the user's "hold"), and the stack driver may start then for CRs already ready: a hold stops new CR work only, and the stack stays up to date. Only the take line and the idle-slot alarm are silent during a hold.

### 4. The idle-slot alarm

The Chief of Staff's watcher tells a slot left idle, the way it tells `stack overdue`: from files it reads every `SEAT_CHECK_S`, with nothing recorded, no journal line and no message to an agent.

- **Condition**: the batch runs, in any mode; a slot is free; at least one CR is takeable; the surface's limit does not hold the project back; and this has been true without a break for 20 minutes (a constant, `IDLE_MIN = 20`, not a setting).
- **Episode**: it starts when the condition becomes true and ends when it stops being true (slots filled or set to 0, no takeable CR left, project held back, batch paused). A change in the list of CRs, or in how many slots are free, does not start a new one. The start is computed from the events, so a watcher started late gives the right time.
- **After a surface hold-back, or a budget or release-amount stop**: the moment it ends is not in this batch's events. The 20 minutes then start when the watcher first sees it gone, kept in its memory; the line gives that time.
- **Line**, Foreman mode:

  ```
  watch: slot idle since 23:07: CR-637, CR-638 takeable; for the Chief of Staff: tell the Foreman to take them now, or record the dependency first (`order after`; `order hold` only on the user's word); ask the owner nothing
  ```

  In direct mode the tail is ``take it yourself (`take <cr> --epoch <n>`); ask the owner nothing``, with the first takeable CR's command as `next` prints it. The time is local (`clock.local_hhmm`), like `stack overdue`.
- **Once per episode**; it wakes the Chief of Staff, like `stack overdue`. A slot filled and later idle again for 20 minutes is told again. What was told is kept in the watcher's memory, per run: a restarted watcher may tell an open episode a second time, as `stack overdue` does.
- The Foreman's, an issue Griller's and a seatless watcher never tell it.
- An unreadable file tells nothing, and the next read tries again.
- **Files read**: this batch's record and `events.jsonl`, and, for the surface's limit (`surface_slots.view`, `held_back`), the surface root's `chantier.yaml` over the shipped defaults, the open `4-batch/batch.json` of each project of the surface, the `events.jsonl` of those with a queued CR ready to start or a blocked CR, and `chantier/surface-slots.json` in the git folder. No journal file, no forge, no server, no lock, no write.
- **Code**: the rule beside `stack_upkeep.overdue`; the reading and the memory in `forge/watch_stack.py`, whose `_overdue` returns early outside a running stack batch, so the new check must run before or beside that return, and whose module docstring lists what it reads; the texts in `forge/watch_lines.py`. The help text of `declare/watch.py` names the line beside `stack overdue`.

### 5. `retro draft`: the idle-slot time

`retro draft` (`commands/retro.py`) prints, after its `cost:` line, the time a slot stood free while a CR was takeable, over the events it covers. Shape, with the figures of one episode of batch-36:

```
idle slots: 6 h 09, 1 h 22 of it with every slot free, in 1 episode
- 2026-12-15 22:47 UTC, 6 h 09: CR-637, CR-638, CR-639, CR-640, CR-641, CR-642, CR-643, CR-644
```

- Episodes as in part 4, without the 20-minute threshold. Each line gives the start, the length and every CR that was takeable at some moment of it. Episodes under one minute are counted in the total and given as a number (`and 3 under a minute`), not listed. With none: `idle slots: none`.
- With `--write` these lines go into the draft with the rest. They are facts, not retro points: no `home:`, `count:` or `why not code:` field.
- The free slots over time come from `core/slot_series.py`, with the inputs of `core/surface_inputs.py::for_batch`. No second calculation of the slots. Stretches it marks as held back by the surface are not idle time; nor are pauses, a batch set to 0 slots, and stretches whose slot total the series does not know.
- That series gives counts, not which CRs were takeable. A pure function derives them from the same events (added, `after` set or met, hold, unhold, park, wait opened and cleared, round granted, taken, handed back, merged, cancelled). At the present moment it must agree with part 1's function; a test checks this.
- What the events do not tell is not guessed, and the function's docstring says so: a budget limit reached at that time; a slot reserved for another project of the surface; a past hold-back caused by a project whose batch has since closed. Such time may count as idle.
- An episode already open where the covered window starts is cut at that start.
- No new command or option.

### 6. `order hold` and `order unhold` on a queued CR

Today `order hold` refuses a queued CR (`commands/orders_hold.py::_check_holdable`), so nothing in the record can keep back a queued CR that waits for no other.

- `order hold <cr>` accepts a `queued` CR, in every mode, dependents or not. It records the hold as for the others (`held`, the `hold` event). There is no Driver to stop and no place in the stack to leave, so it asks for neither. Its line says: held, out of the order until `order unhold`; what is `after` it waits with it.
- The refusals for a release, a merged CR and the other statuses stay as they are. `park` stays for a working or blocked CR only.
- `order unhold <cr>` of a CR held while queued: queued again, placed as `place_on_top` places the others, and takeable once its `after` is met. Its line says so, and asks for no stack driver and no `--note "unhold"`.
- Already right, kept by tests: `take` refuses a held CR (`stacks.refuse_held`); a CR `after` a held one waits (`rails.waits_for`); a release waits for one (`rails._check_no_held`).
- Texts that suppose a held CR was working or ready, to make true for a queued one: `stack_apart.held_lines`, `stacks.held_text`, `words.step` and `phase_text` (it reads "Held", not "Queued"), `words.icon`, `label`, `state_label` and `no_start` (the held mark and word, never "queued" or "Waiting for a free slot."), `status/now_next.py::_apart_now_next`, `surface_words.idle_text` (not "its turn"). `orders_reorder.release_holds`, which lifts the holds of ready CRs when the batch leaves the stack, keeps a queued CR's hold and says why.
- `topics/hold.md`, `stack-changes-chief.md`, `order-drop.md`, the `order` help text, `docs/use-cases-foreman.md` and `docs/use-cases-direct.md` say that a queued CR can be held, wherever they list what can.

### 7. Cards

- `foreman.md`, "You own", the sentence "start every CR `take` accepts, up to the free slots" is replaced by one that says: fill every free slot at once, in the order `next` gives, with no go to wait for; the user's priority note on a CR goes first among the takeable ones; only an unmet `after`, a hold or a park in the record keeps a CR back, never your own doubt, a rebase to avoid, a slot kept for a blocked CR or a chat message; a doubt goes by `chain`, and you take the next CR meanwhile; the stack driver holds no slot and starts at once, even with every slot held.
- `foreman.md`, Never 5: a chat "hold CR-x" from the Chief of Staff is answered "record it"; until it is recorded the CR is takeable and is taken. The user's chat "hold" or "stop" for the whole batch is obeyed at once, and the Foreman has the Chief of Staff record it (`order slots --note 0`) until the user lifts it. It stops new Drivers only: the working CRs run on, and the stack driver may still start for CRs already ready.
- `chief-of-staff.md`:
  - record a wait between CRs **before** telling the Foreman of it; a wait only said in chat holds nothing back;
  - a real dependency (`order after`) is recorded on your own; `order hold` needs the user's word;
  - the user's "hold" or "stop" for the whole batch is recorded as `order slots --note 0`, and the former number is set again when the user lifts it.
- `topics/chain.md`: after "leave the CR queued", take the next takeable CR meanwhile. When the CR in doubt is the only takeable one, do not start it: wait for the Chief of Staff's answer, which records the `after` or refuses, at once. `next` may still list the CR until then; a forgotten answer is caught by the 20-minute alarm.
- `griller-skill.md`, and `griller.md` for a run started from the board, beside the sentence on `depends.json`: when a CR is specified, write in its `depends.json` every needed result its own files state, and remove or reword an "after" in those files that rests on shared files only. `depends.json` still names only a needed result, never a shared file: that rule of `concepts.md` and `topics/batch-plan-cut.md` does not change. `order add` already records it as the `after` (`commands/opening.py::declare_dependencies`), so no code changes. The Chief of Staff gets no such check at `order add`.
- `topics/watcher-events.md`: a `slot idle` bullet beside `stack overdue`, with what the Chief of Staff does in each mode.
- `topics/direct-mode.md`: the Chief of Staff fills the free slots itself by the same rule.
- `concepts.md`, the slots paragraph: what holds a slot and what does not (Terms above).
- `topics/stack.md`: the stack driver holds no slot.
- `topics/stack-deliver.md`: one clause: a `deliver by` order, like the user's priority note, chooses which takeable CR goes first, and never leaves a slot empty while a CR is takeable.
- `topics/rounds-exception.md`, `take-back.md`, `park-back.md`, `lost-context.md`: a cleared CR takes the first free slot, before any queued CR. Change only where the card does not say it already.
- `topics/retro.md`: the draft gives the idle-slot time.

No Driver card changes. Sentences are replaced rather than added where possible: the Foreman reads its card at every start. The PR gives the size of `foreman.md` and `chief-of-staff.md` before and after, and raises the figures in `tests/test_help_topics.py` only by the growth.

### 8. `AGENTS.md`

- The watcher: the `slot idle` line beside `stack overdue` (the Chief of Staff's watcher only, no journal line, nothing recorded, no message to an agent), built on the user's answers free-slots-Q4 and Q8 (2026-12-16), with batch-36's 6 h 09 as its measure. The sentence on what that watcher reads ("the open batch's record and events, and no journal file, forge or server") also names the files of the surface's limit listed in part 4.
- The `next` bullet: every takeable CR, cleared ones first.
- The `retro draft` bullet: the idle-slot time, built on free-slots-Q6, and the other files it now reads, read-only, through `surface_inputs.for_batch`: the surface root's `chantier.yaml`, the open `4-batch/batch.json` and `events.jsonl` of the surface's other projects, and each project's `forge-journal.jsonl` (its `surface.slots` changes).

## Checks

Unit tests (parametrized, in-process, in the existing files where one fits):

1. Takeable list and take line: queued only; an unmet `after`, a held CR and a parked CR with a wait open left out; a parked CR with its waits cleared listed; each ground of the table listed first with its `--note`, both cases of a granted round included; a `rounds exception:` note older than the latest hand-back gives `escalate: rounds`; a round granted before the latest hand-back does not count; a second context end with nothing new is left out; a cleared CR with another wait open is left out; an agent still recorded gives the `agents set` step; an `order note` and a raised budget clear nothing; slots full or set to 0, no line; direct-mode wording; surface held back, no line.
2. The board's "next" tag, `surface_words.idle_text` and `Load.ready` name the same first CR as the list, with a cleared CR first, in a project with no queued CR too. In `test_stack_final.py`: a batch whose only CR left is queued and held no longer moves; one with a cleared CR does.
3. `take stack` accepted with every slot held and with 0 slots, and its due line, with the new words, shows in both cases.
4. Alarm: nothing at 19 minutes, one line at 20, nothing again in the same episode, one more in a new episode; in a batch that is not a stack too; both tails; nothing when paused, at 0 slots, held back by the surface, or for another kind of watcher; after a surface hold-back, a budget stop and a release-amount stop, 20 minutes from when the watcher sees it gone; a list that changes starts no new episode.
5. `retro draft`: the batch-36 times below as a prepared event list (prepared data: those events are not in this repository); a pause, 0 slots, a surface hold-back, an unknown slot total and a window starting mid-episode; no episode.
6. The last point of the derived takeable CRs equals the live list, over the prepared states of check 1.
7. Hold on a queued CR: accepted in each mode; `take` refused; a CR `after` it waits; shown as held in `status` and on the board (`icon`, `label`, `state_label`, `no_start`); unheld, it is queued, takeable, and no stack driver is asked for; a batch leaving the stack keeps the hold; `park` of a queued CR still refused. In `test_stack_hold.py` and the `test_hold_live*.py` files.
8. Cards and help: a test reads the shipped `foreman.md`, `chief-of-staff.md`, `topics/chain.md`, `topics/watcher-events.md`, `topics/hold.md`, the Griller's cards and the `watch` help at the head under test, not a copy, and finds each rule of part 7 and the `slot idle` line as the code prints it.

Existing tests that quote `a free slot (1 of 2 held): take CR-2 …` (`test_next_advice.py`, `test_next_stack_upkeep.py`, `test_stack_due.py`, `test_cli_units.py`) take the new text.

Scenario (`scenario/run_scenario.py`, and its `README.md`): the uses of `a free slot (` follow the new text; the part that plays the Chief of Staff's `stack overdue` also plays one `slot idle` line; the part on holds (13b, 13c) also holds and unholds a queued CR. The CR changes the CLI and the cards, so the long gate applies.

Verifier, at the pushed head, read-only: run the new calculation on batch-36's real `events.jsonl`, over the events up to 2026-12-16 04:56:02 UTC (the batch went on after it). Among the episodes found, these two must be there, each within one minute: 21:34:47 to 22:03:23 (29 minutes), and 22:47:04 to 04:56:02 UTC (6 h 09, of which 1 h 22 with both slots free).

## Decisions

| Answer | Decision | Where |
|---|---|---|
| Q1 | Running batch batch-36, as soon as specified. A slot left free is confirmed; a Driver idle after its hand-back is not observed. | Order and base, Evidence |
| Q2 | Only an unmet `after`, a hold or a park keeps a queued CR back. A doubt goes by `chain`, and another CR is taken meanwhile. No slot reserved for a blocked CR. | 1, 2, 7 |
| Q3 | A cleared blocked CR takes the first free slot, before any queued CR. The cap is never exceeded. | Terms, 1, 2 |
| Q4 (a) | The `next` line lists every takeable CR in order, with the rule; one sentence in the Foreman card. | 2, 7 |
| Q4 (b), Q8 | Alarm after 20 minutes, once per episode, which wakes the Chief of Staff, not the Foreman. In direct mode the Chief of Staff takes the CR itself. | 4 |
| Q4 | Not chosen: the idle time in `status` and the mini status line. | Out of scope |
| Q5 | The rule on Drivers stopping after hand-back is dropped; no Driver card text. | Out of scope |
| Q6, Q8 | `retro draft` prints the idle-slot time per episode, from `core/slot_series.py`; no new command. | 5 |
| Q7, Q8 | Only a recorded order holds a CR back, never chat; the Foreman answers "record it". The Chief of Staff records the wait before telling it. | 7 |
| Q8 | A working CR and a QA order hold a slot; the stack driver and the demo driver do not. The stack driver starts at once. | Terms, 3, 7 |
| Q8 | `next` lists a cleared blocked CR before the queued ones. | 1, 2 |
| Q8 | Surface limit holding the project back: no take line, no alarm. | 2, 4 |
| Q8 | `after` CR-642. | Order and base |
| Q9 | `order hold` and `order unhold` act on a queued CR; a park stays for a working or blocked one. | 6 |
| Q10 | The Chief of Staff records a real dependency on its own; `order hold` needs the user's word. | 4, 7 |
| Q11 | The user's chat "hold" for the batch: obeyed at once, recorded as `order slots --note 0`; `next` and the alarm are then silent. | 2, 4, 7 |
| Q12 | The user's priority note wins among the takeable CRs; the card and the line say so; `next` does not sort by it. | 2, 7 |
| Q13 | The Griller writes in `depends.json` the needed results a CR's files state. Not the Chief of Staff at `order add`. | 7 |
| Q14 | The only takeable CR is the one in doubt: not started, the Foreman waits for the answer; the alarm catches a forgotten one. | 7 |
| Q15 | A CR out of context, or whose wait the record shows landed, is listed first with its note. | Terms, 2 |
| Q15 | The board's tag and the idle-slot reason use the same list; a cleared CR counts as ready for CR-642's reservation. | 1 |
| Q15 | An `order note` or a raised budget clears nothing; `escalate: rounds` or `rounds exception: <cause>` by who granted the round. | Terms |
| Q15 | A restarted watcher may tell an open episode again; 20 minutes restart when a surface hold-back is seen gone; files read are named. | 4, 8 |
| Q15 | `deliver by` chooses among the takeable CRs and leaves no slot empty. | 2, 7 |
| Q15 | Reference episode 6 h 09 and 1 h 22; limits of the draft's idle time said. | 5, Checks, Evidence |
| Q16 (1) | During a hold (0 slots) the stack driver may still start for CRs already ready; "silent" in Q11 means the take line and the alarm. | 3, 7 |
| Q16 (2) | The user's chat "stop" is recorded like "hold": `order slots --note 0` until lifted. | 7 |
| Q16 (3) | `depends.json` names only needed results; the Griller removes or rewords an "after" that rests on shared files only. | 7 |
| Q16 (4) | The end of a budget or amount stop restarts the 20 minutes, like a surface hold-back's. | 4 |
| Q16 (5) | `stack_final.py` follows the same rules: a held queued CR does not move the batch, a cleared CR does. | 1, Checks |
| Q16 (6) | `icon`, `label`, `state_label` and `no_start` show a held queued CR as held. | 6 |
| Q16 (7) | The Verifier looks for the two episodes among those found up to 04:56:02 UTC; an unknown slot total is not idle time. | 5, Checks |
| Q16 (8) | The alarm reads the events of projects with a blocked CR too; `AGENTS.md` names the files `retro draft` reads. | 1, 4, 8 |
| Q16 (9) | Only a `rounds exception:` note later than the latest blocked hand-back counts. | Terms, Checks |
| Q16 (10) | A parked CR is not takeable while a wait of it is open. | Terms |
| Q16 (11) | One CR, not two: the alarm and the measure stay in it. | Out of scope |

## Out of scope

- A split in two CRs (Q16).

- A Driver that waits after its hand-back (Q5).
- The idle time in `status` or the mini status line (Q4).
- The user's own decisions, a merge or a further round, and the time they take.
- The demo driver itself; only the fact that it holds no slot is stated.
- A recorded form for the user's priority, or sorting by it (Q12).
- The slot cap, `take`'s refusals, `park`, and CR-642's surface limit, but for the one change to `Load.ready` in part 1.

## Evidence

**Batch-36's record** (`batch.json`, `events.jsonl`; UTC, 2026-12-15 and 16; stack mode, 2 slots, Foreman mode; CR-637 to CR-644 all queued by 22:30:37, no `after` recorded on any CR):

| Time | Event | Slots held |
|---|---|---|
| 22:47:04 | CR-635 handed back, CR-636 still working | 1 |
| 23:07:39 | CR-636 handed back | 0 |
| 23:09:41 | CR-637 taken | 1 |
| 01:45:15 | CR-637 blocked, taken back 01:45:33, blocked again 01:45:52 | 0 |
| 01:46:47 | CR-642 taken | 1 |
| 03:37:16 | CR-642 blocked | 0 |
| 04:56:01 | CR-639 and CR-641 taken (the second at 04:56:02), after the Chief of Staff's "Do not wait: use the two free slots now" | 2 |
| 06:27:55 | a round granted to CR-637 and to CR-642, slots full | 2 |
| 07:02:01 | CR-637 taken back, 28 s after CR-641 was ready | 2 |
| 07:08:32 | CR-642 taken back, 15 s after CR-639 was ready | 2 |
| 07:52:04 | CR-637 blocked; `next` prints `take CR-638` | 1 |
| 08:00:26 | CR-644 taken | 2 |

From 22:47:04 to 04:56:02 at least one slot was free: 6 h 09. Both were free for 1 h 22 of it: from 23:07 to 23:09, about a minute at 01:45, and from 03:37 to 04:56. An earlier episode runs from 21:34:47 to 22:03:23, with CR-636 alone working. These figures replace the hand count of Q1 and Q6 (5 h 45, from 23:09).

**Why the Foreman did not take**, from its own thread: the second slot was "for CR-637", blocked; "CR-638 waits for CR-642's code", with no `after` recorded, and then none of the others was taken; later CRs "would only add rebases"; it waited for the Chief of Staff's go. In the morning it counted the stack driver as "a third active agent", which held a `take stack` back from 06:27 to 07:52 (85 minutes), and the Chief of Staff had ordered "CR-638 after CR-642, CR-640 after both" in chat only.

**The information was there.** `next` printed `due: a free slot (n of 2 held): take CR-638` (read in the Foreman's messages of 01:55 and 02:25; inferred from the code at its other wakes), and the card already asked for every free slot to be filled. So the line now states the rule, and the alarm goes to another session.

**A dependency written but not recorded.** CR-638's own answers say "after CR-642"; it had no `depends.json`, so `order add` recorded no `after`. It was taken at 09:40:28 on 2026-12-16 and stands blocked on a red CI that its block reason names as CR-642's test.

**Drivers stop after the hand-back.** Four hand-backs (CR-634, 635, 636, 642): each run ended 2 to 3 s later, and each thread was settled within a minute.

**Code read** at CR-642's head 26320f66: `_takes` names one CR, from `next_to_start`, which reads queued CRs only and does not look at a hold, so no due line names a cleared one; `take stack` returns before the slot check; `order hold` accepts only working and ready CRs; `order slots` accepts 0; `slot_series` gives counts, not CRs, and reads `order slots`; `forge/watch_stack.py` keeps what it told in memory, per run.

**Host or default matrix**: none. The change depends on no host and no configured value; the 20 minutes is a constant. Where no Chief of Staff's watcher runs there is no alarm, as for `stack overdue`.

## Questions for the Chief of Staff

None.
