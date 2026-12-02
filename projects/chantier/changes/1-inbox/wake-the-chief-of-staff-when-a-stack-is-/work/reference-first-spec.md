# A stack batch keeps its stack up to date as CRs turn ready

Short name `stack-upkeep`. Base: `main` with CR-534 merged (`take-stack-reminder-every-time`: the due rule
already names a `take stack` each time, not only the first). Names below are functions, files and
messages of the code at that base; line numbers are left out on purpose.

## 1. Goal (the owner's terms)

In a stack batch, with dynamic additions and merges in the middle, the stack follows the deliveries
without the owner asking for it:

- as soon as two PRs are ready they are stacked; the owner may merge that stack while the deliveries
  go on;
- as soon as two other PRs are ready, a stack driver starts again and makes the next stack;
- a third PR that turns ready while a stack stands is added on top of it, with the tools that exist
  (`take stack`, `stack`, `forge-stack`);
- the Foreman is told at the moment a CR turns ready, and only when there is something to do; the
  Chief of Staff is woken when the Foreman did not act (a stack overdue) and when a stack becomes
  ready to merge, and tells the owner.

Today the owner has to ask for it almost every batch. Batch-33's own record shows why (from its
`events.jsonl`): after the third stack driver ended (00:00), fifteen CRs were handed back ready with a
PR over 5 h 50 and no stack driver ran, through about 23 Foreman heartbeats; the Foreman took the
stack at 05:51 only. The causes, each answered below: the due rule was silent after the first stack
(CR-534 fixes that), the shape line is "a reminder, not the rule" and was not acted on, one ready CR
beside a standing stack was never due, a running stack driver was told nothing about a CR that turned
ready, and nothing told the Chief of Staff or the owner that a stack was overdue or had grown.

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

### 2.4 A stack overdue: one line, one wake of the Chief of Staff (Q3)

