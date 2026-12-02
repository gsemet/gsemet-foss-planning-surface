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

The cause is one rule: `skills/chantier/scripts/cli/src/chantier/commands/orders_after.py`
(`_check_open`) refuses every change of a release's waits once `core/releases.py` `has_started`
is true (`attempts > 0` or a status other than `queued`), whatever the release did. A release can
start (a Driver prepares it, a `release start` counts an attempt, the CR is `blocked` on a
question) long before it does anything irreversible. The rule is too strict for that long
stretch.

## What changes

### 1. What "has acted" means: one function in `core/releases.py`

A new read-only function, beside `done_actions`, answers whether a release has done anything
that cannot be undone, and lists what. It takes the batch record, the release entry and the
batch's events, and returns one line per act, none for a release that has not acted. It counts:

- what `done_actions` already finds: each `go` with its action, the merged release PR
  (`merged_pr`), each publication, and the grant's published count;
- a PR recorded on the entry (`pr`), as `PR <link>`;
- a pushed branch: a `push` or a `ship` event of that CR in the batch's events (the two events
  `commands/carries.py` already reads as `HEAD_EVENTS`), as `pushed branch <branch>`;
- an approval on the entry (`approvals`), as `approval: <text>`;
- the procedure word (`procedure`), as `procedure word: <text>`.

A grant that allows something but has spent nothing is not an act (release-waits-edit-Q1: "no
grant spent"). `done_actions` itself does not change: `order drop`, `order abandon` and
`leftover` keep reading it as today.

The record cannot see a branch pushed by a raw `git push`: the CLI reads no remote. `chantier
push` and `ship` are the Driver's one way to publish a branch and both log an event, so this is
the whole of what the record can know (see the question at the end).

### 2. `order after` on a started release (`commands/orders_after.py`)

`_check_open` changes for a release that is open (`is_open_release`: not ended, not leaving):

- A release that has not acted, started or not, takes `order after <release> --add`, `--remove`
  and `--note` exactly as a release not started does today: whatever status it has (`queued`,
  `working`, `blocked`), the "not queued" refusal is not raised for it. Every other rule of
  the command stays as it is: an earlier release cannot be removed, a later one cannot be added,
  a CR does not wait for a release, no cycle, and a change that would part a CR from one it
  depends on is refused (`check_split`, `check_dependent`). The record, the `depends` event and
  the `moved` places in a stack or a series are written as for a release not started.
- A release that has acted is refused as today, with the same first words so that what greps
  them still finds them, and the refusal now names what it did and the routes left
  (release-waits-edit-Q2):
  `order after: <id> has started and has acted (<each act, separated by "; ">): what a release
  waits for is changed only before it acts. Left: <route>.`
  The route is `order abandon <id> --note "<the user's words>"` when `done_actions` holds
  something (a `go`, a merged release PR, a publication: the release stays until released or
  abandoned), else `order drop <id> --note trash|ready|P1..P4` (it leaves the batch and joins
  again with `order add --release`; `order drop` keeps its own refusals, e.g. a live release with
  its PR open is taken once its Driver has handed it back). No other route is named.
- A release that has ended, or is leaving, is refused as today (the "not queued" refusal for a
  status other than `queued`).
- A live Driver needs no message: `release go` reads the record's `after` at each call
  (`rails_release.release_go` through `waited_open`), so a changed list holds at its next `go`.
  The command writes no message to a Driver.

The docstring and `USAGE` of `orders_after.py` say "a queued CR, or a release that has not
acted".

### 3. The reading "do not merge: waits for <release>" follows the release's waits

`stack_words.held_reason` reads `core/releases.holding`: the running releases that do not wait
for the CR. It already follows `after`, so a CR that the release waits for is no longer held by
it, with no change of that code (release-waits-edit-Q1). A test pins it: a CR ready with its PR
out of draft, read "do not merge: waits for <release>" in `status` and in `judge`, reads
"ready to merge" once `order after <release> --add <cr>` has run. The wording of the reading is
unchanged (see the question at the end).

### 4. `order hold` on a release stays refused (release-waits-edit-Q3)

`commands/orders_hold.py` is not touched. `order hold <release>` keeps its refusal "the release
stays above the CRs it waits for"; the fix is the edit of its waits.

### 5. A CR that joins later is told (release-waits-edit-Q4)

`release_waits.arrive` (called by `order add` in `commands/orders_apply.py`, and by
`release_gone` for the fixes of a release that left) keeps adding the CR to each release not
started, unchanged. It now also loops over the open releases that have started and have not
acted. For each one whose waits do not hold the CR, it adds nothing to the record and prints one
line among the `told` lines of `order add`:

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
release, a merged release PR):

