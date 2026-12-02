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

### 1. What "has acted" means: one function in `core/releases.py`

A new read-only function, beside `done_actions`, answers whether a release has done anything
that cannot be undone or that holds the owner's word, and lists what. It takes the batch record,
the release entry and the batch's events, and returns one line per act, none for a release that
has not acted. It counts:

- what `done_actions` already finds: each `go` with its action, the merged release PR
  (`merged_pr`), each publication, and the grant's published count;
- a PR recorded on the entry (`pr`), as `PR <link>`;
- a pushed branch: a `push` or a `ship` event of that CR in the batch's events (the two events
  `commands/carries.py` reads as `HEAD_EVENTS`; the constant moves to `core/releases.py` so that
  both read one set), as `pushed branch <branch>`;
- an approval on the entry (`approvals`), as `approval: <text>` (release-waits-edit-Q7);
- the procedure word (`procedure`), as `procedure word: <text>` (release-waits-edit-Q7).

A grant that allows something but has spent nothing is not an act (release-waits-edit-Q1: "no
grant spent"). An approval or a procedure word that was given and not spent is an act
(release-waits-edit-Q7): neither is irreversible by itself, but the edit never voids the owner's
word, so it is refused while either is on the entry. `done_actions` itself does not change:
`order drop`, `order abandon` and `leftover` keep reading it as today.

The record cannot see a branch pushed by a raw `git push`: the CLI reads no remote. `chantier
push` and `ship` are the Driver's one way to publish a branch and both log an event, so this is
the whole of what the record can know. This is accepted (release-waits-edit-Q6) and named in
"Known gaps" below.

### 2. `order after` on a started release (`commands/orders_after.py`)

`_check_open` changes for a release that is open (`is_open_release`: not ended, not leaving):

- A release that has not started is unchanged, with everything it does today: it takes `--add`,
  `--remove` and `--note`, and an added CR voids the user's word on its procedure (`_void`,
  `void_gained` in `commands/release_waits.py`, which this CR does not touch).
- A release that has started and has not acted takes `--add`, `--remove` and `--note` exactly as
  a release not started does today, whatever status it has (`working`, `blocked`, …): the
  "has started" refusal is not raised for it. Nothing is voided, since by the definition of
  section 1 it holds no approval and no word. Every other rule of the command stays as it is: an
  earlier release cannot be removed, a later one cannot be added, a CR does not wait for a
  release, no cycle, and a change that would part a CR from one it depends on is refused
  (`check_split`, `check_dependent`). The record, the `depends` event and the `moved` places in a
  stack or a series are written as for a release not started.
- A release that has started and has acted is refused as today, with the same first words so
  that what greps them still finds them, and the refusal now names what it did and the routes
  left (release-waits-edit-Q2):
  `order after: <id> has started and has acted (<each act, separated by "; ">): what a release
  waits for is changed only before it acts. Left: <route>.`
  The route is `order abandon <id> --note "<the user's words>"` when `done_actions` holds
  something (a `go`, a merged release PR, a publication: the release stays until released or
  abandoned), else `order drop <id> --note trash|ready|P1..P4` (it leaves the batch and joins
  again with `order add --release`; `order drop` keeps its own refusals, e.g. a live release with
  its PR open is taken once its Driver has handed it back). No other route is named. A release
  that holds only an approval or a procedure word has not done what `done_actions` finds, so its
  route is the second one.
- A release that has ended, or is leaving, is refused as today (the "not queued" refusal for a
  status other than `queued`).
- A live Driver needs no message: `release go` reads the record's `after` at each call
  (`rails_release.release_go` through `waited_open`), so a changed list holds at its next `go`.
  The command writes no message to a Driver.

The docstring and `USAGE` of `orders_after.py` say "a queued CR, or a release that has not
acted".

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
`forge-stack show` (`commands/forge_stack.py`, now the new text). The table label of a PR in draft
(`stack_words.draft_waits`, `status/words.py`) is not the reading and keeps its words (see Out of
scope).

### 4. `order hold` on a release stays refused (release-waits-edit-Q3)

`commands/orders_hold.py` is not touched. `order hold <release>` keeps its refusal "the release
stays above the CRs it waits for"; the fix is the edit of its waits.

### 5. A CR that joins later is told (release-waits-edit-Q4)

`release_waits.arrive` (called by `order add` in `commands/orders_apply.py`, and by
`release_gone` for the fixes of a release that left) keeps adding the CR to each release not
started, unchanged. It now also loops over the open releases that have started and have not
acted (section 1). For each one whose waits do not hold the CR, it adds nothing to the record and
prints one line among the `told` lines of `order add`:

`<release> does not wait for <cr> (it has started and has done nothing that cannot be undone):
order after <release> --add <cr> makes it wait`

When the CR depends on a CR that release does not wait for, the existing line of `arrive`
("<release> does not wait for <cr>: it depends on <ids>, which <release> does not wait for")
is printed instead: that `--add` would be refused. A release that has acted gets no new line:
its refusal names what is left. The owner or the Chief of Staff decides; the command never adds
the wait by itself.

