# A stack batch keeps its stack up to date as CRs turn ready

Short name `stack-upkeep`. Base: `main` with CR-534 merged (`take-stack-reminder-every-time`: the due rule
already names a `take stack` each time, not only the first). Names below are functions, files and
messages of the code at that base; line numbers are left out on purpose. Merge order (Q10, not a code
dependency): this CR merges after CR-550 and CR-552, which edit some of the same files (section 5);
its Driver rebases on them. This CR is the first of two: the Chief of Staff's wake for a stack overdue
is the next CR, `stack-overdue-wake` (Q6, section 5).

## 1. Goal (the owner's terms)

In a stack batch, with dynamic additions and merges in the middle, the stack follows the deliveries
without the owner asking for it:

- as soon as two PRs are ready they are stacked; the owner may merge that stack while the deliveries
  go on;
- as soon as two other PRs are ready, a stack driver starts again and makes the next stack;
- a third PR that turns ready while a stack stands is added on top of it, with the tools that exist
  (`take stack`, `stack`, `forge-stack`);
- the Foreman is told at the moment a CR turns ready, and only when there is something to do; the
  Chief of Staff sees a stack overdue in `status` and is woken, to tell the owner, when a stack becomes
  ready to merge or its mergeable part grows.

Today the owner has to ask for it almost every batch. Batch-33's own record shows why (from its
`events.jsonl`): after the third stack driver ended (00:00), fifteen CRs were handed back ready with a
PR over 5 h 50 and no stack driver ran, through about 23 Foreman heartbeats; the Foreman took the
stack at 05:51 only. The causes, each answered below or named in section 5: the due rule was silent
after the first stack (CR-534 fixes that), the shape line is "a reminder, not the rule" and was not
acted on, one ready CR beside a standing stack was never due, a running stack driver was told nothing
about a CR that turned ready, and nothing told the Chief of Staff or the owner that a stack was overdue
or had grown.

## 2. What changes, area by area

Where a decision cites `stack-upkeep-Qn`, it is `02-answers.md`'s.

### 2.1 The due rule: one ready CR beside a standing stack (Q0, Q1, Q4)

`stacks.py` (`stack_due`, `forming`, `FORMING = 2`) keeps its per-CR test: a CR of `chain`, neither a
release nor a fix, `ready` with a PR (a draft PR included, CI not required: the stack driver checks it),
every open dependency `ready` too, not `stacked` yet. What changes is the threshold:

- no stack stands (no open CR of `chain` is `stacked`): `FORMING` (2) such CRs make a stack due, as
  today. A stack the owner merged whole, or a stack none of whose CRs is open any more, is "no stack
  stands": the next one forms at two again (Q0: "as soon as two other PRs are ready");
- a stack stands (at least one open CR of `chain` is `stacked`, after a partial merge too: what
  remains is the stack): one such CR makes a `take stack` due (Q0: "a third PR is added"; point 4 of
  `01-intent.md`).

The helper `standing(d)` and the threshold live in a new module `chantier/stack_upkeep.py` (the
record, the events and the clock only: no forge, no git), because `stacks.py` is at the 400-line limit.
`stack_due` calls it. One stack at a time per batch (Q4): the CRs that turn ready, a root on the
default branch included, join the top of the one stack, above their dependencies, in readiness order
(the order of their ready hand-back), under each release that waits for them; `chain` and `order` already
give that place, and `stack` records it. Unchanged (Q4): a fix CR, a held CR, a parked one, a CR truly
alone (nothing else of the chain has a PR and no stacked CR is open: `alone asks` allowed), and a
release keep today's rules. A PR the owner merges outside the stack is recorded as any merge
(`order merged`) and the stack is restacked without it (`help stack-merge`); nothing new there.

`stack_shape.next_step` and `shape_line` read the same rule instead of their own copy: `next_step` is
`note to the stack driver` with a driver recorded; `take stack` when `stack_due` is non-empty;
`take stack at the next ready CR or merge` when a stack stands and nothing is due;
`parallel until 2 ready with a PR` otherwise. (Today its `waiting` branch says `take stack` for one
ready CR beside a stack while `stack_due` says nothing: the two disagree. `rails_release.check_shape`'s
refusal reads `next_step` and follows.) The shape line stays a reminder; `help stack` stops calling
the line the only reminder (section 2.7).

