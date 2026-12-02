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

Two causes. The first is one rule, and it is this CR's:
`skills/chantier/scripts/cli/src/chantier/commands/orders_after.py`
(`_check_open`) refuses every change of a release's waits once `core/releases.py` `has_started`
is true (`attempts > 0` or a status other than `queued`), whatever the release did. A release can
start (a Driver prepares it, a `release start` counts an attempt, the CR is `blocked` on a
question) long before it does anything irreversible. The rule is too strict for that long
stretch. The second is a wording, and it belongs to the next CR, `release-waits-reading`
(release-waits-edit-Q13): the reading says "waits for CR-524" about the CR, which is the opposite
of the fact (the release does not wait for the CR), and it names no way out. That reading, the
table label of a PR in draft and the pane that draws it are not changed here.

This CR is the edit alone (release-waits-edit-Q13): what "has acted" means, `order after` on a
release that has not acted, the refusal's routes, the line `order add` prints, the stack and
series line, the CRs that already stand on the release, the relay line, and the cards and tests
of those.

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
- A live Driver needs no message to be held: `release go` reads the record's `after` at each call
  (`rails_release.release_go` through `waited_open`), so a changed list holds at its next `go`.
  The command writes no message to a Driver. A release that started and is blocked on a question
  does not read it before it is answered, so the command says who tells it (the relay line,
  below).

#### A CR that already stands on the release is refused (release-waits-edit-Q12)

For a release that has started and has not acted, in a stack or a series batch
(`carries.ORDERED`, the modes where a CR can stand on a release's branch; `carries.mark` is
bounded the same way), `--add` and a `--note` that adds a CR are refused when the CR named is
among `carries.above(d, release)`: an open CR that has started and stands on the release (higher
in the order, or started on its branch), fix CRs aside, as that function reads them. Nothing is
put under a release that already carries a CR's commits. The refusal names the CRs that stand on
the release and the CR it would put under it, and leaves the choice of another route to the owner:

`order after: <cr> has started and stands on <release> (standing on it: <ids>): nothing is put
under a release that already carries a CR's commits`

The check reads the record only (no git, no forge), before anything is written, and the record
stays untouched. A CR above the release that has not started is not named by `above` and is
accepted. A release that has not started, and a parallel batch, are unchanged.

#### The line that tells the steering session to relay (release-waits-edit-Q14)

When the edit adds a wait to a release that has started (`--add`, or a `--note` whose list gains
an id) and the release is open, the command prints one more line after `<id> now waits for …`:

`<release> has started: the steering session relays the new wait to its Driver (this command
sends it nothing)`

It is printed once, for the whole edit, whatever the release's status (`working`, `blocked`,
`ready`), because the CLI does not know what the Driver reads. A removal alone, a release not
started and an edit that adds nothing print no such line. The command still messages no Driver and
writes no `msg@1` line: the steering session relays (release-waits-edit-Q14).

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

### 3. `order hold` on a release stays refused (release-waits-edit-Q3)

`commands/orders_hold.py` is not touched. `order hold <release>` keeps its refusal "the release
stays above the CRs it waits for"; the fix is the edit of its waits.

### 4. A CR that joins later is told (release-waits-edit-Q4)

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

### 5. A started release in a stack or a series follows its new waits (release-waits-edit-Q10)

`order after <release> --add|--remove|--note` is allowed in every mode (stack, series, parallel)
while the release has not acted, but for a CR that already stands on the release (section 2,
release-waits-edit-Q12). In a stack or a series (`carries.ORDERED`) the record already
places a release above every CR it waits for (`releases.ranked`) and gives it the branch of the
highest open CR under it as its base (`stacks.start_base`, read by `stack_base` for a release), so
the edit moves the release's place and base with no further write: the `depends` event lists it
among `moved`.

For a release that has started, in a stack or a series, when the release is among the places the
edit moved, `order after` prints one more line after `<id> now waits for …` and after the relay
line of section 2, which the same edit prints when it adds a wait:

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

### 6. Cards and docs (the contract lives in the cards)

Each place that says a release's waits change "until it starts" now says "until it acts" and
what acting is (a PR, a pushed branch, an approval, the procedure word, a `go`, a published
release, a merged release PR). The cards and docs that quote the reading `do not merge: waits
for <release>` or the label that carries it are left to `release-waits-reading`
(release-waits-edit-Q13): this CR changes none of their quoted words. The way to put a CR before a
release that has not acted is the command `order after <release> --add <cr>`, run by the Chief of
Staff on the user's word:

- `skills/chantier/references/topics/chain.md` (the bullet on a release's waits: `order after
  <release>` takes `--add`, `--remove` and `--note` until the release acts; a release that has
  started and not acted takes them; the refusal after an act names the routes left; a CR that
  stands on a started release is refused; the steering session relays a new wait to a started
  release's Driver),
- `skills/chantier/references/topics/release-chief-p1.md` (the bullet that starts "Prepare it
  as any CR": "changes its waits until it starts" becomes "until it acts"),
- `skills/chantier/references/topics/order-verbs-p1.md` (`order after`: "a release not started"
  becomes "a release that has not acted"),
- `skills/chantier/references/topics/refusals-to-say-p1.md` (B: the way "a started release does
  not wait for it" gains the way out, `order after <release> --add <cr>` while the release has not
  acted; the reading quoted there stays verbatim for `release-waits-reading`; a release that has
  acted keeps today's ways),
- `skills/chantier/references/topics/refusals-to-say-more.md` (E: "take them out of its waits
  before it starts" becomes "before it acts"),
- `skills/chantier/references/concepts.md` (the release CR paragraph: "`order after` changes a
  release's waits until it starts" becomes "until it acts"; the **PR in draft** paragraph is left
  to the next CR),
- `skills/chantier/scripts/cli/src/chantier/declare/opening.py` (the `--release` help: "until it
  starts" becomes "until it acts"),
- `docs/use-cases-foreman.md` (the paragraph on a release that waits for every other CR: "you can
  change that until it starts" becomes "until it acts"),
- `scenario/README.md` (the place that says "`order after` changes them before a start only";
  the line that quotes the reading is left to the next CR).

The protective rule that a release stays above the CRs it waits for (`order hold`) is not
changed, and `docs/protective-rules.md` needs no row. The cards keep within their byte tests
(`tests/test_brief_bytes.py`).

## Decisions of `02-answers.md`

- **Q1, what is wanted.** Sections 1 and 2: while a release has done nothing that cannot be
  undone (no PR, no pushed branch, no approval, no procedure word, no grant spent),
  `order after <release> --add|--remove` works on it even when it has started; the refusal stays
  once it has acted. The second sentence of Q1, that the reading follows the release's waits,
  moves to `release-waits-reading` (Q13); the record already follows `after`, so a CR that a
  release waits for is no longer held by it, which the Evidence checks without quoting the
  reading.
- **Q2, a release that already acted.** Section 2: refused as today, the refusal naming what it
  did and the routes left.
- **Q3, `order hold` on a release.** Section 3: unchanged, still refused.
- **Q4, a CR that joins later.** Section 4: the `order add` line says that the release does not
  wait for it and gives `order after <release> --add <cr>`; nothing is added by itself.
- **Q5, scope.** The CLI's order commands, their cards and tests. No change to what a release does
  once it acts. By Q13 the reading `held_reason` and, by Q9, the table label of a PR in draft are
  not in this scope: they move to `release-waits-reading`.
- **Q6, a raw `git push`.** Section 1 and "Known gaps": acceptable; the record sees a pushed
  branch only through a `push` or `ship` event and the CLI reads no remote.
- **Q7, an unspent approval or procedure word.** Sections 1 and 2: both count as acts; the edit
  of a started release is refused when either is on the entry and never voids the owner's word.
  A release not started keeps what it does today (`void_gained`), which this CR does not touch.
- **Q8, the wording of the reading.** Moved to `release-waits-reading` by Q13: this CR changes
  neither `held_reason` nor the cards and docs that quote the reading.
- **Q9, the table label of a PR in draft.** Moved to `release-waits-reading` by Q13, with
  `draft_waits`, the status table, the STATUS labels, `judge` and the pane's cost.
- **Q10, a started release in a stack or a series.** Section 5: `order after <release> --add` is
  allowed in every mode while the release has not acted; in a stack or a series the line printed
  says that the release's place and base follow the new wait and that the stack driver restacks
  it; the Evidence holds a stack case and a series case that prove the release's base follows, and
  the scenario's existing series case stays true.
- **Q11, a refusal that names a route the next command refuses.** Section 2: the refusal names
  each route with its precondition (a `working` release that acted: `order abandon` "taken once its
  Driver has handed it back", `order drop` refused while its PR is open); one parametrized case (a
  recorded PR and a live Driver) joins the Evidence.
- **Q12, a CR that already stands on the release's branch.** Section 2: `order after <release>
  --add <cr>` is refused for a CR that has started and stands on the release (the CRs
  `carries.above` names), the refusal naming those CRs and the one it would put under the
  release; the owner chooses another route.
- **Q13, one CR or two.** Two. This CR is the edit alone, as the Goal and the sections above
  say; `release-waits-reading` carries the reading (Q8), the label (Q9), the pane's cost
  (`just mod`, the real-session screenshot, its Known gap) and the cards that quote the reading.
  The wording of Q4's line stays here: it prints the command itself and quotes no old reading.
- **Q14, a started release blocked on a question that gains a wait.** Section 2: the line `order
  after` prints says that the steering session relays the new wait to the release's Driver; the
  CLI messages no Driver.

## Known gaps

- A release whose branch was pushed by a raw `git push` (no `push` or `ship` event, no recorded
  PR, no approval, no word) reads as not acted, and its waits stay editable
  (release-waits-edit-Q6). The rules forbid that push and `chantier push` is the one way a
  Driver publishes its branch; the CLI reads no remote for this command.
- Until `release-waits-reading` lands, the reading of a CR a started release does not wait for
  still says "waits for <release>" and names no way out; the line `order add` prints (section 4)
  and the refusals name the command meanwhile.
- A release with no PR that a stack or series edit moved has no `restack owed` line of its own
  (section 5): the line `order after` prints and `ship`'s chain check carry it.
- The relay line (release-waits-edit-Q14) is a sentence: nothing records that the steering session
  relayed, and the command does not know whether the Driver is blocked on a question.

## Out of scope

- What a release does once it acts: `release go`, `release start`, `order merged`, `order
  abandon`, `order drop` and `done_actions` keep their rules (the two predicates of section 2 move
  the commands' own tests to one place and change none of them).
- The voiding of the procedure word on a release not started (`void_gained`, `_void`).
- `order hold` of a release (Q3), and any new command or flag.
- A new way to merge a CR before a release that has acted.
- The stack driver, the forge and the board: no forge call, no git command, no message to a
  Driver. The web board's reading of a CR's order follows `after` as it does today.
- The reading `held_reason` and its words, the table label of a PR in draft (`draft_waits`,
  `state_label`), the pane (`hooks/register.tsx`, its test, `just mod` and its screenshot), the
  `do not merge` line and the cards and docs that quote them: `release-waits-reading`
  (release-waits-edit-Q13).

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
    section 4 with the CR's id and the release's, adds nothing to the release's `after`, and
    prints the "depends on" line instead when the CR depends on a CR the release does not wait
    for. With a release that has acted it prints no such line. `order after <release> --add
    <cr>` then runs, and the CR no longer reads held by the release in `status` (no `do not merge`
    line for it, and the word "ready to merge"): this checks that the reading follows `after`
    without quoting the reading's words, which are `release-waits-reading`'s.
  - A CR that stands on the release (release-waits-edit-Q12): one parametrized test over `stack`
    and `series`, with a release that has started and not acted and a CR that has started and
    stands on it, once ranked above it, once started on its branch (`start_on`): `order after
    <release> --add <cr>` and `--note <cr>` are refused with the text of section 2, naming the CR
    that stands on the release and the one it would put under it, and the record and the events
    stay untouched; a CR above it that has not started is accepted; a parallel batch accepts the
    same CR (no refusal).
  - The relay line (release-waits-edit-Q14): a release that has started (`working`, and `blocked`
    on a question) and gains a wait prints the line of section 2 once, with `--add` and with a
    `--note` that adds an id; `--remove` alone, a release not started and an edit that adds
    nothing print no such line; no `msg@1` line and no event but `depends` is written.
  - Stack and series (release-waits-edit-Q10), one parametrized test over `stack` and `series`
    built on the `stacked` helper of `test_release_order.py` (A, B, the release that waits for
    them, started, then C added after its start): before the edit `stack_base(d, release, repo,
    planned=True)` is B's branch and `in_order` reads `[A, B, release, C]`; `order after <release>
    --add C` is accepted, prints the line of section 5 with C's branch as `<base>`, records a
    `depends` event whose `moved` holds the release, and then `stack_base(d, release, repo,
    planned=True)` is C's branch and `in_order` reads `[A, B, C, release]`; `--remove C` puts it
    back. In a stack a CR with a PR that the edit moved across the release gets its `restack
    owed` line in `next`, as today. A parallel batch prints no such line.
  - `order hold <release>` still refuses with its text (an existing test, kept or added).
- Scenario (`scenario/run_scenario.py`): the release step that checks "what a release waits for
  is changed only before it starts" (the release has the user's procedure word there, so it
  has acted) keeps passing with its "has started" check and also reads "has acted" and the
  procedure word in the refusal; a new check beside it: a release started with no act accepts
  `order after <release> --add <cr>` for a CR added after its start, and prints the relay line;
  the CR then no longer reads held by the release in `status`. The scenario's step 7 (`order add`
  accepted once the release has started) also checks the new line. The scenario's two checks that
  quote the old reading (`do not merge: waits for {rel}` and `waits for {one}`) are not touched:
  they stay with `release-waits-reading`. `scenario/README.md` follows only in its place on
  `order after` ("until it acts"). The existing "a CR added to a series once its release has
  started" case (`series_above_release`) stays true.
- No change to `hooks/` or `types/`: `just mod` is not owed, and no pane screenshot is owed: the
  pane draws what the status files hold and this CR changes none of their labels.
- `just check` on Linux, macOS and Windows; `just eval-dry-run` (a change under the CLI's `src/`);
  the pipeline's `just scenario (ubuntu-latest)` green at the PR's head, and the long gate
  `scenario` run locally on Windows before the PR is called ready to merge.

## Questions for the Chief of Staff

1. The check of Q12 is bounded to a stack or a series batch, as `carries.mark` is (a parallel
   batch has no CR standing on a release's branch, while `carries.above` reads rank in every
   mode). Q12 says "the CRs `carries.above` names" and does not name the mode; this
   specification keeps a parallel batch out of the refusal. Is that the intent?
