# Edit what a release waits for until it has acted, not until it starts

## Goal

In a batch with a release CR, the owner can add a CR at any time and decide what the release
waits for, without dropping the release, as long as the release has done nothing that cannot be
undone (release-waits-edit-Q1).

Seen in batch-33 on 2026-12-02. CR-549 joined after CR-524 (release v0.16.0) had started. CR-524
was blocked on the owner's approval, with no PR, no pushed branch and no approval. The record read
"PR in draft … do not merge: waits for CR-524" although the forge showed the PR mergeable with CI
green, and the owner's plan wanted CR-549 merged before the release. `order after CR-524 --add
CR-549` was refused ("has started") and `order hold CR-524` was refused ("the release stays above
the CRs it waits for"). The only routes left were `order drop` of the owner's release CR, or
merging despite the warning.

Two causes. First, one rule: `skills/chantier/scripts/cli/src/chantier/commands/orders_after.py`
(`_check_open`) refuses every change of a release's waits once `core/releases.py` `has_started`
is true (`attempts > 0` or a status other than `queued`), whatever the release did. A release can
start (a Driver prepares it, a `release start` counts an attempt, the CR is `blocked` on a
question) long before it does anything irreversible. The rule is too strict for that long
stretch. Second, a wording: the reading says "waits for CR-524" about the CR, which is the
opposite of the fact (the release does not wait for the CR), and it names no way out.

## What changes

All paths below are under `skills/chantier/scripts/cli/src/chantier/` unless they start with
another folder.

### 1. What "has acted" means: one function in `core/releases.py`

A new read-only function, `acts(d, c, events)`, beside `done_actions`, answers whether a release
has done anything that cannot be undone or that holds the owner's word, and lists what. It takes
the batch record, the release entry and the batch's events, and returns one line per act, none for
a release that has not acted (and none for any CR that is not a release). It counts:

- what `done_actions` already finds, with its own words: each `go: <action>`, `merged: <link>`
  (the merged release PR), each `published: …`, and the grant's published count;
- a PR recorded on the entry (`pr`), as `PR <link>`;
- a pushed branch: a `push` or a `ship` event of that CR in the batch's events (the two events
  `commands/carries.py` reads as `HEAD_EVENTS`; the constant moves to `core/releases.py` so that
  both read one set), as `pushed branch <branch>`, once however many events there are;
- an approval on the entry (`approvals`), as `approval: <text>` (release-waits-edit-Q7);
- the procedure word (`procedure`), as `procedure word: <text>` (release-waits-edit-Q7).

A grant that allows something but has spent nothing is not an act (release-waits-edit-Q1: "no
grant spent"). A `release go` that was refused (`budget`, `fix`, `merge`, `ask`) is not an act: only
a `go` result is (as `done_actions` reads it). An approval or a procedure word that was given and
not spent is an act (release-waits-edit-Q7): neither is irreversible by itself, but the edit never
voids the owner's word, so it is refused while either is on the entry. `done_actions` itself does
not change: `order drop`, `order abandon` and `leftover` keep reading it as today.

The record cannot see a branch pushed by a raw `git push`: the CLI reads no remote. `chantier
push` and `ship` are the Driver's one way to publish a branch and both log an event, so this is
the whole of what the record can know. This is accepted (release-waits-edit-Q6) and named in
"Known gaps" below.

### 2. `order after` on a started release (`commands/orders_after.py`)

`_check_open` reads the batch's events (`read_events(b.repo.store, b.dir)`, as `orders_drop.py`
does) and changes for a release, by what the release is:

- A release that has not started (queued, no attempt) is unchanged, with everything it does
  today: it takes `--add`, `--remove` and `--note`, and an added CR voids the user's word on its
  procedure (`_void`, `void_gained` in `commands/release_waits.py`, which this CR does not touch).
- A release that is open (`is_open_release`: not ended, not leaving), has started and has not
  acted takes `--add`, `--remove` and `--note` exactly as a release not started does today,
  whatever status it has (`working`, `blocked`, `ready`, …): neither the "has started" refusal
  nor the "not queued" refusal below it is raised for it. Nothing is voided, since by section 1 it
  holds no approval and no word. Every other rule of the command stays as it is: an earlier
  release cannot be removed, a later one cannot be added, a CR does not wait for a release, no
  cycle, and a change that would part a CR from one it depends on is refused (`check_split`,
  `check_dependent`). The record, the `depends` event and the `moved` places in a stack or a
  series are written as for a release not started.
- A release that is open, has started and has acted is refused as today, with the same first
  words so that what greps them still finds them, and the refusal names what it did and the routes
  left (release-waits-edit-Q2, Q11):
  `order after: <id> has started and has acted (<each act, separated by "; ">): what a release
  waits for is changed only before it acts. Left: <route>.`
- A release that started and is leaving (its drop is recorded, its Driver still works) is refused
  as today, with the same "has started" text. A release that has ended is refused as today by the
  "not queued" refusal.
- A live Driver needs no message: `release go` reads the record's `after` at each call
  (`rails_release.release_go` through `waited_open`), so a changed list holds at its next `go`.
  The command writes no message to a Driver.

The docstring and `USAGE` of `orders_after.py` say "a queued CR, or a release that has not
acted".

#### The routes of the refusal name their precondition (release-waits-edit-Q11)

Both routes have a precondition that today's commands refuse on, so the refusal names a route
only as that route's own command takes it, never one that fails at once:

| What the release did | Its status | The `Left:` part |
|---|---|---|
| something `done_actions` finds (a `go`, a merged release PR, a publication) | `working` | `` `order abandon <id> --note "<the user's words>"`, taken once its Driver has handed it back (`order drop` is refused: it did what cannot be undone)`` |
| the same | any other (`queued`, `blocked`, `ready`) | `` `order abandon <id> --note "<the user's words>"` (the release stays until released or abandoned; `order drop` is refused)`` |
| only a PR, a push, an approval or the procedure word | `working`, with its PR recorded | `` `order drop <id> --note trash|ready|P1..P4`, taken once its Driver has handed it back: a drop is refused while its PR <link> is open (`order abandon` is refused: it did nothing that cannot be undone)`` |
| the same | any other case | `` `order drop <id> --note trash|ready|P1..P4` (it leaves the batch and joins again with `order add --release`; `order abandon` is refused: it did nothing that cannot be undone)`` |

The two preconditions are the ones `orders_drop.py` (`_check_drop`: a `LIVE` release with its PR
recorded) and `orders_abandon.py` (`_check`: a `LIVE` release) already test, with `LIVE` read from
`core/records.py`. They are read from one place that the refusal and both commands share, so that
a change to either command moves the refusal with it: two small predicates in `core/releases.py`
(`drop_waits_for_handback(c)` and `abandon_waits_for_handback(c)`), called by `_check_drop`,
`_check` and the refusal. `order drop` keeps its own other refusals (a folder name already used in
the destination, for instance), which no refusal of `order after` predicts.

### 3. The reading says the fact and the way out (release-waits-edit-Q8)

`stack_words.held_reason` reads `core/releases.holding`: the running releases that do not wait
for the CR. It already follows `after`, so a CR that the release waits for is no longer held by
it, with no change of that logic (release-waits-edit-Q1): a CR ready with its PR out of draft,
read as held by the release, reads "ready to merge" once `order after <release> --add <cr>` has
run.

The text changes (release-waits-edit-Q8), because "waits for <release>" says the opposite of the
fact. For a CR that a running release does not wait for, `held_reason` returns, for each such
release, `<release> does not wait for it: order after <release> --add <cr>` (the release's own
id and the exact command, the CR's own id), the releases joined by `; ` when several hold it. The
line of the CR then reads, in `status` and in `judge`:

`do not merge: CR-524 does not wait for it: order after CR-524 --add CR-549`

The reading names the command whatever the release did: for a release that has acted, the command
is refused with the act and the routes left (section 2), which is the answer the owner needs. The
other readings of `held_reason` keep their words: `carries <release>'s changes` and `held for its
grant`.

The text is also read after "it" in two sentences, which must stay grammatical:
`stack_words.draft_clause` (`its PR <link> is a draft on the forge; it <reading>`) and
`commands/release_rail.refuse_held_draft` (`<cr>: it stays a draft: it <reading>`). `held_words`
becomes the whole clause: it carries its own "it" for the readings that need one (`it carries
<release>'s changes`, `it is held for its grant`) and none for the new one, so the two sentences
read:

