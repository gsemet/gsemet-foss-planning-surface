# The Chief of Staff's watcher tells a stack left overdue

Short name `stack-overdue-wake`. Second half of the CR `stack-upkeep` (folder
`1-inbox/stack-kept-up-to-date`), split from it on the spec critic's advice (that CR's answers Q6, Q8,
Q9, Q11). Base: `main` with `stack-upkeep` merged (this CR follows it in the batch, answers Q5). Names
below are the files, functions and messages of the code at the base of this specification (`main` at
`5776b305`), plus what `stack-upkeep` adds, named where this CR reads it. Line numbers are left out
on purpose. Where a decision cites `stack-overdue-wake-Qn`, it is this CR's `02-answers.md`; where it
cites `stack-upkeep-Qn`, it is that CR's.

## 1. Goal (the owner's terms)

When a stack is due and the Foreman does not take it, someone sees it. In batch-33 (2026-12-02) the
Foreman ignored the `take stack` line for 5 h 50 and fifteen CRs turned ready with a PR meanwhile;
nobody saw the stack overdue. `stack-upkeep` prints a `stack overdue: <crs> (<PRs>) ready since
<HH:MM>` line in `status` and tells the Foreman at each hand-back and heartbeat. This CR adds the wake:

- 30 minutes after a stack fell due with no `take stack` made, the Chief of Staff's watcher wakes the
  Chief of Staff, once for those CRs, with the overdue line;
- the Chief of Staff tells the Foreman (or, in direct mode, takes the stack itself); it asks the owner
  nothing.

The wake reads the batch's record and events only: nothing is recorded, no journal line is added, the
hub is untouched.

## 2. What this CR reads from `stack-upkeep`, and does not change

This CR does not define the overdue rule, the line's words or the stack's due rule (`stack-overdue-wake-Q2`:
"not the `status` line or the rule"). It calls them. Per the first specification of `stack-upkeep`
(`work/reference-first-spec.md`, 2.4), `stack-upkeep` provides, in a new module `chantier/stack_upkeep.py`:

- `overdue(d, events, now)`: `d` the batch record, `events` the batch's events, `now` a `clock` stamp
  (`YYYY-MM-DDTHH:MM:SSZ`); it returns the overdue CRs with the time they fell due, or None. A stack is
  overdue when `stack_due(d)` is non-empty (a running stack batch, no stack driver recorded) and
  30 minutes (`OVERDUE_MIN`) have passed since it fell due: the later of the ready hand-back of the CR
  that completed the threshold and the end of the previous stack driver (the `agent` event of the
  unit `stack` that cleared the agent). A driver recorded, a parallel batch and a paused one are never
  overdue;
- the words of the line, `stack overdue: <crs> (<PRs>) ready since <HH:MM>`, the same function for
  `status` and for the watcher, so the text is the same in both. This specification calls that function
  `overdue_words(d, overdue)`; the name is `stack-upkeep`'s to give (see open question 1).

`HH:MM` is the machine's local time, `clock.local_hhmm`, as the writer's and the sync lines show times
(`stack-overdue-wake-Q3`; `stack-upkeep-Q8`). The reference specification says UTC (`leases.hm`): that
sentence is superseded by those two answers and is not followed here.

## 3. What changes, area by area

### 3.1 The watcher holds the line: new `chantier/hub/watch_stack.py`

A new module, a sibling of `hub/watch_reads.py` and `hub/watch_lines.py`, in `hub/` (the CLI package).
It holds one class, `Look`, with the watcher's reading of the open batch. It reads the record and the
events, runs no git, reads no forge, no journal file and no server, writes nothing and messages no agent.

```
class Look:
    batch_at, in_flight, flight_at     # moved from `Watch` (3.2)
    told: set[str]                     # the CRs this run has told as overdue
    held: list[str]                    # the lines waiting for the next block
    def read(self, repo, now, steering) -> bool
    def idle(self, now, started, last_new, woke_at) -> bool   # moved from `Watch._idle`
    def take(self) -> list[str]        # the held lines, emptied
```

`read(repo, now, steering)` is what `Watch._flight` is today, plus the overdue look:

1. At most every `SEAT_CHECK_S` (`board/seats.py`, 10 s: the cadence `_flight` has, which the CLI's
   other watcher reads keep), it reads the followed batch (`batch_prs.followed_batch`), sets `in_flight`
   as `_flight` does, and `flight_at = now` at each call while one is in flight (unchanged behaviour).
   It reads `batch.json` once for both purposes.