### 2.2 A CR that turns ready while a stack driver runs (Q1)

One stack driver per batch at a time; no second driver and no extra restack. A CR that turns ready
while a driver is recorded (`stack_agent` set) is passed to it as a note,
`[foreman→stack] note ready: <cr>…`, which the driver treats as a join (`help stack-joins`: order it on
top, rebase it, `forge-stack rebuild`, turn it ready when the checks hold). A new driver starts only
when none is recorded (`agents set stack - --epoch <n>` after the reported end, then `take stack`).

The record does not hold the notes the Foreman sends. "Held by the running driver" is therefore read
from the events: a CR whose latest ready `handback` event is at or before the driver's `take` event
(the `take` event with no CR whose `lease` is the driver's, `b.log("take", None, ...)` in
`_take_stack`) is in the brief the driver was started with and needs no note; a CR handed back
ready after it needs one, and stays named until `stack` places it (`stacked`). New function
`stack_upkeep.unnoted(d, events)` returns those CRs, in `chain` order.

### 2.3 Telling the Foreman, only when there is something to do (Q2)

One function, `stack_upkeep.step_lines(d, events)`, gives the line, and four places print it, so the
words are the same everywhere:

- no stack driver recorded and `stack_due` non-empty:
  `take stack now: <crs> (<PRs>) ready with a PR, not stacked yet (`take stack --epoch <n>`)`
  (CR-534's `take_stack_words`, now naming the PRs too: the owner's "il peut pointer vers les PR");
- a driver recorded and `unnoted` non-empty:
  `note to the stack driver <agent>: <crs> (<PRs>) ready with a PR, not stacked yet; send it the note
  `ready: <cr>…` (`help stack-joins`)`;
- nothing else: no line. No line when every ready CR is already stacked or held by the running driver
  (2.2).

Where it is printed:

1. `judge <cr> --epoch <n>` (`commands/judge.py`), for a CR handed back ready that is in a stack's
   chain and not alone (`stack_open(d, c)` non-empty, the `no ask:` branch), ends with
   `next: <that line>` when there is one, through `status/advice.next_line` (one `next:` line at most).
   This is "the hand-back's `next:` line" for the Foreman: `judge` is the command it runs at each
   ready hand-back (`foreman.md`, "Asks"). The Driver's own `handback` `next:` line
   (`HANDED_BACK`: "send the hand-back line above to the Foreman; nothing else is due from you")
   speaks to the Driver and is unchanged. In direct mode the Chief of Staff steers and runs `judge`
   itself: same line.
2. `next --epoch <n>` (`status/due.py`, `_takes`) repeats it as a `due:` line at each heartbeat while
   it is not done, in place of the old take-stack item; `state:`'s `due N` counts it.
3. `status` prints it as the `stack:` line (`stacks.stack_line`, which now needs the events and moves
   to `stack_upkeep`), and `status --refresh` with it.
4. The shape line's `next` word (2.1).

The existing wakes already reach the Foreman at those moments (a Driver's hand-back, the hub's merge
line); no new wake is added for the Foreman.

### 2.4 A stack overdue: the `status` line, no wake (Q3, Q6, Q8)