Definition, in `stack_upkeep.overdue(d, events, now)`: a stack is overdue when `stack_due` is
non-empty (so: a running stack batch, no stack driver recorded) and 30 minutes have passed since it
fell due. It fell due at the later of (a) the ready hand-back (the latest `handback` event with
`result: ready`) of the CR that completed the threshold, i.e. the one that makes the due set reach
`needed` (2, or 1 beside a standing stack) when the due CRs are taken in the order they were handed
back, and (b) the last `agent` event of the unit `stack` that cleared the agent (`agents set stack -`,
the previous driver's end). 30 minutes is a constant (`OVERDUE_MIN = 30`), not a configuration key.
It returns the overdue CRs and the time, or None. A driver recorded is never overdue: a running driver
is the Foreman's note case (2.3).

Two places print it:

1. `status` (plain and `--refresh`, so the Chief of Staff's mini status and report) prints one line
   after the `stack:` line: `stack overdue: <crs> (<PRs>) ready since <HH:MM>`, `HH:MM` as every
   chantier text shows a time (`leases.hm`, UTC). No ask to the owner.
2. The Chief of Staff's watcher wakes it once. New module `hub/watch_stack.py` (a sibling of
   `hub/watch_net.py`): at the cadence of `Watch._flight` (at most every `SEAT_CHECK_S`), for a
   watcher that is not a Foreman's (`self.foreman is None`), it reads the open batch's record and
   events (`autostart.open_record`, `read_events`: the reads `steering_state` already makes), calls
   `stack_upkeep.overdue`, and for each overdue CR it has not told in this run holds one line
   `watch: stack overdue: <crs> (<PRs>) ready since <HH:MM>; for the Chief of Staff: …`
   (constant `STACK_OVERDUE` in `hub/watch_lines.py`; the tail says: Foreman mode, tell the Foreman a
   `take stack` is due; direct mode, take it yourself, `take stack --epoch <n>`; tell the owner
   nothing). The line is told with the next block like the net's lines (`Net.take`) and counts as a
   line that wakes (`last_new`, `woke_at`), so the watcher's usual quiet delay and `events.wake_every`
   apply, in its plain and its `--stream` forms. It is told once per CR and per run: a later line
   names a CR only when a new CR is overdue (the line then lists all that are). It reads no journal
   file, no forge and no server, appends no journal line, records nothing in a batch and messages no
   agent. No new published journal type (`PUBLISHED`, `schemas.json` unchanged), no change to the
   hub.

### 2.5 The stack's state, and a wake when it is ready to merge (Q5)

- `status` prints, read from the record only (no forge), one line for a stack that stands
  (`stack_upkeep.state_line(repo, d)`): the mergeable part is the longest prefix of `chain` whose CRs
  all read `ready to merge` (`stack_words.ready_word`: PR out of draft, every CR under it too, none
  held), so `stack: <k> of <n> PRs mergeable: merge <cr> <PR> (the top of the mergeable part); to
  come: <crs>`, or `stack: <n> PRs stand, none mergeable yet`. No line when no stack stands. The forge
  stays the truth for the merge itself (`forge-stack show`, `help merge-stack-ready`); the line says it
  is the record's. The mini status (`wake-status.md`) carries it in a short sentence.
  `STATUS.md`, `STATUS.json` and the CR board pane are not changed (their fields stay).
- Each time a stack becomes ready to merge, a new one or the standing one whose mergeable part grew,
  the Chief of Staff is woken and says it to the owner, in one message, no question per CR:
  - cards: at a stack driver's hand-back that leaves the mergeable part larger (a join or a draft
    turned ready), the Foreman sends the stack's ask again, `asks "stack-ready-to-merge … merge <cr>
    <link> …"` with the new top (it supersedes the unread one: `record_ask`'s `readiness_key` rule, no
    CLI change), where today "any other hand-back (a join, a draft turned ready, a restack): no ask".
    A restack or a join that leaves the mergeable part as it was: still no ask. The Chief of Staff
    tells the owner the PR to merge, by `merge-stack-ready.md`, in one message;
  - CLI: so that the Foreman does not forget it, `status/due._judges` gets one more `judge` item
    for the stack, `stack mergeable up to <cr> (<k> PRs), no ask yet for it (`asks
    "stack-ready-to-merge …"`)`, due when no stack driver is recorded, the mergeable part is
    non-empty, and the `merge <cr>` word of the latest `stack-ready-to-merge` ask sent (read or not)
    does not name the current top (or there is no such ask since the part's top turned ready). The
    existing item (complete stack, every CR ready) stays; a stack that is complete gets one item, not two.

### 2.6 Documentation of the rule in the code

Docstrings that say the old rule are updated with the code: `stacks.py`'s module and `stack_due`
docstrings, `hub/__init__.py` and `declare/watch.py`'s watcher help (the new line), `scenario/README.md`
(lines about the take-stack line and the shape line), and the words of `docs/` where they quote
`take stack now` or "no stack made yet". Files that quote the old words (tests, scenario) are updated
with the new ones.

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
  branch joins on top too.
- `stack-asks.md`: the line "any other hand-back … no ask" becomes the rule of 2.5 (a hand-back that
  grows the mergeable part sends the stack's ask again; one that does not, no ask).
- `merge-stack-ready.md`: "the top goes on growing silently" and "A CR that turns ready reaches the user
  through the next report's partial-stack line, never as an ask." become: when the mergeable part grows,
  the stack's ask carries it (one message, said, not a question per CR); a CR that turns ready inside
  the stack without growing it still goes by the report's line.
- `wake-status.md`: the mini status says the stack line in a short sentence.
- `watcher-events.md`: the `watch: stack overdue:` line: Foreman mode, tell the Foreman a `take stack` is
  due; direct mode, take it yourself; never an ask to the owner.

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
  also serves, the existing wakes unchanged); the Chief of Staff only on a delay: 2.4.
- **Q3** a stack overdue: 2.4 (30 minutes, one line in `status` and the report, one wake of the Chief of
  Staff's watcher not repeated for the same CRs, the Chief of Staff tells the Foreman, no ask to the
  owner), and the `AGENTS.md` rule it amends: section 4.
- **Q4** roots and merges out of order: 2.1 (one stack at a time; join on top above dependencies in
  readiness order, a root included; after a partial merge the remains are the stack and new CRs go on top;
  an outside merge recorded as any merge and restacked without it; fix, held, alone and release unchanged).
- **Q5** the owner learns the stack's state: 2.5 (the stack line in `status` and the mini status; the
  Chief of Staff woken and says it at each new or grown mergeable stack; no question per CR).

## 4. The `AGENTS.md` rule this amends

One rule: the watcher/hub paragraph, in the clause on the watchers ("each session's watcher, run for
the Chief of Staff's whole session, ... never reads the journal file or the forge, ... and, 20 s after
the last new event for it that wakes ..., tells the events it gathered, which wakes its session"). The
amendment adds, for the Chief of Staff's watcher only and in the same block: one `watch: stack overdue:`
line for each CR of the open stack batch that has stood due for a `take stack` for 30 minutes with no
stack driver recorded, once per CR and run, read from the batch's record and events alone (no journal
line, no server read, nothing recorded), built on the owner's answer stack-upkeep-Q3 (2026-12-02) with
no measured cost: the measure is batch-33's 5 h 50 with no stack driver through about 23 heartbeats.
The hub's closed list ("one line per merge ... per wait ... and nothing else") is not amended: the hub
appends no new line. Nothing else of `AGENTS.md` changes: the surface server, the writer, the CLI's git
exceptions, the "`next`" paragraph (read-only advice; the new lines are advice, never a decision) and
the Foreman's watcher ("it reads only that batch's `merged@1`, `checks-red@1`, `pr-conflicting@1` and
`wait-cleared@1` lines") stay as they are. The edit to `AGENTS.md` is part of this CR's diff.