- `its PR <link> is a draft on the forge; CR-524 does not wait for it: order after CR-524 --add
  CR-549`
- `CR-549: it stays a draft: CR-524 does not wait for it: order after CR-524 --add CR-549`

Everything that prints `held_reason` follows without another change: the `handed back:` line
(`status/ready_line.py`), the ask of `judge` (`status/judge_words.py`) and the `held` field of
`forge-stack show` (`commands/forge_stack.py`, now the new text; `forge_stack_shared._held` and
`mergeable` read it as true or false only, and `stack_words._ready_word`,
`stack_words._out_of_draft_word` and `status/release_due.py` too).

### 4. The table label of a PR in draft takes the same reading (release-waits-edit-Q9)

Today a held CR's label in every table reads `🟤 PR in draft, waits for CR-524`, built by
`status/words.py` `state_label` from `stack_words.draft_waits`, while its `do not merge:` line
reads the reading of section 3: one `status` would show "waits for" and "does not wait for" for
the same CR. The label of a held CR now reads the same words as its `do not merge:` line:

- `🟤 PR in draft, CR-524 does not wait for it: order after CR-524 --add CR-549` (a running
  release that does not wait for it);
- `🟤 PR in draft, carries CR-9's changes` (a release that left or was abandoned unmerged);
- `🟤 PR in draft, held for its grant` (a release PR its grant keeps a draft).

