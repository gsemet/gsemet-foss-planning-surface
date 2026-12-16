# Foreman fills free slots at once; idle slot alarm

Short name: `free-slots`. Decisions: `02-answers.md`, Q1 to Q8; Q8 replaces the earlier ones where it differs.

## Goal

When a slot of the running batch is free and a CR can be taken, the Foreman takes it at once, by itself, with no go from the Chief of Staff. Only the record keeps a CR back: an unmet `after`, a hold or a park. If a slot still stands free for 20 minutes, the Chief of Staff is woken once. The batch's retro draft shows how long slots stood idle.

In batch-36 at least one of two slots stood free for about 5 h 45 while CRs were queued, although `next` printed a take line and the Foreman's card asked for every free slot to be filled (see Evidence).

## Order and base

- In batch-36, recorded `after` CR-642 (`order after`): both change `status/due.py`, `commands/next_advice.py` and the watcher, and this CR uses CR-642's `core/slot_series.py` and `core/surface_words.py`.
- CLI paths below are relative to `skills/chantier/scripts/cli/src/chantier/`, as they stand on CR-642's branch (read at 26320f66). Cards are under `skills/chantier/references/`.
- CR-640 (queued in batch-36) also changes `tests/test_help_topics.py` (card size figures) and perhaps `status/advice.py`. The backlog CR lighter-context also changes the `next` and `take` bullets of `AGENTS.md`. Neither is a dependency: whichever lands second rebases.

## Terms