Definition, in `stack_upkeep.overdue(d, events, now)`: a stack is overdue when `stack_due` is
non-empty (so: a running stack batch, no stack driver recorded) and 30 minutes have passed since it
fell due. It fell due at the later of (a) the ready hand-back (the latest `handback` event with
`result: ready`) of the CR that completed the threshold, i.e. the one that makes the due set reach
`needed` (2, or 1 beside a standing stack) when the due CRs are taken in the order they were handed
back, and (b) the last `agent` event of the unit `stack` that cleared the agent (`agents set stack -`,
the previous driver's end). 30 minutes is a constant (`OVERDUE_MIN = 30`), not a configuration key.
`now` is a parameter (the caller passes the current time; tests inject it). It returns the overdue
CRs and the time, or None. A driver recorded is never overdue: a running driver is the Foreman's note
case (2.3).

One place prints it in this CR: `status`, plain and `--refresh` (so the Chief of Staff's mini status and
report), prints one line after the `stack:` line:
`stack overdue: <crs> (<PRs>) ready since <HH:MM>`, `HH:MM` in the machine's local time, as the
writer and sync lines show a time (`clock.local_hhmm`, Q8), since the line is told to the owner. No ask
to the owner.

Not in this CR (Q6): the Chief of Staff's wake for it, the watcher edit (`hub/watch_stack.py`,
`hub/watch_lines.py`, the watcher's help) and the `AGENTS.md` watcher clause: the CR `stack-overdue-wake`
carries them, reviewed alone, and reuses `stack_upkeep.overdue`. Until it merges, the Chief of Staff
sees the overdue line at its next `status` or report and tells the Foreman, as Q3 says; nothing wakes
it for that.

### 2.5 The stack's state, and a wake when it is ready to merge (Q5, Q7)

- `status` prints, read from the record only (no forge), one line for a stack that stands
  (`stack_upkeep.state_line(repo, d)`): the mergeable part is the longest prefix of `chain` whose CRs
  all read `ready to merge` (`stack_words.ready_word`: PR out of draft, every CR under it too, none
  held), so `stack: <k> of <n> PRs mergeable: merge <cr> <PR> (the top of the mergeable part); to
  come: <crs>`, or `stack: <n> PRs stand, none mergeable yet`. No line when no stack stands. The forge
  stays the truth for the merge itself (`forge-stack show`, `help merge-stack-ready`); the line says it
  is the record's. The mini status (`status --refresh`) carries it. `STATUS.md`, `STATUS.json` and the
  CR board pane are not changed (their fields stay).
- Each time a stack becomes ready to merge, a new one or the standing one whose mergeable part grew,
  the Chief of Staff is woken and says it to the owner, in one message, no question per CR (Q5). The
  stack's ask is what wakes it (the existing path; no watcher change). A stack is "ready to merge, grown"
  by one rule, **growth only** (Q7): the mergeable prefix holds a CR that the latest
  `stack-ready-to-merge` ask sent (read or not) did not name in its `<cr>=<link>` pairs, or no such ask
  exists for it. So the mergeable prefix is longer than the one the last ask named. A shrink (a PR out
  of draft again, a CR held), a changed top after a restack (same CRs named) and the owner merging the
  top or a lower PR (merged CRs leave `chain`; those left were named) send no ask: the restack after a
  merge is silent (`merge-stack-ready-p1.md`). The rule is one function,
  `stack_upkeep.grown(d, asks)`, and both places below call it:
  - cards: at a stack driver's hand-back that leaves the mergeable part grown, the Foreman sends the
    stack's ask again, `asks "stack-ready-to-merge … merge <cr> <link> …"` with the new top (it
    supersedes the unread one: `record_ask`'s `readiness_key` rule, no CLI change), where today "any
    other hand-back (a join, a draft turned ready, a restack): no ask". A hand-back that leaves the part
    not grown (a restack, a join that stays a draft, a shrink): still no ask. The Chief of Staff tells
    the owner the PR to merge, by `merge-stack-ready-p1.md`, in one message;
  - CLI: so that the Foreman does not forget it, `status/due._judges` gets one more `judge` item for
    the stack, `stack mergeable up to <cr> (<k> PRs), no ask yet for it (`asks "stack-ready-to-merge …"`)`,
    due when no stack driver is recorded, the mergeable part is non-empty and `grown` holds. The
    existing item (complete stack, every CR ready) stays; a stack that is complete gets one item, not
    two.

### 2.6 Documentation of the rule in the code

Docstrings that say the old rule are updated with the code: `stacks.py`'s module and `stack_due`
docstrings, `scenario/README.md` (lines about the take-stack line and the shape line), and the words of
`docs/` where they quote `take stack now` or "no stack made yet". Files that quote the old words (tests,
scenario) are updated with the new ones. The watcher's help (`hub/__init__.py`, `declare/watch.py`) is
not touched here (it moves with the wake, `stack-overdue-wake`).

### 2.7 Cards (no role card, no agent file)

A card sentence changes only where an old one becomes false; the briefs' byte ceilings
(`test_brief_bytes.py`) hold. Topic files of `skills/chantier/references/topics/`:

- `stack.md`: "The heartbeat's `shape stack: …` line … is a reminder, not the rule." becomes: the rule
  is the `due:` line of `next --epoch` and the `next:` line of `judge`; the shape line repeats it.
- `stack-grows.md`: the first bullet's trigger "two CRs or more `ready` with a PR and not stacked, no
  stack driver recorded" gains "or one beside a standing stack"; "Events while a stack driver runs wait
  for its end, except a merge." becomes "except a merge and a CR handed back ready (the note
  `ready: <cr>…`)"; the one-stack-at-a-time and join-on-top-in-readiness-order rule (Q4) in a sentence.
- `stack-joins.md`: the note `[foreman→stack] note ready: <cr>…` is a join; a root on the default
  branch joins on top too (CR-552 edits this file too: merge order, section 5).
- `stack-asks.md`: the line "any other hand-back … no ask" becomes the rule of 2.5 (a hand-back that
  grows the mergeable part sends the stack's ask again, the pairs naming the part; one that does not,
  no ask).
- `merge-stack-ready-p1.md`: "the top goes on growing silently" and "A CR that turns ready reaches the
  user through the next report's partial-stack line, never as an ask." become: when the mergeable part
  grows, the stack's ask carries it (one message, said, not a question per CR); a CR that turns ready
  inside the stack without growing it still goes by the report's line.

The card that tells the Chief of Staff what the mini status holds, if one names the stack line, gets a
sentence only where an old one becomes false. The `watcher-events` topic is not touched (it moves with
the wake, `stack-overdue-wake`).

## 3. Decisions of `02-answers.md`, one by one

- **Q0** the owner's rule: 2.1 (thresholds 2 and 1, one stack at a time, merged stack means the next
  forms at two), 2.2, 2.3, 2.5.