The last two kept the words "waits for CR-9" and "waits for its grant" in the label until now,
beside a line that read otherwise; the label and the line now never differ, whichever reading a
held CR has. That is the reading of Q9 ("the same new reading as the `do not merge` line"), taken
for the three readings so that no held CR keeps a label that says something else than its line.

The change, by file:

- `status/words.py`: `label` takes the reading as a clause of its own and prints
  `<icon> <state>, <reading>` (the reading, not `waits for <reading>`); `state_label` passes
  `held_reason(d, c)` when the word is `PR in draft` and a reading exists, and `draft_waits` for
  every other PR in draft, as today. A held CR with no PR reads `ready locally` and keeps its
  label.
- `stack_words.draft_waits`: loses its three first branches (`marked`, `holding`,
  `held_for_grant`), which the label no longer reads and which no other consumer reaches (below);
  it answers only what a PR in draft waits for besides a hold: the CR's id, the branch, or its own
  turn out of draft, and the text of an apart CR's hold (`order hold`, a park), which is another
  hold than a release's and keeps its place in `draft_waits`. Its docstring says so.
- `stack_words.do_not_merge` and `status/judge_words.py`: no change of code; both read
  `held_reason` first, so `draft_waits` reaches them only for a CR with no reading. The ask of
  `judge` for a held CR reads `do not merge: <reading>`, so it is the new text.

Every consumer of `draft_waits` and of the old wording, checked:

| Consumer | What it does with it | Change |
|---|---|---|
| `status/words.py` `state_label` | the label of every table | section 4 above |
| `board/crs.py`, `status/views.py` (two rows) | copy `state_label` into `label` of STATUS.json and the board's rows | follows `state_label` |
| `status/markdown.py` | prints the label as the text of a link in `STATUS.md` | none: the new texts hold no `[`, `]` or `\|` |
| `hooks/register.tsx` (`stateCell`) | the pane shows `label` as it is, dropping one repeated word (`(\p{L}+) \1`, case-folded) | none to the code; the new texts hold no repeated word; a fixture with the new label joins its test |
| the web board and `chantier live` | read `readiness`, never `label` | none |
| `status/judge_words.py` | `draft_waits` after `held_reason` is empty | none |
| `stack_words.do_not_merge` | `held_reason` first | none |
| `stack_words.draft_clause`, `commands/release_rail.refuse_held_draft` | `held_words` | section 3 |
| `commands/driver.py` (the now line `<cr> PR in draft: <clause>`), `status/words.py` `notify` | `draft_clause` | follows section 3 |
| `tests/test_stack_base.py`, `tests/test_stack_hold.py` | call `draft_waits` for CRs with no release's hold | none |
| `scenario/run_scenario.py` | `drawn` compares the label in the STATUS files; two checks quote the old reading | Evidence |

### 5. `order hold` on a release stays refused (release-waits-edit-Q3)

`commands/orders_hold.py` is not touched. `order hold <release>` keeps its refusal "the release
stays above the CRs it waits for"; the fix is the edit of its waits.

### 6. A CR that joins later is told (release-waits-edit-Q4)

`release_waits.arrive` (called by `order add` in `commands/orders_apply.py`, and by
`release_gone` for the fixes of a release that left) keeps adding the CR to each release not
started, unchanged. It now also loops over the open releases that have started and have not
acted (section 1; the events are read once, only when such a release exists). For each one whose
waits do not hold the CR, it adds nothing to the record and prints one line among the `told` lines
of `order add`:

`<release> does not wait for <cr> (it has started and has done nothing that cannot be undone):
order after <release> --add <cr> makes it wait`

When the CR depends on a CR that release does not wait for, the existing line of `arrive`
("<release> does not wait for <cr>: it depends on <ids>, which <release> does not wait for")
is printed instead: that `--add` would be refused. A release that has acted gets no new line:
its refusal names what is left. The owner or the Chief of Staff decides; the command never adds
the wait by itself.

### 7. A started release in a stack or a series follows its new waits (release-waits-edit-Q10)

`order after <release> --add|--remove|--note` is allowed in every mode (stack, series, parallel)
while the release has not acted. In a stack or a series (`carries.ORDERED`) the record already
places a release above every CR it waits for (`releases.ranked`) and gives it the branch of the
highest open CR under it as its base (`stacks.start_base`, read by `stack_base` for a release), so
the edit moves the release's place and base with no further write: the `depends` event lists it
among `moved`.

For a release that has started, in a stack or a series, when the release is among the places the
edit moved, `order after` prints one more line after `<id> now waits for …`:

`<release>'s place and base follow its waits: it now stands on <base>; the stack driver restacks
it (`help stack-restack`)`

where `<base>` is `stack_base(d, release, repo, planned=True)` after the edit (a branch, or the
default branch). The words follow `status/due.restack_line`, which says "the stack driver
restacks" in every ordered mode. A release not started keeps today's output with no such line. A
release with no PR yet gets no `restack owed` line of its own (`status/release_due.moved_restacks`
reads CRs with a PR); the CRs with a PR that the edit moved across it get theirs, as `order after`
gives them today. The release's own branch is its Driver's: `ship` refuses a head that does not
hold the head of the CR below it (`commands/chain_check.py`, unchanged), which is the check that
catches a release not restacked. The scenario's existing "a CR added to a series once its release
has started" case (`series_above_release`) is read and kept true: `order add` still adds nothing
to the started release's waits, the CR sits above the release and starts on its branch.

### 8. Cards and docs (the contract lives in the cards)

Each place that says a release's waits change "until it starts" now says "until it acts" and
what acting is (a PR, a pushed branch, an approval, the procedure word, a `go`, a published
release, a merged release PR), and each place that quotes the old reading quotes the new one. The
way to put a CR before a release that has not acted is the command the reading names, run by the
Chief of Staff on the user's word:

- `skills/chantier/references/topics/chain.md` (the bullet on a release's waits),
- `skills/chantier/references/topics/release-chief-p1.md` (the bullet that starts "Prepare it
  as any CR"),
- `skills/chantier/references/topics/release-chief-p2.md` (the end of the bullet on the release
  PR: the reading is quoted there; the sentence "While it is started and not finished, a ready CR
  it does not wait for is not to be merged" stays verbatim, `docs/protective-rules.md` row R1
  quotes it),
- `skills/chantier/references/topics/order-verbs-p1.md` (`order after`),
- `skills/chantier/references/topics/refusals-to-say-p1.md` (B: a started release that has not
  acted takes the CR with `order after <release> --add <cr>`, which is the way to merge it before
  the release, and the reading is quoted anew; a release that has acted keeps today's ways),
- `skills/chantier/references/topics/merge-words-p1.md` (the line that lists the readings) and
  `merge-words-p2.md` (the `handed back:` line: "its `do not merge: waits for` text" becomes its
  `do not merge:` text),
- `skills/chantier/references/status-layout.md` (a PR in draft "says what it waits for (and
  "do not merge")": a held one says why it is held, as its line does),
- `skills/chantier/references/concepts.md` (the release CR paragraph and the **PR in draft**
  paragraph, which quotes the reading),
- `skills/chantier/scripts/cli/src/chantier/declare/opening.py` (the `--release` help),
- `docs/use-cases-foreman.md` (the paragraph on a release that waits for every other CR: "you can
  change that until it starts" becomes "until it acts"),
- `scenario/README.md` (the two places: "`order after` changes them before a start only" and the
  line that quotes the reading).

The protective rule that a release stays above the CRs it waits for (`order hold`) is not
changed, and `docs/protective-rules.md` needs no row. The cards keep within their byte tests
(`tests/test_brief_bytes.py`).

## Decisions of `02-answers.md`

- **Q1, what is wanted.** Sections 1 and 2: while a release has done nothing that cannot be
  undone (no PR, no pushed branch, no approval, no procedure word, no grant spent),
  `order after <release> --add|--remove` works on it even when it has started; the refusal stays
  once it has acted. Section 3: the reading follows the release's waits.
- **Q2, a release that already acted.** Section 2: refused as today, the refusal naming what it
  did and the routes left.
- **Q3, `order hold` on a release.** Section 5: unchanged, still refused.
- **Q4, a CR that joins later.** Section 6: the `order add` line says that the release does not
  wait for it and gives `order after <release> --add <cr>`; nothing is added by itself.
- **Q5, scope.** The CLI's order commands, the reading `held_reason`, their cards and tests, and,
  by Q9, the table label of a PR in draft. No change to what a release does once it acts.
- **Q6, a raw `git push`.** Section 1 and "Known gaps": acceptable; the record sees a pushed
  branch only through a `push` or `ship` event and the CLI reads no remote.
- **Q7, an unspent approval or procedure word.** Sections 1 and 2: both count as acts; the edit
  of a started release is refused when either is on the entry and never voids the owner's word.
  A release not started keeps what it does today (`void_gained`), which this CR does not touch.
- **Q8, the wording of the reading.** Section 3: it changes to `<release> does not wait for it:
  order after <release> --add <cr>`, and the cards that quote the old wording are updated
  (section 8).
- **Q9, the table label of a PR in draft.** Section 4: a held CR's label takes the same reading as
  its `do not merge` line, so one `status` never shows both "waits for" and "does not wait for"
  for one CR; `draft_waits` and its consumers (the status table, the STATUS labels, the board's
  reading of the label, `judge`) are updated together, and Q5's scope widens by that label.
- **Q10, a started release in a stack or a series.** Section 7: `order after <release> --add` is
  allowed in every mode while the release has not acted; in a stack or a series the line printed
  says that the release's place and base follow the new wait and that the stack driver restacks
  it; the Evidence holds a stack case and a series case that prove the release's base follows, and
  the scenario's existing series case stays true.
- **Q11, a refusal that names a route the next command refuses.** Section 2: the refusal names
  each route with its precondition (a `working` release that acted: `order abandon` "taken once its
  Driver has handed it back", `order drop` refused while its PR is open); one parametrized case (a
  recorded PR and a live Driver) joins the Evidence.

## Known gaps

- A release whose branch was pushed by a raw `git push` (no `push` or `ship` event, no recorded
  PR, no approval, no word) reads as not acted, and its waits stay editable
  (release-waits-edit-Q6). The rules forbid that push and `chantier push` is the one way a
  Driver publishes its branch; the CLI reads no remote for this command.
- The reading names `order after <release> --add <cr>` for a release that has acted too; there
  the command is refused with the act and the routes left (section 2). It can also be refused for
  a CR the release cannot wait for alone (`check_split`), whose refusal names the CR it depends
  on.
- A release with no PR that a stack or series edit moved has no `restack owed` line of its own
  (section 7): the line `order after` prints and `ship`'s chain check carry it.

## Out of scope

- What a release does once it acts: `release go`, `release start`, `order merged`, `order
  abandon`, `order drop` and `done_actions` keep their rules (the two predicates of section 2 move
  the commands' own tests to one place and change none of them).
- The voiding of the procedure word on a release not started (`void_gained`, `_void`).
- `order hold` of a release (Q3), and any new command or flag.
- A new way to merge a CR before a release that has acted.
- The stack driver, the forge and the board: no forge call, no git command, no message to a
  Driver. The web board's reading of a CR's order follows `after` as it does today.
- The label of a PR in draft that no release holds (a PR waiting on the CR under it, on a branch,
  on its turn, or on an apart CR's hold): it keeps its words.

## Evidence

- Tests (`skills/chantier/scripts/cli/tests`, few and parametrized, in-process):
  - `test_releases_several.py::test_what_a_release_waits_for_changes_before_its_start_only`
    is rewritten: its last block marks the release `working` with `attempts=1` and expects
    the refusal "has started", which is the behaviour this CR removes. The same state now
    accepts `--add`, `--remove` and `--note`, and the record changes as for a release not
    started. The test name says "until it acts".
  - A parametrized test with one case per act: a recorded PR, a `ship` event, a `push` event,
    an approval, the procedure word, a `release go` of an action, a publication, a merged
    release PR. Each refuses the three forms with "has started and has acted" and the act's
    words, names `order abandon` for the three that `done_actions` finds and `order drop` for
    the others, and leaves the record untouched (the approval and the word still on the entry).
  - One parametrized case for the routes of section 2 (release-waits-edit-Q11), over the four
    rows of its table with `working` and `ready` statuses, the first one a recorded PR and a live
    Driver (`working`, `pr` set, no `go`): the refusal names `order drop` "taken once its Driver
    has handed it back" and the PR, and not `order abandon`; the command it names is then run and
    refuses with the text the refusal quoted (`drop is taken once its Driver has handed it back`);
    the status becomes `ready`, the refusal names `order drop` with no precondition, and the
    command it names is accepted. The same for `order abandon` with a `go` event: `working`
    refused with its text, `ready` accepted.
  - A release that has started, has not acted and whose grant is set but unspent still takes
    the edit; one whose only `release go` was refused (`result` other than `go`) too.
  - A release not started that holds the procedure word still takes the edit and loses the word
    (today's behaviour, kept). A release that started and is leaving (its drop recorded, its
    Driver working) is refused with "has started".
  - `order add` of a CR, with a started release that has not acted, prints the line of
    section 6 with the CR's id and the release's, adds nothing to the release's `after`, and
    prints the "depends on" line instead when the CR depends on a CR the release does not wait
    for. With a release that has acted it prints no such line. `order after <release> --add
    <cr>` then runs.
  - The reading tests of section 3 (the existing `test_releases_several.py` checks of `status`
    and `judge`, lines that quote `do not merge: waits for {first}`, are rewritten): before the
    edit, `do not merge: <release> does not wait for it: order after <release> --add <cr>`;
    after `order after <release> --add <cr>`, no `do not merge` and the word "ready to merge";
    with two running releases, the two parts joined by `; `; with a release that has acted, the
    same reading. `test_release_order.py` (`it stays a draft: it waits for {rel}`) reads
    `{c}: it stays a draft: {rel} does not wait for it: order after {rel} --add {c}`, and the
    `carries` and `held for its grant` refusals read as today (`test_release_carries.py`,
    `test_release_forge.py`, untouched).
  - The label of section 4 (release-waits-edit-Q9): one parametrized test over the three readings
    (a running release that does not wait for the CR, a release that left with its changes
    carried, a release PR kept a draft by its grant). For each, the state label, the CR's row in
    the batch's `STATUS.json` and `STATUS.md`, the CR's own STATUS pair, and the `handed back:`
    line read the same reading (`🟤 PR in draft, <reading>` and `do not merge: <reading>`), and none
    of them reads `waits for`. A CR whose PR waits on the CR under it still reads `waits for
    <cr>` (`test_stack_base.py`, `test_stack_hold.py`, unchanged). `draft_waits` is called in the
    existing tests only for CRs with no release's hold.
  - Stack and series (release-waits-edit-Q10), one parametrized test over `stack` and `series`
    built on the `stacked` helper of `test_release_order.py` (A, B, the release that waits for
    them, started, then C added after its start): before the edit `stack_base(d, release, repo,
    planned=True)` is B's branch and `in_order` reads `[A, B, release, C]`; `order after <release>
    --add C` is accepted, prints the line of section 7 with C's branch as `<base>`, records a
    `depends` event whose `moved` holds the release, and then `stack_base(d, release, repo,
    planned=True)` is C's branch and `in_order` reads `[A, B, C, release]`; `--remove C` puts it
    back. In a stack a CR with a PR that the edit moved across the release gets its `restack
    owed` line in `next`, as today. A parallel batch prints no such line.
  - `order hold <release>` still refuses with its text (an existing test, kept or added).
  - The shipped cards, `docs/` and `scenario/README.md` quote the old reading nowhere: one check
    reads those files at the head under test and finds no `do not merge: waits for`.
  - `hooks/register.test.tsx`: the test "the board shows each label the CLI draws unchanged" gains
    one label with the new reading (`🟤 PR in draft, CR-1 does not wait for it: order after CR-1
    --add CR-2`), so the pane's repeated-word rule is checked on the exact text; `just mod` runs
    before the PR (a change to `hooks/`).
- Scenario (`scenario/run_scenario.py`): the release step that checks "what a release waits for
  is changed only before it starts" (the release has the user's procedure word there, so it
  has acted) keeps passing with its "has started" check and also reads "has acted" and the
  procedure word in the refusal; a new check beside it: a release started with no act accepts
  `order after <release> --add <cr>` for a CR added after its start, and the CR then reads ready to
  merge in `status`. The scenario's step 7 (`order add` accepted once the release has started)
  also checks the new line. The two checks that quote the old reading (`do not merge: waits for
  {rel}`, near the line "ready while the release runs, it is not to be merged", and `waits for
  {one}` in the check "a CR the running release does not wait for stays a draft") quote the new
  one, and `scenario/README.md` follows. `drawn` keeps comparing the label across the STATUS
  files.
- The pane draws `label`: a change to what the CR board pane draws carries, in its PR's
  Deliverables, one screenshot of the pane from a real Claude Code session running the PR's head,
  captioned with the head's SHA (seven characters), of a PR in draft held by a running release
  (AGENTS.md). Until it is there, the PR's Known gaps names it ("no screenshot of the pane from a
  real session").
- `just check` on Linux, macOS and Windows; `just mod` (a change to `hooks/`); `just
  eval-dry-run` (a change under the CLI's `src/`); the pipeline's `just scenario (ubuntu-latest)`
  green at the PR's head, and the long gate `scenario` run locally on Windows before the PR is
  called ready to merge.

## Questions for the Chief of Staff

None. Answers 6 to 8 of `02-answers.md` settle the three questions of the first draft, and
answers 9 to 11 the three points of the spec critic.