- **Holds a slot**: a `working` CR and an open QA order, as `rails.held` counts today. No change to that count.
- **Holds no slot**: the stack driver, the demo driver (today's `demo-explorer`, and the role of the backlog CR `demo-driver-show-the-owner-what-a-stack-`), a ready CR and a blocked CR. No slot is ever reserved for a blocked CR.
- **Cleared CR**: a blocked CR the user has cleared, as the record shows it:
  - a round granted: an `order` event of kind `rounds` for that CR, later than its latest blocked hand-back, and a round left under its limit (`records.round_limit`);
  - a wait cleared: it had a wait, none is open (`waits.open_counted`), and the last one was cleared after its latest blocked hand-back; a parked CR whose wait is cleared is included;
  - unheld (`order unhold`): `topics/hold.md` already says it is taken back before any queued CR.

  The text of `blocked_reason` does not tell a granted round: it is mostly free text, and `order rounds` leaves it unchanged. A CR cleared on one ground but still held, or with another wait open, is not cleared.
- **Takeable CR**: a cleared CR, or a queued CR with every `after` met, that `take` would accept for a free slot. Held and parked CRs, and those the budget or amount limits stop, are not takeable.
- **Order of the takeable CRs**: the cleared ones first, then the queued ones, each group in batch order.

## What changes

### 1. One list of the takeable CRs

`status/words.py` gets one function that returns the takeable CRs in order, each with why it is takeable (queued, or the clear). `next_to_start` stays the first queued one for its present callers, computed from the same rules. The due list, the alarm and the live side of any other reader use this function; none has its own rule.

CR-642's `Load.ready` (`core/surface_slots.py`) counts a project with a cleared CR as having a CR ready to start, so its reservation and its wake line name that CR first (question 2).

`take` itself does not change: the same refusals and the same slot cap. A cleared CR that finds the slots full waits for the first free one; no third Driver is started on two slots.

### 2. `next`: the take line

In `status/due.py::_takes`, the line naming one CR becomes one item naming them all. Example, with one of two slots held:

```
due: a free slot (1 of 2 held): take now, in this order, as far as the slots go: CR-637 (cleared: round granted), CR-638, CR-640 (`take CR-637 --note "rounds exception: <cause>" --epoch 3`). Only an unmet `after`, a hold or a park keeps a CR back; in doubt, send `chain <cr> after <cr>: <reason>` and take the next one.
```

- Every takeable CR is listed, with no cut. A cleared one carries its ground: `round granted`, `wait cleared` or `unheld`.
- The command is the first CR's, in full. For a cleared CR it carries the `--note` its topic asks for: `rounds exception: <cause>`, `wait cleared: <what>` or `unhold: <O-n>`.
- In direct mode the last sentence ends `in doubt, record it (`order after`, `order hold`) and take the next one`: there is no one to send a `chain` to.
- It stays one item, so the `due <n>` count of the state line and the `(+N more…)` of the `next:` line keep their meaning. `advice.first_due` prints it whole.
- With no free slot, or no takeable CR, there is no take line, as today.
- When the surface's limit holds the project back (`surface_words.take_held_back`), CR-642's sentence is printed and there is no take line, as on its branch. `take_held_back` must judge the first takeable CR, a cleared one included.

### 3. `next`: the stack driver's line

The `take stack` line gets the words `it holds no slot: start it now, even with every slot held`. When it is due does not change. `take stack` already runs no slot check; a test keeps it so.

### 4. The idle-slot alarm

The Chief of Staff's watcher tells a slot left idle, the way it tells `stack overdue`: from the record and the events only, at the same read every `SEAT_CHECK_S`, with nothing recorded, no journal line and no message to an agent.

- **Condition**: the batch runs, in any mode; a slot is free; at least one CR is takeable; the surface's limit does not hold the project back; and this has been true without a break for 20 minutes (a constant, `IDLE_MIN = 20`, not a setting).
- **Episode**: it starts when the condition becomes true and ends when it stops being true (slots filled, no takeable CR left, project held back, batch paused). A change in the list of CRs, or in how many slots are free, does not start a new one. The start is computed from the events, so a watcher started late gives the right time.
- **Line**, Foreman mode:

  ```
  watch: slot idle since 23:07: CR-637, CR-638 takeable; for the Chief of Staff: tell the Foreman to take them now, or record the wait first (`order after`, `order hold`); ask the owner nothing
  ```

  In direct mode the tail is `take it yourself (`take <cr> --epoch <n>`); ask the owner nothing`, with the first takeable CR's command as `next` prints it. The time is local (`clock.local_hhmm`), like `stack overdue`.
- **Once per episode**; it wakes the Chief of Staff, like `stack overdue`. A slot filled and later idle again for 20 minutes is told again.
- The Foreman's, an issue Griller's and a seatless watcher never tell it.
- An unreadable record or event file tells nothing, and the next read tries again.
- What was told is kept in the watcher's memory, per run, as for `stack overdue` (question 3).
- Code: the rule beside `stack_upkeep.overdue`, the reading and the memory of what was told in `forge/watch_stack.py`, the texts in `forge/watch_lines.py`. The help text of `declare/watch.py` names the line beside `stack overdue`.

### 5. `retro draft`: the idle-slot time

`retro draft` prints, after its `cost:` line, the time a slot stood free while a CR was takeable, over the events it covers. Shape, with the figures of one episode of batch-36:

```
idle slots: 5 h 48, 1 h 22 of it with every slot free, in 1 episode
- 2026-12-15 23:07 UTC, 5 h 48: CR-637, CR-638, CR-639, CR-640, CR-641, CR-642, CR-643, CR-644
```

- Episodes as in part 4, without the 20-minute threshold. Each line gives the start, the length and every CR that was takeable at some moment of it. Episodes under one minute are counted in the total and given as a number (`and 3 under a minute`), not listed. With none: `idle slots: none`.
- With `--write` these lines go into the draft with the rest. They are facts, not retro points: no `home:`, `count:` or `why not code:` field.
- The free slots over time come from `core/slot_series.py`, with the inputs of `core/surface_inputs.py::for_batch`. No second calculation of the slots. Stretches it marks as held back by the surface are not idle time, and neither are pauses.
- That series gives counts, not which CRs were takeable. A pure function derives them from the same events (added, `after` set or met, hold, unhold, park, wait opened and cleared, round granted, taken, handed back, merged, cancelled). At the present moment it must agree with part 1's function; a test checks this.
- What the events do not tell (a budget limit reached at that time) is not guessed; the function's docstring says so.
- An episode already open where the covered window starts is cut at that start.
- No new command or option.

### 6. Cards

- `foreman.md`, "You own", the sentence "start every CR `take` accepts, up to the free slots" is replaced by one that says: fill every free slot at once, in the order `next` gives, with no go to wait for; only an unmet `after`, a hold or a park in the record keeps a CR back, never your own doubt, a rebase to avoid, a slot kept for a blocked CR or a chat message; a doubt goes by `chain`, and you take the next CR meanwhile; the stack driver holds no slot and starts at once, even with every slot held.
- `foreman.md`, Never 5: a chat "hold CR-x" from the Chief of Staff is answered "record it"; until it is recorded the CR is takeable and is taken. "stop" and "hold" for the whole batch stay as they are.
- `chief-of-staff.md`: record a wait between CRs (`order after`, `order hold`) **before** telling the Foreman of it; a wait only said in chat holds nothing back.
- `topics/chain.md`: after "leave the CR queued", take the next takeable CR meanwhile. The CR in doubt stays takeable until the `after` is recorded.
- `topics/watcher-events.md`: a `slot idle` bullet beside `stack overdue`, with what the Chief of Staff does in each mode.
- `topics/direct-mode.md`: the Chief of Staff fills the free slots itself by the same rule.
- `concepts.md`, the slots paragraph: what holds a slot and what does not (Terms above).
- `topics/stack.md`: the stack driver holds no slot.
- `topics/stack-deliver.md`: one clause: a `deliver by` order changes which takeable CR goes first, and never leaves a slot empty while a CR is takeable (question 4).
- `topics/rounds-exception.md`, `take-back.md`, `park-back.md`, `lost-context.md`: a cleared CR takes the first free slot, before any queued CR. Change only where the card does not say it already.
- `topics/retro.md`: the draft gives the idle-slot time.

No Driver card changes. Sentences are replaced rather than added where possible: the Foreman reads its card at every start. The PR gives the size of `foreman.md` and `chief-of-staff.md` before and after, and raises the figures in `tests/test_help_topics.py` only by that growth.

### 7. `AGENTS.md`

Matching sentences in three places: the watcher (the `slot idle` line beside `stack overdue`: the Chief of Staff's watcher only, no journal line, nothing recorded, no message to an agent, built on the user's answers free-slots-Q4 and Q8, 2026-12-16, with batch-36's 5 h 45 as its measure), the `next` bullet (every takeable CR, cleared ones first) and the `retro draft` bullet (idle-slot time, built on free-slots-Q6).

## Checks

Unit tests (parametrized, in-process, in the existing files where one fits):

1. Takeable list and take line: queued only; an unmet `after`, a held and a parked CR left out; a round granted, a wait cleared and an unheld CR listed first with the right `--note`; a round granted before the latest blocked hand-back does not count; a cleared CR with another wait open is left out; slots full, no line; direct-mode wording; surface held back, no line.
2. `take stack` accepted with every slot held, and its due line carries the new words.
3. Alarm: nothing at 19 minutes, one line at 20, nothing again in the same episode, one more in a new episode; both tails; nothing when paused, held back by the surface, or for another kind of watcher; a list that changes starts no new episode.
4. `retro draft`: the batch-36 times below as a prepared event list (prepared data: those events are not in this repository); a pause, a surface hold-back and a window starting mid-episode; no episode.
5. The last point of the derived takeable CRs equals the live list, over the prepared states of check 1.
6. Cards and help: a test reads the shipped `foreman.md`, `chief-of-staff.md`, `topics/watcher-events.md` and the `watch` help at the head under test, not a copy, and finds the rule, the record-first sentence and the `slot idle` line as the code prints it.

Existing tests that quote `a free slot (1 of 2 held): take CR-2 …` (`test_next_advice.py`, `test_next_stack_upkeep.py`, `test_stack_due.py`, `test_cli_units.py`) take the new text.

Scenario (`scenario/run_scenario.py`, and its `README.md`): the uses of `a free slot (` follow the new text, and the part that plays the Chief of Staff's `stack overdue` also plays one `slot idle` line. The CR changes the CLI and the cards, so the long gate applies.

Verifier, at the pushed head, read-only: run the new calculation on batch-36's real `events.jsonl`. The episode that starts at the hand-back of CR-636 must read 5 h 48, within 5 minutes, of which about 1 h 20 with both slots free.

## Decisions

| Answer | Decision | Where |
|---|---|---|
| Q1 | Running batch batch-36, as soon as specified. A slot left free is confirmed; a Driver idle after its hand-back is not observed. | Order and base, Evidence |
| Q2 | Only an unmet `after`, a hold or a park keeps a queued CR back. A doubt goes by `chain`, and another CR is taken meanwhile. No slot reserved for a blocked CR. | 1, 2, 6 |
| Q3 | A cleared blocked CR takes the first free slot, before any queued CR. The cap is never exceeded. | Terms, 1, 2 |
| Q4 (a) | The `next` line lists every takeable CR in order, with the rule; one sentence in the Foreman card. | 2, 6 |
| Q4 (b), Q8 | Alarm after 20 minutes, once per episode, which wakes the Chief of Staff, not the Foreman. In direct mode the Chief of Staff takes the CR itself. | 4 |
| Q4 | Not chosen: the idle time in `status` and the mini status line. | Out of scope |
| Q5 | The rule on Drivers stopping after hand-back is dropped; no Driver card text. | Out of scope |
| Q6, Q8 | `retro draft` prints the idle-slot time per episode, from `core/slot_series.py`; no new command. | 5 |
| Q7, Q8 | Only a recorded order holds a CR back, never chat; the Foreman answers "record it". The Chief of Staff records the wait before telling it. | 6 |
| Q8 | A working CR and a QA order hold a slot; the stack driver and the demo driver do not. The stack driver starts at once. | Terms, 3, 6 |
| Q8 | `next` lists a cleared blocked CR before the queued ones. | 1, 2 |
| Q8 | Surface limit holding the project back: no take line, no alarm. | 2, 4 |
| Q8 | `after` CR-642. | Order and base |

## Out of scope

- A Driver that waits after its hand-back (Q5).
- The idle time in `status` or the mini status line (Q4).
- The user's own decisions, a merge or a further round, and the time they take.
- The demo driver itself; only the fact that it holds no slot is stated.
- The slot cap, `take`'s refusals, and CR-642's surface limit, but for the one change to `Load.ready` in part 1.

## Evidence

**Batch-36's record** (`batch.json`, `events.jsonl`; UTC, 2026-12-15 and 16; stack mode, 2 slots, Foreman mode; CR-637 to CR-644 all queued by 22:30:37, no `after` recorded on any CR):

| Time | Event | Slots held |
|---|---|---|
| 23:07:39 | CR-636 handed back | 0 |
| 23:09:41 | CR-637 taken | 1 |
| 01:45:15 | CR-637 blocked, taken back 01:45:33, blocked again 01:45:52 | 0 |
| 01:46:47 | CR-642 taken | 1 |
| 03:37:16 | CR-642 blocked | 0 |
| 04:56:01 | CR-639 and CR-641 taken, after the Chief of Staff's "Do not wait: use the two free slots now" | 2 |
| 06:27:55 | a round granted to CR-637 and to CR-642, slots full | 2 |
| 07:02:01 | CR-637 taken back, 28 s after CR-641 was ready | 2 |
| 07:08:32 | CR-642 taken back, 15 s after CR-639 was ready | 2 |
| 07:52:04 | CR-637 blocked; `next` prints `take CR-638` | 1 |
| 08:00:26 | CR-644 taken | 2 |

By hand, the grill counted about 5 h 45 with at least one slot free (23:09 to 04:56), both free from 03:37 to 04:56 (1 h 19). From the exact event times, starting at CR-636's hand-back, it is 5 h 48 and 1 h 22: the same episode, plus the three short moments at 23:07 and 01:45 with both free.

**Why the Foreman did not take**, from its own thread: the second slot was "for CR-637", blocked; "CR-638 waits for CR-642's code", with no `after` recorded, and then none of the others was taken; later CRs "would only add rebases"; it waited for the Chief of Staff's go. In the morning it counted the stack driver as "a third active agent", which held a `take stack` back from 06:27 to 07:52 (85 minutes), and the Chief of Staff had ordered "CR-638 after CR-642, CR-640 after both" in chat only.

**The information was there.** `next` printed `due: a free slot (n of 2 held): take CR-638` (read in the Foreman's messages of 01:55 and 02:25; inferred from the code at its other wakes), and the card already asked for every free slot to be filled. So the line now states the rule, and the alarm goes to another session.

**Drivers stop after the hand-back.** Four hand-backs (CR-634, 635, 636, 642): each run ended 2 to 3 s later, each thread was settled 29 to 54 s later.

**Code read** at CR-642's head 26320f66: `_takes` names one CR, from `next_to_start`, which reads queued CRs only, so no due line names a cleared one; `take stack` returns before the slot check; `slot_series` gives counts, not CRs; `forge/watch_stack.py` keeps what it told in memory, per run.

**Host or default matrix**: none. The change depends on no host and no configured value; the 20 minutes is a constant. Where no Chief of Staff's watcher runs there is no alarm, as for `stack overdue`.

## Questions for the Chief of Staff

The text above follows the proposal of each until it is answered.

1. **Other ways the user clears a blocked CR.** The answers name a granted round and a cleared wait. I added an unheld CR, because `topics/hold.md` already gives it the same priority. Should an answer given by `order note`, or a raised budget, also put the CR on the take line? Proposal: no. Nothing in the record says such an answer clears the CR; its order stays a due item of its own.
2. **The surface limit and a cleared CR.** CR-642 reserves a surface slot for a project with a queued CR ready to start. Should a cleared CR count as ready there too? Proposal: yes. Otherwise a project whose only takeable CR is a cleared one gets no reservation, although its CR comes first. It is a small change to CR-642's `Load.ready`.
3. **"Once per episode" when the watcher restarts.** `stack overdue` is told once per run, because nothing is recorded. The same memory here means a restarted watcher tells an episode still open a second time. Proposal: accept it, as for `stack overdue`.
4. **`deliver by`.** `topics/stack-deliver.md` gives free slots first to the CRs that can be ready by the order's time. Proposal: that choice stays the Foreman's among the takeable CRs, against the order of the line, but never leaves a slot empty while a CR is takeable.