- **Q1** what counts as ready: a CR handed back `ready` with a PR, a draft included, CI not required:
  `forming`'s test, unchanged. Bounded rebases: a CR ready while a driver runs is a note, no second
  driver, no extra restack; a new driver starts only when none runs: 2.2. The missing piece is the
  reminder reaching the steering session, not the stack driver's work: no change to the stack driver's
  procedure but accepting the note as a join.
- **Q2** who is reminded, and when: 2.3 (the hand-back's `next:` line, `next --epoch` at each heartbeat,
  only when there is something to do, names the CRs and their PRs, computed from the record the server
  also serves, the existing wakes unchanged); the Chief of Staff only on a delay: 2.4's `status` line
  here, its wake in `stack-overdue-wake` (Q6).
- **Q3** a stack overdue: 2.4 (30 minutes, one line in `status` and the report, the Chief of Staff
  tells the Foreman, no ask to the owner); its wake, "once for that delay, not again for the same CRs",
  and the `AGENTS.md` rule it amends are the CR `stack-overdue-wake`'s (Q6, section 4).
- **Q4** roots and merges out of order: 2.1 (one stack at a time; join on top above dependencies in
  readiness order, a root included; after a partial merge the remains are the stack and new CRs go on top;
  an outside merge recorded as any merge and restacked without it; fix, held, alone and release unchanged).
- **Q5** the owner learns the stack's state: 2.5 (the stack line in `status` and the mini status; the
  Chief of Staff woken, by the stack's ask, and says it at each new or grown mergeable stack; no question
  per CR).
- **Q6** one CR or several: two. This CR keeps 2.1 to 2.3, 2.5 and the `status` line of 2.4 (the printed
  text, no wake); the wake (`hub/watch_stack.py`, the watcher edit, the `AGENTS.md` clause) is the CR
  `stack-overdue-wake`, after this one, named in section 5.
- **Q7** what makes the grown-stack item due: growth only, one function `grown` for the ask's card rule
  and the `judge` item; a shrink, a changed top after a restack and the owner merging send no ask: 2.5.
  (The inconsistency of the first spec, where the item was also due when the named top differed, is
  gone.)
- **Q8** the zone of `ready since HH:MM`: the machine's local time, `clock.local_hhmm`: 2.4.
- **Q9** line limits: `hub/watch.py` (399 lines, limit 400 in `test_code_targets.py`) gets no line from
  this CR; the new `next` cases go in a new test file, not `tests/test_next_advice.py` (379 lines at the
  base): section 6. The second CR names what moves out of `watch.py`.
