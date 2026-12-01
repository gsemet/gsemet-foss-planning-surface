# Any CR that leaves a batch leaves nothing behind in the stack

## Goal

When any change request (CR) leaves a batch, the CRs stacked on it cannot be merged while they still
hold its changes. This is the rail that `any-cr-leaves-a-batch` (merged, PR 494) built for a release
that leaves or is abandoned, extended to every CR that leaves: the CRs above it read
`do not merge: carries <cr>'s changes`, nothing starts on them, `order drop` prints the route that
takes the changes out, and `ship` refuses a head that still holds them.

## Today

Read at `5776b305` (main). Paths are relative to `skills/chantier/scripts/cli/src/chantier/` unless
they say otherwise.

- The mark, the route and the rail exist, for a release only:
  - `commands/orders_drop.py`, `drop`: `marked = carries.mark(b, c) if c.kind == "release" else []`.
    A dropped ordinary or fix CR marks nothing and prints no route.
  - `commands/orders_abandon.py` calls `carries.mark` too; `order abandon` takes a release only.
  - `commands/carries.py`: `mark` (writes `Carry(release=<id>, heads=…)` on each open, started CR
    above, from the record alone, in a stack or a series batch only), `route` (the lines printed),
    `above`, `recorded_heads`.
  - `core/release_records.py`, `Carry`: its `release` field names the release.
  - `core/releases.py`, `marked`; `stack_words.py` (`held_reason`, `draft_waits`), `rails.py`
    (`_unmet_word`, `_met`), `stacks.py` (`start_on_for`, `_start_candidate`), `status/due.py`
    (the test that no mark holds a CR back, line 87) and `status/release_due.py` (`marked_restacks`): they read the
    mark of any CR and name the id it holds, whatever kind of CR the id belongs to.
  - `commands/release_rail.py`, `cleared_marks`, read by `ship` (`commands/delivery.py`): refuses a
    head that holds one of the marked CR's unmerged commits or a copy of its patch (read-only
    `git cherry`), and clears the mark on a clean head. Its refusal words `was abandoned` or
    `left the batch`.
  - `commands/came_back.py` and `lifecycle/moveout.py` (`_record_origin`) carry the mark through
    `formerly.json`.
- A dropped CR that is not a release leaves its unmerged changes in the CRs stacked above it, with
  nothing to say so:
  - `order drop` prints a line only for a held or parked CR (`_apart_line`: who waited with it, and
    a tail naming who takes its commits out), and `drop.md` and `stack-drop.md` leave the route to
    the card: after the drop, the steering session sends `take stack --note "drop: <cr> to
    <destination>"` (stack), and a series has the `rebase: <cr> dropped` note for the CRs that
    waited with a held or parked CR only (`references/topics/retake-notes.md`). An open CR whose
    `after` names the dropped CR gets, from `stack-drop.md`, "ask the Chief of Staff once, hold the
    take".
  - A CR above it can read "ready to merge". `ship` refuses another CR's commits only on a PR out
    of draft on the default branch (`commands/delivery.py`, `_refuse_foreign`), and a restack is
    owed after a merge only.
- In a parallel batch the record has no order of CRs standing on each other (`start_on` is empty):
  a CR that started on another's branch is read from its `after`.

## What changes

### 1. The mark is written for any CR that leaves

- `commands/orders_drop.py`, `drop`: the `c.kind == "release"` test goes. `carries.mark(b, c)` runs
  for every CR the order drops, before its folder moves, and for a working CR at the drop order,
  before `cancel` (as for a release). `release_gone` keeps running for a release only. A held or
  parked CR is read while it is still apart: `drop` works out its dependents (those `_apart_line`
  names, `stack_apart.dependents`) before `held` or `parked` is unset, and hands them to `mark`.
- `commands/carries.py`, `mark`: the rule is the release's, whatever the CR's kind. Nothing is
  marked for a CR with no recorded head (no `ship`, `push` or entry head: it never gave anything to
  a CR above) and for a CR whose PR was recorded merged (`merged_pr`; an ordinary CR is refused by
  `drop` once merged, so this stays a release's case). Otherwise the marked CRs are the open CRs
  that have started (`core/releases.has_started`), are not a fix of a release that stays
  (`fix_apart`, as today), and are in one of three places:
  1. in a stack or a series batch: above the leaving CR in the batch's order
     (`core/releases.ranked`) or started on its branch (`start_on`), held and parked ones
     included, as today;
  2. in every mode, a parallel batch included: a CR whose `after` names the leaving CR. The mark is
     read from `after` plus the CR having started; what `start_on` records does not change (the
     record keeps none in a parallel batch);
  3. in every mode: a dependent of the leaving CR when it is held or parked (the CRs that waited
     with it, `stack_apart.dependents`, worked out before it is unheld).
  - written from the record alone: no git read can block the order.
- A CR that is marked but does not hold the leaving CR's changes (it started on the default branch,
  for instance) is cleared by its next `ship` of a head that holds none of them, with no rebase
  needed (`cleared_marks`, unchanged for it).