### 6. Cards and docs (the contract lives in the cards)

Each place that says a release's waits change "until it starts" now says "until it acts" and
what acting is (a PR, a pushed branch, an approval, the procedure word, a `go`, a published
release, a merged release PR), and each place that quotes the old reading quotes the new one:

- `skills/chantier/references/topics/chain.md` (the bullet on a release's waits),
- `skills/chantier/references/topics/release-chief-p1.md` (the bullet that starts "Prepare it
  as any CR"),
- `skills/chantier/references/topics/release-chief-p2.md` (the end of the bullet on the release
  PR: the reading is quoted there),
- `skills/chantier/references/topics/order-verbs-p1.md` (`order after`),
- `skills/chantier/references/topics/refusals-to-say-p1.md` (B: a started release that has not
  acted takes the CR with `order after <release> --add <cr>`, which is the way to merge it before
  the release, and the reading is quoted anew; a release that has acted keeps today's ways),
- `skills/chantier/references/topics/merge-words-p1.md` (the line that lists the readings) and
  `merge-words-p2.md` (the `handed back:` line: "its `do not merge: waits for` text" becomes its
  `do not merge:` text),
- `skills/chantier/references/concepts.md` (the release CR paragraph and the **PR in draft**
  paragraph, which quotes the reading),
- `skills/chantier/scripts/cli/src/chantier/declare/opening.py` (the `--release` help),
- `docs/use-cases-foreman.md` (the paragraph on a release that waits for every other CR),
- `scenario/README.md` (the line that quotes the reading).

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
- **Q3, `order hold` on a release.** Section 4: unchanged, still refused.
- **Q4, a CR that joins later.** Section 5: the `order add` line says that the release does not
  wait for it and gives `order after <release> --add <cr>`; nothing is added by itself.
- **Q5, scope.** The CLI's order commands, the reading `held_reason`, their cards and tests. No
  change to what a release does once it acts.
- **Q6, a raw `git push`.** Section 1 and "Known gaps": acceptable; the record sees a pushed
  branch only through a `push` or `ship` event and the CLI reads no remote.
- **Q7, an unspent approval or procedure word.** Sections 1 and 2: both count as acts; the edit
  of a started release is refused when either is on the entry and never voids the owner's word.
  A release not started keeps what it does today (`void_gained`), which this CR does not touch.
- **Q8, the wording of the reading.** Section 3: it changes to `<release> does not wait for it:
  order after <release> --add <cr>`, and the cards that quote the old wording are updated
  (section 6).

## Known gaps

- A release whose branch was pushed by a raw `git push` (no `push` or `ship` event, no recorded
  PR, no approval, no word) reads as not acted, and its waits stay editable
  (release-waits-edit-Q6). The rules forbid that push and `chantier push` is the one way a
  Driver publishes its branch; the CLI reads no remote for this command.
- The reading names `order after <release> --add <cr>` for a release that has acted too; there
  the command is refused with the act and the routes left (section 2).

## Out of scope

- What a release does once it acts: `release go`, `release start`, `order merged`, `order
  abandon`, `order drop` and `done_actions` keep their rules.
- The voiding of the procedure word on a release not started (`void_gained`, `_void`).
- `order hold` of a release (Q3), and any new command or flag.
- A new way to merge a CR before a release that has acted.
- The stack driver, the forge and the board: no forge call, no git command, no message to a
  Driver. The web board's reading of a CR's order follows `after` as it does today.
- The table label of a PR in draft (`draft_waits`, which `status/words.py` and the `on <base>:`
  part of the ask of `judge` print): Q5 puts the reading `held_reason` in scope, not that label.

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
  - A release that has started, has not acted and whose grant is set but unspent still takes
    the edit.
  - A release not started that holds the procedure word still takes the edit and loses the word
    (today's behaviour, kept).
  - `order add` of a CR, with a started release that has not acted, prints the line of
    section 5 with the CR's id and the release's, adds nothing to the release's `after`, and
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
  - `order hold <release>` still refuses with its text (an existing test, kept or added).
- Scenario (`scenario/run_scenario.py`): the release step that checks "what a release waits for
  is changed only before it starts" (the release has the user's procedure word there, so it
  has acted) keeps passing with its "has started" check; a new check beside it: a release
  started with no act accepts `order after <release> --add <cr>` for a CR added after its start,
  and the CR then reads ready to merge in `status`. The scenario's step 7 (`order add` accepted
  once the release has started) also checks the new line. The two checks that quote the old
  reading (`do not merge: waits for {rel}`, near the line "ready while the release runs, it is
  not to be merged", and `waits for {one}` in the check "a CR the running release does not wait
  for stays a draft") quote the new one, and `scenario/README.md` follows.
- `just check` on Linux, macOS and Windows; `just eval-dry-run` (a change under the CLI's
  `src/`); the pipeline's `just scenario (ubuntu-latest)` green at the PR's head, and the long
  gate `scenario` run locally on Windows before the PR is called ready to merge.

## Questions for the Chief of Staff

None. Answers 6 to 8 of `02-answers.md` settle the three questions of the earlier draft.