2. For a watcher that is not a Foreman's (`steering` is `self.foreman is None`), and only for a batch
   with `d.mode == "stack"`, `d.status == "running"` and no `d.stack_agent` (the guard that spares the
   events read: `overdue` itself still decides), it reads the batch's events
   (`records.read_events(repo.store, repo.batch_dir(d.id))`) and calls
   `stack_upkeep.overdue(d, events, clock.now())`. `now` is the wall clock (`clock.now()`, which
   `clock.fix` pins in a test), never the watcher's monotonic time (that one is the test seam of the
   poll loop).
3. With a result: the overdue CRs not in `told` are the new ones. With none new, nothing is held. With
   one or more new, it holds **one** line for all the overdue CRs (the line lists all that are
   overdue, new or not) and adds all of them to `told`: a CR is told once per run.
4. An unreadable record or events (`OSError`, `ValueError`, `ChantierError`) holds no line, and the
   next look tries again; the watcher never ends on it. (The same suppression `Watch._told` already
   makes for `arrival_mark.tell_arrivals`.)
5. It returns True when it held a line, which the watcher counts as a new line that wakes (3.2).

The held line (constants in `hub/watch_lines.py`, where the tests read them from, as for every watcher
line): `watch: <stack-upkeep's overdue words>; for the Chief of Staff: <tail>`, with the tail:

- Foreman mode (the batch's `steering` is not `direct`): `tell the Foreman that a `take stack` is due;
  ask the owner nothing`;
- direct mode (`d.steering == "direct"`, the Chief of Staff steers): `take it yourself (`take stack
  --epoch <n>`); ask the owner nothing`.

So the printed line reads, for example, `watch: stack overdue: CR-3, CR-4 (<PR>, <PR>) ready since
16:42; for the Chief of Staff: tell the Foreman that a `take stack` is due; ask the owner nothing`.
The constants are `STACK_OVERDUE` (the frame) and `OVERDUE_FOREMAN`, `OVERDUE_DIRECT` (the tails). No
new topic, no new `help` row: the line is explained by `help watcher-events` (3.5).

`take()` hands the held lines to the telling and empties them.

### 3.2 `hub/watch.py` makes room (`stack-overdue-wake-Q4`)

`hub/watch.py` is at 399 lines against the 400 of `tests/test_code_targets.py` (`MAX_FILE_LINES`). What
moves out of it into `hub/watch_stack.py`, so that the hook fits:

- **`Watch._flight`** and **`Watch._idle`**, whole (about 17 lines with their docstrings), and the three
  fields they keep, `batch_at`, `in_flight`, `flight_at` (3 lines of `__init__`, each with its comment),
  now the fields of `Look`. `_idle(now, started)` becomes `Look.idle(now, started, last_new, woke_at)`
  with the same test: no batch in flight, no line waiting (`last_new is None`), and `idle_end_s()` since
  the latest of the start, the last waking line and the last moment a batch was in flight.
- `batch_prs` leaves `watch.py`'s imports (only `_flight` used it there); `watch.py` imports `Look`
  from `chantier.hub.watch_stack`.

What stays in `watch.py`, as small edits:

- `__init__`: one line, `self.look = Look()`, in place of the three moved fields.
- `poll`: `self._flight(now)` becomes
  `if self.look.read(self.repo, now, self.foreman is None): self.last_new = self.woke_at = now`
  (the line counts as a line that wakes, as `_lines` does for a journal line that wakes: so the
  quiet delay `hub_times.quiet_s()` (20 s) and `events.wake_every` apply, in the plain and the
  `--stream` forms, and the idle end counts it, `woke_at`); and `self._idle(now, self.started)`
  becomes `self.look.idle(now, self.started, self.last_new, self.woke_at)`.
- `_told`: the lines it returns are followed by `self.look.take()` (after the journal lines and before
  the arrival marks it already tells). `tell` (stream) and `lines` (plain) both go through `_told`, so
  the line is in the next block in both forms and is told once, and `tell` empties `events` as today.
- The module docstring gains one sentence: the Chief of Staff's watcher also tells the stack
  overdue line (`watch_stack.py`).

Net: `watch.py` ends about 15 lines under its present length. The specification fixes the limit, not
the count: `watch.py` and `watch_stack.py` each stay at or under 400 lines and each function at or
under 50 (`test_code_targets.py`, unchanged).

### 3.3 What the wake is and is not

- Told only by a watcher that is not the Foreman's (`self.foreman is None`): the Chief of Staff's.
  The Foreman's watcher keeps reading only its batch's `merged@1`, `checks-red@1`, `wait-cleared@1`
  and `msg@1` lines (`FOREMAN_TYPES`), and now also never looks for an overdue stack.
- One look per `SEAT_CHECK_S`, so the 30 minutes are tested at that granularity at most; the line is
  held at the first look that finds the stack overdue, and the telling follows after the quiet delay.
- A new CR overdue after a line was told gives a new line that lists all the overdue CRs (the ones told
  before included); a CR already told is never the reason for a line.
- Told once per CR and per run, in memory (`stack-overdue-wake-Q6`). A restarted watcher
  (`Look` is new) may tell the same CRs once more: named in Known gaps (section 8).
- No journal line is appended (`source` `hub`, `board` and `writer` stay the only writers), so no
  `PUBLISHED` entry, no `schemas.json` change, and the hub (`hub/loop.py`, `hub/cycle.py`,
  `hub/journal.py`) is not touched. The surface server, the board and the forge hub's reads are not
  touched.
- It is not told to the owner, and no card asks the Chief of Staff to ask the owner: the Chief of
  Staff tells the Foreman, by the host's means, as the cards have it send the Foreman a line (for
  example `watcher-events-p1.md`: "send the Foreman `checks red ...`"), or, in direct mode, takes the
  stack.

### 3.4 Documentation in the code

The watcher's docstrings and help say the new line: `hub/__init__.py` (the paragraph on each
watcher), `hub/watch.py`'s module docstring (3.2) and `declare/watch.py`'s `HELP` for `watch` (one
clause: the Chief of Staff's watcher also tells a stack overdue, once per CR and run). `scenario/README.md`
gains one bullet in its forge hub and `chantier watch` list, for the check of section 7.

### 3.5 Cards (no role card, no agent file)

A card sentence changes only where an old one becomes false; the briefs' byte ceilings
(`test_brief_bytes.py`) hold.

- `skills/chantier/references/topics/watcher-events-p2.md` (the notifications' topic,
  `help watcher-events`, 1322 bytes today): one bullet, near the `config changed on the board` bullet:
  `watch: stack overdue: <crs> (<PRs>) ready since <HH:MM>; ...`: a stack was due 30 minutes and no
  `take stack` was made. Foreman mode: tell the Foreman a `take stack` is due, send nothing to the
  owner; direct mode: take it yourself (`take stack --epoch <n>`). Once per CR and run: the line
  names every overdue CR when a new one joins; never an ask to the owner; record nothing.
- `skills/chantier/references/topics/watcher.md` (starting the watcher): the sentence that explains
  what the watcher tells ("tells within about 20 s what the user does in the board and what the forge
  shows") gains "and a stack left untaken for 30 minutes".
- The line `What it tells:` of `watcher-events-p2.md` (the project's forge events, board writes,
  tracker and pull lines and this session's) gains "a stack overdue" in its list.

No other card changes: the Foreman's lines, the due rule and the stack cards are `stack-upkeep`'s.

## 4. Decisions of `02-answers.md`, one by one

- **Q1** what is wanted: sections 1, 3.1 to 3.3 (the design is section 2.4 of the reference
  specification, kept as a read-only reference; the answers Q3 and Q5 of `stack-upkeep` are the base).
- **Q2** scope: 3.1 to 3.5 only (`hub/watch_stack.py`, the watcher edit, the `AGENTS.md` clause of
  section 5, the cards); the `status` line and the rule stay with `stack-upkeep` (section 2).
- **Q3** zone and clock: local time through `clock.local_hhmm` (section 2); the scenario backdates the
  `t` of the `handback` and `agent` events, unit tests pass `now` (section 7).
- **Q4** file limit: 3.2 (what moves out of `hub/watch.py`, into `hub/watch_stack.py`); no new test case
  in `tests/test_next_advice.py` (section 7: a new test file).
- **Q5** order: after `stack-upkeep` (opening lines, section 2; the batch order is the Chief of Staff's,
  open question 2).
- **Q6** told once: in memory, per CR and run; a restarted watcher may tell it once more: 3.1, 3.3 and
  Known gaps (section 8).

## 5. The `AGENTS.md` rule this amends

One rule: the watcher/hub paragraph, in the clause on each session's watcher. Today it ends: "... and,
20 s after the last new event for it that wakes and no sooner than `events.wake_every` after its
start or its last telling, tells the events it gathered, which wakes its session: in its streaming
form (`watch --stream`, which the CLI prints on a host whose reference runs it so) it prints them and
runs on, else it ends; it ends when the project's seat is another session's ...". The amendment
inserts, after "else it ends;" and before "it ends when the project's seat is another session's", this
sentence:

> the Chief of Staff's watcher (never the Foreman's) also reads the open batch's record and events, and
> no journal file, forge or server, every `SEAT_CHECK_S` while it runs, and holds one `watch: stack
> overdue: <crs> (<PRs>) ready since <HH:MM>` line for the CRs of a running stack batch that have stood
> due for a `take stack` for 30 minutes with no stack driver recorded, told once per CR and run with its
> next block like a line of the events it gathered and counted among the lines that wake, with no
> journal line, nothing recorded in a batch and no message to an agent (built on the owner's answers
> stack-upkeep-Q3 and stack-overdue-wake-Q1 (2026-12-02), with no measured cost: batch-33's 5 h 50 with
> no stack driver through about 23 Foreman heartbeats);

(The measure is the one `stack-upkeep` names; the figures are batch-33's `events.jsonl`.) What does not
change in `AGENTS.md`: the hub's closed list ("one line per merge ... per CI turning red ... per wait
... and nothing else": the hub appends no new line), the Foreman's watcher clause ("it reads only that
batch's `merged@1`, `checks-red@1` and `wait-cleared@1` lines"), the surface server, the writer, the
CLI's git exceptions, and the "`next`" paragraph (the new line is not advice from `next`). The edit to
`AGENTS.md` is part of this CR's diff and is reviewed alone for that reason (`stack-upkeep-Q6`).

## 6. Out of scope

- The due rule, the `stack overdue` definition and its `status` line, `stack-upkeep`'s lines for the
  Foreman, the grown stack's ask: all `stack-upkeep` (section 2).
- A new journal type, a hub change, the Foreman's watcher (beyond never looking for an overdue stack),
  the surface server's API, the web board and the board's CR pane; `STATUS.md` and `STATUS.json` fields,
  so the pane screenshot rule of `AGENTS.md` is not triggered.
- A wake on a host that cannot run a watcher (the `--forge-always` board): the `status` line of
  `stack-upkeep` still shows there.
- A repeat of the wake while the stack stays overdue; the 30 minutes as a `chantier.yaml` key (it is
  `stack-upkeep`'s constant `OVERDUE_MIN`).
- The plain `next` (the Chief of Staff's view) does not print the overdue line.
- Any role card (`skills/chantier/references/*.md`) or agent file (`agents/`,
  `com.github.copilot/agents/`): the topics carry the rule.
- `hub/watch.py`'s other code: only what moves in 3.2.

## 7. Evidence

Tests: few, parametrized, within `just test`'s 30 s allowance; none sleeps (the watcher is driven with
an injected monotonic time and `clock.fix` for the wall clock, as `tests/test_watch_stream.py` and
`tests/watch_fakes.py::served` do). A test that names a card's sentence reads the card file at the head
under test, never a copy. None goes in `tests/test_next_advice.py` (`stack-overdue-wake-Q4`).

- A new `tests/test_watch_stack.py`, one parametrized test of the watcher on a stack batch with two CRs
  `ready` with a PR and no stack driver, its `events.jsonl` holding their ready `handback` events with a
  backdated `t`, `clock.fix` at that `t` plus 29 minutes, then 30; the rows (a row's name is its case):
  - 29 minutes: no line is held, `poll` never returns `EVENTS` for it;
  - 30 minutes: one line is held; after the quiet delay `poll` returns `EVENTS` and the block (`tell`,
    `--stream`; `lines`, plain) holds, before the `still watching` line (or the end line), exactly
    `STACK_OVERDUE` for the two CRs with the PRs and `clock.local_hhmm` of the time they fell due, with
    the Foreman tail; with `Rules(wake_every=30)` no sooner than 30 s after the start;
  - the same state after the block was told: no second line, however many looks follow;
  - a third CR ready and overdue after the first line: a second line naming the three CRs;
  - direct mode (`steering` `direct`): the direct tail;
  - a Foreman's watcher (the record's `foreman_transcript` is this session's key): no line, ever;
  - a stack driver recorded (`stack_agent` set), a paused batch, a parallel batch: no line;
  - an unreadable `events.jsonl`: no line and no end of the watcher.
  Each row also checks that nothing was recorded: the batch's `events.jsonl`, the `forge-journal.jsonl`
  and `batch.json` are byte for byte what they were, and `schemas.PUBLISHED` has no new type.
- `tests/test_watch_stream.py`: the two existing tests of the idle end
  (`test_the_idle_end_waits_for_no_batch_in_flight`,
  `test_the_idle_end_counts_from_the_last_moment_a_batch_was_in_flight`) pass unchanged: they pin that
  the moved `_flight` and `_idle` behave as before. One more row there only if a moved line has no
  other cover.
- `tests/test_code_targets.py` passes: `hub/watch.py` and `hub/watch_stack.py` at or under 400 lines,
  every function at or under 50, no import cycle (`hub/watch_stack.py` imports `batch_prs`, `clock`,
  `records`, `stack_upkeep`; none of them imports `hub/watch.py`).
- One test pins the card and the docstring: `watcher-events-p2.md` (read from the plugin's own
  folder, not a copy) holds `stack overdue` and `take stack`, and `declare/watch.py`'s help holds the
  clause. `tests/test_brief_bytes.py` and `tests/test_card_homes.py` still pass.
- `scenario/run_scenario.py`: one check in the forge hub and `chantier watch` section (the one that
  runs a watcher against a real board, `16d`): a stack batch with two CRs ready with a PR and no stack
  driver, the `t` of their `handback` events backdated by the scenario to 31 minutes earlier (there is
  no `--clock` on a watcher: only on `serve`; `stack-overdue-wake-Q3`); a watcher run in its streaming
  form prints the `watch: stack overdue:` line in its first block, once, and no second one for the
  same CRs; a Foreman's watcher of the same batch prints none; and `status` of `stack-upkeep` prints
  the `stack overdue:` line with the same words. `scenario/README.md` follows it (3.4). If the batch of
  that section cannot be a stack batch, the Driver says so and the check goes to the scenario's stack
  section with a watcher started there: no check is dropped.

Gates (`AGENTS.md`): `just check` on Linux, macOS and Windows before the first push; `just
eval-dry-run` at the rebased head (a change under the CLI's `src/`); the pipeline's `just scenario
(ubuntu-latest)` green at the PR's head (the CLI and the scenario change); and, before the PR is called
ready to merge, the long gate `scenario` locally on Windows (`chantier gate <cr> scenario`). No
`hooks/` or `types/` change, so no `just mod`.

## 8. Known gaps

- A restarted watcher (a new run, `Look` new) may tell the same overdue CRs once more: the "told" set
  is in memory (`stack-overdue-wake-Q6`).
- A CR told as overdue, then stacked or taken by a driver that ended without it, and due again, is not
  told again in the same run (told once per CR and run); `status`'s line of `stack-upkeep` still shows
  it.
- The wake needs a watcher: a host with no background command, or a board started with
  `--forge-always` and no watcher, gets the `status` line only.
- The 30 minutes are counted by the record's `t` stamps and the machine's clock; a watcher cannot tell
  a host clock that jumps.
- The line is the record's: a stack taken on the forge side and not yet recorded is still named
  overdue until `take stack` records it.

## 9. Questions for the Chief of Staff

Each has the cautious default the specification took; none is decided against `02-answers.md`.

1. **The interface from `stack-upkeep`.** This CR needs `stack_upkeep.overdue(d, events, now)` to
   return the overdue CRs (ids and PRs) and the time they fell due, and one function that words
   `stack overdue: <crs> (<PRs>) ready since <HH:MM>` for both `status` and the watcher (called
   `overdue_words` here). I read both from the reference specification (2.4), not from a finished
   `stack-upkeep`: its own `03-change-spec.md` has not been rewritten after its split (it still holds
   the watcher part and the UTC `HH:MM`). Default: this CR follows whatever names and return shape
   `stack-upkeep`'s final specification and code give; the Driver reads them at the base; the local
   time (`clock.local_hhmm`) is `stack-upkeep-Q8` and is not an open point. If `stack-upkeep` words the
   line only inside `status`, the Driver moves that wording into one function there first (a one-line
   change in that CR), not a copy in the watcher.
2. **The batch order.** `stack-overdue-wake-Q5` says after `stack-upkeep`; the code needs it
   (`stack_upkeep.py` does not exist at the base). The CR has a `depends` from its place in the batch
   (the `after` edge), not from a shared file. Default: ordered after it, as the answers say.
3. **How the Chief of Staff tells the Foreman.** The tail says "tell the Foreman that a `take stack` is
   due"; the words of the message and the means are the host's and the cards' existing ones (as for
   `checks red`). Default: no new command, no message format, no `msg` use (a Driver's tool); the
   `watcher-events` bullet says what to send.
4. **`Look` reads `batch.json` and `events.jsonl` every 10 s while a stack batch is due and no driver
   is recorded** (the guard of 3.1: a running stack batch, no `stack_agent`), and only then reads the
   events. Default: as stated; the cost is one small file read per `SEAT_CHECK_S`.
5. **The new file name `hub/watch_stack.py`** is the answers' (`stack-overdue-wake-Q4`); it also holds the
   moved flight read, which is not about stacks. Default: kept in that one module as the answer says,
   so that `Look` reads `batch.json` once; a renamed home (`hub/watch_look.py`) is a smaller change to
   decide later, not now.