## 5. Out of scope

- CR-534 itself and any batch-33 CR: none is touched (the base is `main` with CR-534).
- A stale stack lease or an agent not cleared after a driver ended (inbox
  `foreman-s-stack-lease-goes-stale-with-no`), and `next-stack-refused-stack-driver`.
- The stack driver's procedure (restack, the five checks, the local gate), `forge-stack`, `stack`,
  `take stack` themselves: unchanged; no new command, no new flag.
- The `after` edges and the base a CR starts on (`start_on_for`, `stack_start`): unchanged.
- A new journal type, a change to the hub, the Foreman's watcher, the surface server's API, the web
  board and the board's CR pane; `STATUS.md` and `STATUS.json` fields (so the pane screenshot rule of
  `AGENTS.md` is not triggered).
- A wake of the Chief of Staff on a host that cannot run a watcher (the `--forge-always` board): the
  `status` line still shows there.
- The plain `next` (the Chief of Staff's view) does not print the overdue line.
- Making the 30 minutes a `chantier.yaml` key.
- No change to any role card (`skills/chantier/references/*.md`) or agent file (`agents/`,
  `com.github.copilot/agents/`): the topics carry the rule.

## 6. Evidence

Tests: few, parametrized, in existing files, within `just test`'s 30 s allowance; a test that names a
card's sentence reads the card file at the head under test, never a copy.

- `tests/test_stack_due.py::test_a_stack_is_due` gains rows: one CR ready beside a standing stack
  (`[cr(1, stacked=True), cr(2)]` → `["CR-2"]`); a stack whose CRs are all merged and one ready CR → none;
  merged stack and two ready → both; a stacked CR open and one ready with an unready open dependency →
  none; the take line now names the PRs. New parametrized tests there for `unnoted` (ready before the
  driver's `take` event: none; after: named; stacked: none), for `overdue` (29 min: None; 30 min: the CRs
  and the `ready since` time; the previous driver's end later than the hand-backs moves the time; a
  driver recorded: None; a parallel or paused batch: None) with an injected `now`, and for `state_line`
  (mergeable prefix, none mergeable, no stack).
- `tests/test_next_advice.py::DUE`: the take line beside a standing stack; the note-to-the-driver line;
  the stack's `judge` item after the mergeable part grew, none when the last ask names the top.
- `tests/test_stack_shape.py`: `next_step` for the four cases, the shape line agreeing with `stack_due`.
- `tests/test_judge.py`: a stack CR's `judge` ends with the `next:` line (take stack; note to the driver;
  none when nothing is due), and a CR alone gets none.
- `tests/test_watch_events.py` (or `test_watch_stream.py`): one parametrized case of the watcher: an
  overdue stack is told once with the next block, counts as a waking line, is not told again for the
  same CRs, is told for a new CR, and never by a Foreman's watcher.
- `tests/test_brief_bytes.py` and `test_card_homes.py` still pass with the card edits.
- `scenario/run_scenario.py` (the take-stack section) and `scenario/README.md` follow the new words, and the
  scenario covers one CR ready beside a standing stack and the overdue line (the clock injected by
  the scenario's `--clock`, as its other timed checks).

Gates (`AGENTS.md`): `just check` on Linux, macOS and Windows before the first push; `just eval-dry-run`
at the rebased head (a change under the CLI's `src/`); the pipeline's `just scenario (ubuntu-latest)`
green at the PR's head (the CLI and the scenario change), and, before the PR is called ready to merge,
the long gate `scenario` locally on Windows (`chantier gate <cr> scenario`). No `hooks/` or `types/`
change, so no `just mod`.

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
4. **Told once is per CR and per watcher run**, in memory (nothing is written). A restarted watcher may
   tell the same overdue CRs once more. Default: accepted; no file.
5. **A host with no watcher** (a board started with `--forge-always`) gets the `status` line only, no
   wake. Default: as stated.
6. **The grown-stack ask's due item compares the top named by the latest `stack-ready-to-merge` ask's
   `merge <cr>` word with the record's mergeable top.** An ask worded another way counts as "no ask for
   this top" and the item is due once more. Default: as stated.
7. **A restack or a join that leaves the mergeable part as it was sends no ask** (so no wake of the Chief
   of Staff). Default: as stated; the report's partial-stack line still carries it.
8. **The stack line is the record's, not the forge's.** A forge-side change not yet recorded
   (`stack --out-of-draft`) is not in it. Default: the line says so; `forge-stack show` stays the check
   before an ask.
9. **The overdue line's UTC `HH:MM`**: as `leases.hm` shows times. Default: UTC, no zone word.