- **Q10** related unmerged work: named in section 5, with the merge order (this CR after CR-550 and
  CR-552).
- **Q11** the scenario's clock: the scenario backdates the `t` of the `handback` and `agent` events in
  `events.jsonl`; unit tests pass `now` to `overdue`: section 6.

## 4. `AGENTS.md`: not changed by this CR

This CR adds no clause to `AGENTS.md`. The only rule the first version of this spec amended, the
watcher paragraph (a `watch: stack overdue:` line for the Chief of Staff's watcher), goes with the wake
to `stack-overdue-wake` (Q6), where it is reviewed alone. What this CR adds is advice and printed
lines read from the record and the events: `next`'s and `judge`'s lines (the "`next`" paragraph stays
true: read-only advice, never a decision), `status`'s lines, and the cards' words. The hub, the
watchers, the surface server, the writer and the CLI's git exceptions are untouched. (CR-550 edits
`AGENTS.md`: this CR's Driver rebases on it and adds nothing there.)

## 5. Out of scope

- The Chief of Staff's wake for a stack overdue, with `hub/watch_stack.py`, the line in
  `hub/watch_lines.py`, the watcher's help (`hub/__init__.py`, `declare/watch.py`), `watcher-events`
  and the `AGENTS.md` watcher clause: the CR `stack-overdue-wake`, after this one (Q6). It reuses
  `stack_upkeep.overdue` and names what moves out of `hub/watch.py`, at its 400-line limit (Q9).
- The inbox item `ready-crs-sit-in-draft-with-no-ask-parti` (a partial-stack ask at once; drop "alone
  asks: refused"): this CR closes only the ask on growth of the mergeable part (2.5) and leaves the rest
  of that item (Q10).
- CR-552, unmerged: edits `stack_words`, `topics/stack-joins.md` and `status/due.py`, files this CR
  edits too: this CR merges after CR-552 (Q10).
- CR-550, unmerged: edits `commands/batch_status.py`, `tests/test_next_advice.py`, `scenario/run_scenario.py`
  and `AGENTS.md`: this CR merges after CR-550 (Q10).
- CR-534 itself and any batch-33 CR other than those two: none is touched (the base is `main` with
  CR-534).
- A stale stack lease or an agent not cleared after a driver ended (inbox
  `foreman-s-stack-lease-goes-stale-with-no`), and `next-stack-refused-stack-driver`.
- The stack driver's procedure (restack, the five checks, the local gate), `forge-stack`, `stack`,
  `take stack` themselves: unchanged; no new command, no new flag.
- The `after` edges and the base a CR starts on (`start_on_for`, `stack_start`): unchanged.
- A new journal type, a change to the hub, the watchers, the surface server's API, the web board and the
  board's CR pane; `STATUS.md` and `STATUS.json` fields (so the pane screenshot rule of `AGENTS.md` is
  not triggered).
- The plain `next` (the Chief of Staff's view) does not print the overdue line.
- Making the 30 minutes a `chantier.yaml` key.
- No change to any role card (`skills/chantier/references/*.md`) or agent file (`agents/`,
  `com.github.copilot/agents/`): the topics carry the rule.

## 6. Evidence

Tests: few, parametrized, within `just test`'s 30 s allowance; a test that names a card's sentence reads
the card file at the head under test, never a copy. `hub/watch.py` is not edited, and no test file
grows past its limit: the new `next` cases are in a new file (Q9).

- `tests/test_stack_due.py::test_a_stack_is_due` gains rows: one CR ready beside a standing stack
  (`[cr(1, stacked=True), cr(2)]` → `["CR-2"]`); a stack whose CRs are all merged and one ready CR → none;
  merged stack and two ready → both; a stacked CR open and one ready with an unready open dependency →
  none; the take line now names the PRs. New parametrized tests there for `unnoted` (ready before the
  driver's `take` event: none; after: named; stacked: none), for `overdue` with an injected `now` (29 min:
  None; 30 min: the CRs and the `ready since` time; the previous driver's end later than the hand-backs
  moves the time; a driver recorded: None; a parallel or paused batch: None), for `state_line` (mergeable
  prefix, none mergeable, no stack) and for `grown` (a CR in the prefix the last ask did not name: due; the
  same CRs after a restack, a shrink, the owner merging the top: not; no ask yet: due).
- A new file, `tests/test_next_stack_upkeep.py` (Q9): the `next --epoch` cases: the take line beside a
  standing stack; the note-to-the-driver line; none when every ready CR is stacked or held; the stack's
  `judge` item once the mergeable part grew, none when the last ask names the CRs of the part.
- `tests/test_stack_shape.py`: `next_step` for the four cases, the shape line agreeing with `stack_due`.
- `tests/test_judge.py`: a stack CR's `judge` ends with the `next:` line (take stack; note to the driver;
  none when nothing is due), and a CR alone gets none.
- `tests/test_stack_due.py` (where `status`'s stack line is read today): the `stack overdue:` line after
  the `stack:` line, in the machine's local time, and none under 30 minutes.
- `tests/test_brief_bytes.py` and `test_card_homes.py` still pass with the card edits.
- `scenario/run_scenario.py` (the take-stack section) and `scenario/README.md` follow the new words, and
  the scenario covers one CR ready beside a standing stack and the `stack overdue:` line. `--clock` exists
  only on `serve` (Q11): the scenario backdates the `t` of the `handback` and `agent` events it wrote in
  `events.jsonl` by more than 30 minutes, and reads the line from `status`; no wake is exercised.

Gates (`AGENTS.md`): `just check` on Linux, macOS and Windows before the first push; `just eval-dry-run`
at the rebased head (a change under the CLI's `src/`); the pipeline's `just scenario (ubuntu-latest)`
green at the PR's head (the CLI and the scenario change), and, before the PR is called ready to merge,
the long gate `scenario` locally on Windows (`chantier gate <cr> scenario`). No `hooks/` or `types/`
change, so no `just mod`; no `AGENTS.md` edit.

## 7. Open questions for the Chief of Staff

Each has the cautious default the spec took; none is decided against `02-answers.md`.

1. **Which command's `next:` line is "the hand-back's `next:` line" for the Foreman?** Q2 says the
   hand-back's `next:` line; the Driver's `handback` line speaks to the Driver, not the Foreman. Default:
   `judge <cr>`'s `next:` line (the Foreman's command at each ready hand-back), plus `next --epoch` and
   `status`; the Driver's `HANDED_BACK` line unchanged.
2. **"Held by the running driver" is not in the record** (the Foreman's notes are not recorded).
   Default: a CR ready at or before the driver's `take` event is held; one ready later is named until
   `stack` places it, so the `due:` line repeats at each heartbeat until then (Q2: "repeats while it is
   not done").
3. **The overdue delay** is the constant 30 minutes, counted from the later of the completing ready
   hand-back and the previous driver's end (`agents set stack -`). Default: not a configuration key.
4. **"Longer than the one the last ask named" (Q7) is read as a set, not a count.** The latest
   `stack-ready-to-merge` ask names its mergeable part in its `<cr>=<link>` pairs; growth is a CR of the
   current prefix that those pairs did not name. A count would call a new stack ready after the owner
   merged the old one "not grown" (fewer or equal PRs); the set does not. An ask worded without the
   pairs counts as "named nothing", and the item is due once more. Default: as stated.
5. **A restack or a join that leaves the mergeable part as it was sends no ask** (so no wake of the Chief
   of Staff). Default: as stated; the report's partial-stack line still carries it.
6. **The stack line is the record's, not the forge's.** A forge-side change not yet recorded
   (`stack --out-of-draft`) is not in it. Default: the line says so; `forge-stack show` stays the check
   before an ask.
7. **Until `stack-overdue-wake` merges, nothing wakes the Chief of Staff for a stack overdue**; it sees the
   `status` line at its next report. Default: accepted (Q6 splits the CR); say if the second CR should
   join the batch before this one's release.
8. **`wake-status.md` does not exist at the base** (the first spec named it for the mini status). Default:
   the mini status is `status --refresh`, which prints the stack lines, so no card file is named; a card
   that describes the mini status's content gets a sentence only if one becomes false.