- `skills/chantier/references/topics/chain.md` (the bullet on a release's waits),
- `skills/chantier/references/topics/release-chief-p1.md` (the bullet that starts "Prepare it
  as any CR"),
- `skills/chantier/references/topics/order-verbs-p1.md` (`order after`),
- `skills/chantier/references/topics/refusals-to-say-p1.md` (B: a started release that has not
  acted takes the CR with `order after <release> --add <cr>`, which is the way to merge it before
  the release; a release that has acted keeps today's ways),
- `skills/chantier/references/concepts.md` (the release CR paragraph),
- `skills/chantier/scripts/cli/src/chantier/declare/opening.py` (the `--release` help),
- `docs/use-cases-foreman.md` (the paragraph on a release that waits for every other CR).

The protective rule that a release stays above the CRs it waits for (`order hold`) is not
changed, and `docs/protective-rules.md` needs no row. The cards keep within their byte tests
(`tests/test_brief_bytes.py`).

## Decisions of `02-answers.md`

- **Q1, what is wanted.** Section 1 and 2: while a release has done nothing that cannot be
  undone (no PR, no pushed branch, no approval, no procedure word, no grant spent),
  `order after <release> --add|--remove` works on it even when it has started; the refusal stays
  once it has acted. Section 3: the reading "do not merge: waits for <release>" follows the
  release's waits.
- **Q2, a release that already acted.** Section 2: refused as today, the refusal naming what it
  did and the routes left.
- **Q3, `order hold` on a release.** Section 4: unchanged, still refused.
- **Q4, a CR that joins later.** Section 5: the `order add` line says that the release does not
  wait for it and gives `order after <release> --add <cr>`; nothing is added by itself.
- **Q5, scope.** The CLI's order commands, the reading `held_reason`, their cards and tests. No
  change to what a release does once it acts.

## Out of scope

- What a release does once it acts: `release go`, `release start`, `order merged`, `order
  abandon`, `order drop` and `done_actions` keep their rules.
- `order hold` of a release (Q3), and any new command or flag.
- A new way to merge a CR before a release that has acted.
- The stack driver, the forge and the board: no forge call, no git command, no message to a
  Driver. The web board's reading of a CR's order follows `after` as it does today.
- The wording of `held_reason`'s text.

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
    the others, and leaves the record untouched.
  - A release that has started, has not acted and whose grant is set but unspent still takes
    the edit.
  - `order add` of a CR, with a started release that has not acted, prints the line of
    section 5 with the CR's id and the release's, adds nothing to the release's `after`, and
    prints the "depends on" line instead when the CR depends on a CR the release does not wait
    for. With a release that has acted it prints no such line. `order after <release> --add
    <cr>` then runs.
  - The reading test of section 3 (the existing `test_releases_several.py` check of `status` and
    `judge` extended): "do not merge: waits for <release>" before the edit, none after.
  - `order hold <release>` still refuses with its text (an existing test, kept or added).
- Scenario (`scenario/run_scenario.py`): the release step that checks "what a release waits for
  is changed only before it starts" (the release has the user's procedure word there, so it
  has acted) keeps passing with its "has started" check; a new check beside it: a release
  started with no act accepts `order after <release> --add <cr>` for a CR added after its start,
  and the CR then reads ready to merge in `status`. The scenario's step 7 (`order add` accepted
  once the release has started) also checks the new line.
- `just check` on Linux, macOS and Windows; `just eval-dry-run` (a change under the CLI's
  `src/`); the pipeline's `just scenario (ubuntu-latest)` green at the PR's head, and the long
  gate `scenario` run locally on Windows before the PR is called ready to merge.

## Questions for the Chief of Staff

1. **A raw push.** The record knows a pushed branch only from a `push` or `ship` event. A
   Driver that ran a raw `git push` (refused by the rules, but possible) leaves no event, so a
   release that pushed that way reads as not acted and its waits stay editable. Is that
   acceptable, or should the check also read the remote (which the CLI does not do: no network
   for this command)?
2. **An approval or a procedure word given and not spent.** The answers list "no approval, no
   procedure word" among the acts, so this specification refuses the edit when either is on
   the entry, even though neither is irreversible by itself. Confirm this reading, or say that
   an unspent approval or word should be voided by the edit instead (as `void_gained` does for a
   release not started).
3. **The wording of the reading.** The reading says "waits for <release>" about the CR, which
   is the opposite of the fact (the release does not wait for the CR) and caused the confusion
   in batch-33. Q5 puts the reading in scope but no answer decides its words. Should the
   text change (for example: "<release> does not wait for it: `order after <release> --add
   <cr>`"), or stay as it is, as the cards quote it (`refusals-to-say-p1.md` B)?