- The record's key stays `release` in `Carry` (`core/release_records.py`) and in `formerly.json`:
  a record or a folder written by the shipped build reads unchanged, and none needs a migration.
  Its docstring, and the names and messages that say "release" for a mark, say "CR": a mark names the
  CR that left, a release or not.
- A CR can carry several marks (a release's and a CR's, two CRs'): one `Carry` per CR that left,
  each read, shown and cleared on its own, as today (`mark` replaces the entry of the same id and
  keeps the others).
- Consequence for a release: rule 2 and rule 3 also apply to a release that leaves or is abandoned
  (one function marks); a started CR whose `after` names it, or that waited with it, now carries its
  mark in a parallel batch too. This is the same rail, applied where the shipped build wrote none.

### 2. What a marked CR reads, and what it blocks

Nothing to build: the readers already name the id of the mark, so they say the new case with the
words they have, in every mode. The specification states it so the tests prove it for an ordinary CR:

- the marked CR is never "ready to merge": it reads `PR in draft`, and its hand-back line,
  `status`, the ask `judge` words and the web board say `do not merge: carries <cr>'s changes`
  (`stack_words.py`, `status/ready_line.py`, `status/judge_words.py`);
- `stack --out-of-draft` refuses it naming the leaving CR; `forge-stack` does not report it as
  "still a draft";
- it is not met for a wait or a series successor (`rails.waits_for`, `_met`), and no CR starts on its
  branch (`stacks.start_on_for`, `_start_candidate`);
- `next` (`status/release_due.py`, `marked_restacks`) shows a restack owed for it until it is clean
  (a held or parked marked CR once it is back, as today).

### 3. The route `order drop` prints

`commands/carries.py`, `route` is the one function, with the words of a CR in place of a release's:

- the first line: `<crs> carry <cr>'s changes: do not merge them until it is out` (the id of the CR
  that left; the release's wording, word for word), then `turn the PR of <cr> back to draft first: <link>` for each marked CR whose PR is
  out of draft;
- stack: `take stack --note "drop: <cr> to <destination>"`, or `[foreman→stack] note drop: …` to a
  running stack driver, then the drop steps of `stack-changes.md`; a working CR above gets
  `[foreman→driver <cr>] note rebase: stacked on <cr below>, without <cr>`. These are the words
  the cards give today for a dropped CR, so the stack driver's reading of `drop: <cr> to
  <destination>` does not change;
- series, bottom up: `take <cr> --note "rebase: <cr> dropped"` for a ready or blocked CR, the same
  note to the Driver of a working one. In a parallel batch the same notes, with no `series, bottom
  up:` prefix (there is no order). A held or parked marked CR gets no step in the route: its mark
  stands, and `ship` refuses it once it is back until its head is clean;
- the held or parked CR's own line: when the drop marks at least one of its dependents (Q1 of the
  critic's answers), the mark replaces `_apart_line`'s tail (`the stack driver takes it out of their
  branches …` / `their Drivers rebase …`), so the instruction is printed once, by the route; the line
  keeps its head (`<cr> was held; waiting with it: <crs>`). When it marks none of them, the line is
  today's, tail included;
- a drop that marks no CR keeps today's output and today's cards' route, word for word. The
  existing standing rule "after a drop in a stack, `take stack --note "drop: …"`" stays for it (the
  stack driver still rebuilds the stack without the dropped PR).

`commands/orders_abandon.py` is unchanged: `order abandon` takes a release only. `chantier cancel`
(`commands/release.py`, `cancel`) needs the drop order that records the destination, which has
already written the mark for a working CR: `cancel` writes no mark of its own and prints no route.
No restack is started by the CLI: the route is printed, and the steering session and the stack driver
run it.

### 4. The rail is `ship`'s, as for a release

`commands/delivery.py` (`ship`) and `commands/release_rail.py` (`cleared_marks`) change only in the
words they say for a CR that is not a release, and in what they read as "under" in a parallel batch:

- the refusal names the CR that left, `was abandoned` (a release only) or `left the batch`, and the
  rebase to run. The check is the same: a head that holds a commit of the leaving CR's recorded
  heads or remote branch tip that is neither on the default branch nor in the recorded head of the
  CR now below (that does not carry the mark itself), or a copy of its patch; git unable to read
  the commits says to fetch and ship again. Marked CRs are cleared bottom up (a CR under it that
  still carries the same mark excuses nothing). The limit the cards already say stays: a commit
  rewritten while a conflict was resolved is another patch.
- In a parallel batch there is no CR "under" a marked CR by order: `under_without` reads the order
  of a stack or a series. There the CRs under a marked CR are its open `after` CRs other than the
  leaving one, and the leaving CR's own open `after` CRs that do not carry the mark; their recorded
  heads excuse commits as a CR below does in a stack, and the base the refusal names is the default
  branch when none has a PR. A test proves it for a leaving CR that itself waited for a kept CR:
  the kept CR's commits, which the marked CR holds below the leaving CR's, are not refused.

The mark follows the CR through `reopen` and `formerly.json`, and goes when the CR joins on a fresh
branch or is recorded merged: unchanged (`commands/came_back.py`, `lifecycle/moveout.py`).

### 5. Cards and docs: only where a sentence becomes misleading

On the owner's rule for this batch, a card sentence changes only where the old one stops being true
or says "release" alone for the mark; no card is added, and `AGENTS.md` stays (no rule it holds
becomes false).

**The cards are edited against the cards as they stand at the CR's rebased head**, after the batch's
card CRs (CR-516 to CR-519 and CR-524). The sentences quoted below are read at `5776b305` and are
pointers to what to look for, not fixed text: the implementer reads each line at the rebased head
first and changes it only if it still says what is described here; `test_card_homes.py` reads the
quotes at the head under test.

- `topics/stack-drop.md`:
  - second bullet ("A release dropped or abandoned with its PR not merged: the line names the CRs
    that carry its changes"): it says the same for any CR dropped with started CRs above it (the
    line `order drop` prints), the release's abandonment kept;
  - first bullet: the sentence that gives a CR that waited with a dropped held CR the `rebase: <cr>
    dropped` note "by the usual path", and the sentence "An open CR whose `after` names the dropped
    CR: ask the Chief of Staff once, hold the take until the answer". A started CR whose `after`
    names the dropped CR now carries its mark and has its steps in the line, so the ask no longer
    applies to it; it stays only for what the mark does not cover;
- `topics/retake-notes.md`, the `rebase: <cr> dropped` line (limited to a held or parked CR this one
  waited with) and the `rebase: <release> abandoned|dropped` line: one note, `rebase: <cr> dropped`,
  for a CR that reads `do not merge: carries <cr>'s changes`; `abandoned` stays for a release;
- `topics/drop.md` (the `<crs> carry <release>'s changes` line) and `topics/order-drop.md` (the last
  bullet, which limits the mark to a stack or series release): any CR that leaves, in any mode, not
  only a release in a stack or a series;
- `docs/protective-rules.md`, row R2: "A CR carrying the changes of a CR that left the batch (a
  release that was abandoned included) is not to be merged until they are out", its quoted card
  lines matching the changed cards (`test_card_homes.py` reads them at the head under test).

The other cards that say `carries <release>'s changes` as a placeholder (`merge-words-p1.md`,
`stack-joins.md`, `stack-changes.md`, `retake.md`, `concepts.md`) stay as they are.

## Out of scope

- A change to `order abandon` (a release only), to the grant, approvals or waits of a leaving
  release, or to a release's mark in a stack or a series: `any-cr-leaves-a-batch` stays as shipped,
  but for the two rules of section 1 that add marks in a parallel batch and for a held or parked
  CR's dependents.
- Removing the changes by the CLI: the route is run by agents (`take stack`, `take <cr> --note`);
  chantier edits no branch and runs no rebase. `ship` stays the one rail, read-only in git.
- Detecting a commit rewritten in a conflict resolution (another patch).
- A change to what `start_on` records, or an order of CRs in a parallel batch.
- A CR that is merged, or a PR the user merges while the mark stands: the user's merge is recorded
  (`order merged`) as today.
- The web board and the TUI beyond what they already print from the mark (the `do not merge` word).

## Evidence

- `just check` passes on Linux, macOS and Windows; `just eval-dry-run` passes at the pushed head
  (the CLI's `src/` changes).
- Long gate: the pipeline's `just scenario (ubuntu-latest)` is green at the PR's head. The CR
  changes the CLI and the cards, so `AGENTS.md`'s local `chantier gate <cr> scenario` rule applies
  to its place in the batch.
- `just mod` and the pane's screenshot are not owed: no `hooks/`, `types/` or `STATUS.json` field
  the pane shows changes.
- Tests in `skills/chantier/scripts/cli/tests/`, few, parametrized, in-process, built on
  `test_release_carries.py`'s `world` and the helpers it uses:
  - `test_release_carries.py`: `test_the_drop_of_another_cr_marks_nothing` goes (it asserted the
    behaviour this change removes); parametrize the first test and the working-CR one over the
    kind of CR that leaves (release, ordinary), the mode (stack, series) and the destination
    (`trash`, `ready`, `P2`; a working CR dropped at its order): the CRs above it carry its id,
    `order drop` prints the route with the right notes, `stack --out-of-draft` refuses, nothing
    starts on the marked CR, the restack is owed;
  - a CR dropped in a **middle** of a stack of three (A, B, C above): C carries B's changes only,
    A is not marked; and with a release above, the release is not marked while it is not started;
  - a parallel batch: a started CR whose `after` names the dropped CR carries its mark (an
    ordinary CR that leaves, and a release), one that has not started or does not name it does not;
    `ship` of its head that still holds the dropped CR's commit is refused, a clean head clears it;
    the leaving CR that itself waited for a kept CR (the section 4 test);
  - a held and a parked CR dropped with a started dependent (`test_hold_live*.py` / `test_park*.py`
    helpers, in the file nearest to each): the dependent carries the mark and reads
    `do not merge: carries <cr>'s changes`; the held CR's line keeps its head and prints no tail,
    the route prints the instruction once; with no started dependent the line is today's, tail
    included (the existing assertions stay);
  - `ship` of a marked head that still holds a commit of the dropped CR is refused naming it, and
    a rebased head clears the mark (`test_carry_ship.py`, or the same file as above);
  - a CR that never shipped and a dropped CR whose PR was merged: no mark, today's output unchanged;
  - the mark stays on a CR that leaves and comes back (existing test, widened to an ordinary CR);
  - a CR carrying two marks (a release's and a CR's): each is read and cleared on its own;
  - `cancel` after the drop of a marked CR leaves the mark and prints no second route (in
    `test_order_drop_to.py`);
  - the cards: `test_card_homes.py` and `test_card_names.py` read the shipped cards at the head
    under test (the changed cards, the R2 row's quotes). Tests are added to the files named, within
    the 30 s allowance of `just test`.
- Scenario (`scenario/run_scenario.py`): the existing steps that drop a CR of a stack or a series
  still pass. A step that drops an ordinary CR with a started CR above it and reads the
  `do not merge: carries <cr>'s changes` line is added only if the Foreman judges the long gate's
  length allows (not owed by this specification).

## Decisions of `02-answers.md`

| Answer | Decision | Where |
| --- | --- | --- |
| 1 | The release rail of `any-cr-leaves-a-batch` extends to any CR that leaves a batch: the CRs stacked on it read `do not merge: carries <cr>'s changes`, nothing starts on it, `order drop` prints the route | What changes 1 to 5 |
| 1 | Destination: the running batch batch-33 | the CR's `Destination` line |
| 2 | Reuse the release's mark and wording for `order drop`, `abandon` and `cancel`; no automatic restack; the mark clears as for a release | 1, 3, 4 |
| 2 | A card sentence only where an old one becomes false; no `AGENTS.md` edit; tests parametrized in existing files; open points take the default; a cause left unfound after a time-boxed look goes in Known gaps | 5, Evidence, Points taken for the owner |
| 3 (critic Q1) | The dependents of a dropped held or parked CR are marked and read `do not merge: carries <cr>'s changes`; the mark replaces `_apart_line`'s tail, so the instruction is not printed twice | 1 (rule 3), 3 |
| 3 (critic Q2) | The CRs whose `after` names the dropped CR and that started on its branch are marked in every mode; the mark is read from `after` plus a started CR, with no change to what `start_on` records | 1 (rule 2), 4 |
| 3 (critic fix 1) | Card edits are made against the cards at the CR's rebased head, after CR-516 to CR-519 and CR-524; the quoted sentences are pointers | 5 |
| 3 (critic fix 2) | The series sentence "a held or parked CR is cleaned once it is back" is dropped; a held or parked marked CR has no step in the route, its mark stands | 3 |

## Points taken for the owner

The owner's second answer (2026-12-01, "Stop les questions") says an open point takes the night's
default, noted here as taken for the owner: reuse the release's mark and wording for `order drop`,
`abandon` and `cancel`, no automatic restack, and the mark clears as it does for a release. The
critic's two questions took the answers recorded in `02-answers.md` (its recommended ones). Taken:

1. **How wide "stacked on it" is.** Every started CR above the leaving CR in the order, as for a
   release; one that holds none of its changes is cleared by its next `ship`, with no rebase.
2. **Parallel batch, and the dependents of a held or parked CR.** Marked, by the two added rules of
   section 1 (the critic's Q1 and Q2); a started CR whose `after` names the leaving CR, in every
   mode.
3. **The commits that excuse a mark in a parallel batch** (section 4): the recorded heads of the
   open `after` CRs of the marked CR and of the leaving CR that do not carry the mark. A
   consequence of rule 2 that the answers do not name; it takes the stack's own rule (a CR below
   excuses its commits) with the `after` CRs as the CRs below.

## Questions for the Chief of Staff

None open. If the owner wants a point above decided otherwise (a narrower mark for the `after`
dependents of a parallel batch, or another reading of "under" for a parallel batch's `ship`), it is
a change to sections 1 and 4 only.
