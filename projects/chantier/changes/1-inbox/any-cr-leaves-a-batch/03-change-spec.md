# Any CR can leave a batch, and a batch can hold several releases

## Goal

On the user's word, any change request (CR) of a batch, release and fix CRs included, can leave it
for `3-ready`, the backlog (`P1` to `P4`) or the trash. The one exception: a release that did an
irreversible action stays in its batch. A batch can hold as many release CRs as the user wants; they
run one at a time, in the order they were added, each with its own approvals and grant.

## Today

- `order drop` refuses a release or fix CR for any destination but the trash
  (`commands/orders_drop.py`: `<cr> is a release CR: it leaves the batch only to the trash
  (--note trash)`). It lets a release that already acted go to the trash.
- A batch has one release: `order add --release` refuses a second (`commands/orders_release.py`,
  `add_release`), the record holds one grant (`BatchRecord.release`, `core/records.py`), the
  release waits for every other CR, and `order add` is refused once it started
  (`check_release_open`).

Paths below are relative to `skills/chantier/scripts/cli/src/chantier/` unless they say otherwise.
`(Qn)` marks a point that waits for the answer to question n, at the end.

## 1. Any CR can leave

- `commands/orders_drop.py`, `drop`: the kind refusal goes. `order drop <cr> --note
  trash|ready|P1..P4` takes a release or a fix CR as it takes any CR. The inbox stays refused.
- The other rules of a drop apply unchanged to a release and a fix: a merged or already dropped CR
  is refused; a taken folder name is refused; a working CR records where it goes and `cancel`
  moves it; a PR is closed (trash) or turned to draft (the other destinations) by whoever does it
  today (the steering session, the stack driver in a stack); the folder gets `formerly.json`.
- A release that left counts as ended for the releases that waited for it.
- A release CR's fix CRs stay in the batch when it leaves. Each leaves only on the user's own
  request, to any destination (Q6 for what holds them after).
- A dropped fix no longer holds its release (`rails.pending_fixes`, as today for an ended fix).
- `declare/orders.py`: the help of `order` (its drop destinations, `--release`, `--fix-for`) says
  the new rules.

## 2. A release that acted stays

- Once a release CR did an irreversible action (Q1: what the CLI counts), `order drop` refuses it
  for every destination, the trash included, and `cancel` refuses it too. Exit code: precondition.
  Nothing changes. The refusal names the CR, the batch and the recorded action, and says it stays
  until it is released.
- The fact is recorded in the batch record, on the release CR's entry, so a new Driver or a later
  session reads it. No option or order lifts the refusal. The release ends by its own procedure
  (its hand-back, as today), so the batch cannot close before.
- A record written before this change does not hold that fact. For such a record the CLI derives it
  for each release CR, as far as question 1 counts each source: the entry's `merged_pr`
  (`rails_release.release_merged`), the published count of the old `release` grant that names it
  (section 5), and the log's `release-go` events of that CR answered `go`
  (`rails_release.release_go`). A release that acted before the change never reads as free to leave.
  A test covers it.
- `release start|go|published` (`commands/release.py`) refuse a release that left the batch or is
  leaving it (status `cancelled`, or a destination recorded): no `go` is ever answered for it.

## 3. What a leaving release loses; coming back

- When a release leaves (`leave_batch`), the approvals given to it lapse: its unused `approvals`,
  and, pending Q2, its procedure word (`order confirm`) and its grant. Its notes and the batch's
  events stay as history.
- When it comes back to a batch (`commands/came_back.py`, `reopen`, for the same batch; a new
  entry for another batch), nothing of them returns: the user gives them again. `reopen` clears
  them too, and clears a returning CR's `fix_for` (`order add --fix-for` sets it again).
- A CR that comes back to its batch is first removed from the `after` list of every release, then
  joins by the rules of section 4, as a new arrival: a started release does not wait for it, and
  two releases never wait for each other.
- How a former release is told from a change when it comes back: Q7.

## 4. Several releases in a batch

### Adding one

- `order add --note <folder> --release` is accepted whatever releases the batch holds or held,
  started or not. The refusal "a batch has one. Put the second release in the next batch" goes.
- `open --release N` still names one item of the open; further releases are added with
  `order add --release`.
- `order approve|grant|confirm <release-cr>` and `order add --fix-for <release-cr>` accept any
  release CR of the batch that has not ended; any other id is refused, naming the open releases.

### What each release waits for

- By default a release waits for every other CR of the batch that has not ended, fix CRs excepted
  (its own fixes hold it through `pending_fixes`, as today).
- A release never waits for a release added after it.
- A CR that joins is added to the waits of each release that has not started (`_started`: it ran no
  attempt and is still `queued`). A started release gets nothing: the CR goes to the next release.
  `check_release_open` and its refusal "`<release>` has started" go (Q3: when no next release
  exists yet; Q4: merging such a CR while a release runs).
- The procedure word of each release that gains a CR is voided, as today (`confirm-void`, one per
  release). A release that gains nothing keeps its word.
- `commands/opening.py`, `release_waits_for_all`, no longer appends to every open release: with two
  releases it would make them wait for each other.
- The user can give other instructions for what a release waits for (Q5: how).
- A CR waiting for a release stays refused (`order after`, `depends.json`); the two messages that
  say a release "waits for every other CR: a cycle" say instead that a CR does not wait for a
  release.

### One at a time

- Releases run one at a time, in the order they were added: each later release waits for the
  earlier ones, and that wait cannot be removed.
- A release in another's waits is met only once it ended (released, or gone), in every mode,
  stack and series included, where other CRs are met once handed back ready (`rails.waits_for`).
  `take` and `release go` refuse until then, naming it.

### What the rails read

These read the release's own waits, no longer every CR of the batch:

- `rails_release.release_go` (the `merge` answer);
- `commands/orders_merged.py`, `open_ids` (used by `order merged`, "the release PR merges last",
  and by `order confirm`);
- `rails._check_no_held`: only a held CR that the release waits for stops its start;
- `commands/driver_checks.check_release_branch` (section 6).

Each message keeps its meaning and names only the CRs that release waits for.

## 5. Grant, approvals and fixes: per release

- Each release CR has its own approvals (as today, on its entry), procedure word and grant: the
  allowed releases without asking, the count published, the fixes switch, and its budget (Q8: what
  a release's budget bounds). The grant moves from the batch record's single `release` field to the
  release CR's entry (`core/records.py`).
- A record written before this change still works: its `release` grant belongs to the CR its `cr`
  names, with its counts. This is required, since the running batch-32 holds such a record and the
  session runs the CLI live from the main checkout. A test covers it. Whether that release already
  acted is derived as section 2 says, its published count included.
- `order add --release` gives the new release the default grant (none), as today. `open`'s
  `--autonomous-releases` and `--grant-fixes` apply to the `--release` item only.
- `release published`, `release go`, `fix_go`, `check_granted_fix` and the limit of three granted
  fixes (`MAX_GRANTED_FIXES`) read the grant of that release, or of the release the fix is for.
  One release's grant never allows another's action. A fix whose release left has no grant.
- The shown grant is per release: `handoff`'s facts (`commands/facts.py`), the batch brief
  (`commands/opening.py`, "Release grant:"), and the `batch:` line's "under the grant" clause
  (`status/ready_line.py`), which names the open releases that carry a grant.

## 6. Stack and series batches

With one release and no CR added after it started, every result below is today's.

- `stacks.chain`: a release sits above every CR it waits for and below every CR it does not wait
  for; an earlier release sits below a later one. It is no longer always last.
- In a series, `stacks.chain` is empty and `rails.series_predecessor` skips releases. There an open
  release is the predecessor of the CRs above it, for the start branch (`stacks.start_on_for`), the
  base (`stacks.start_base`), the chain check (`commands/chain_check.py`, through
  `stack_chain.chain_below`) and the next merge (`stacks.next_merge`, which today leaves releases
  out). So a CR added after a release started is not based on the change CR below that release, and
  is not named as the next merge before the release PR.
- A release whose PR is merged stays open, `queued` with no PR, until it is published
  (`rails_release.release_merged`). Once its PR is recorded merged (`merged_pr`), it counts as
  merged for:
  - the chain: it leaves `stacks.chain`, and in a series it is no longer an open predecessor;
  - the base: the CRs above it no longer take its merged branch as their base, but the one they
    would take over a merged CR;
  - the restack: `order merged <release>` prints the restack line for the CRs that stood on its
    branch (`commands/orders_merged.py`, `chain_above`; today `commands/orders_apply.py` gives a
    release none);
  - the stack's readiness ask: it no longer holds it back.
- A later attempt's PR of such a release sits on the default branch, outside the chain: no CR stands
  on it. The release stays open only for the next release's wait (section 4) and the close
  (section 7).
- A release's base is the highest open CR under it (`stacks.top_cr`, now for one release), and
  `check_release_branch` requires that branch to hold the head of each open CR it waits for, not of
  the CRs above it.
- `chantier stack <crs>` (`commands/delivery.py`) refuses an order that puts under a release a CR
  it does not wait for, or over it a CR it waits for. The reorder at `order mode`
  (`commands/orders_reorder.py`) and the places `park` and `order unhold` give
  (`park.place_on_top`) keep each CR on its side of each release.
- `status` and `next` (`status/due.py`): a restack is owed by the position in the chain; the
  stack's readiness ask is due when every CR under the lowest unfinished release (one whose PR is
  recorded merged counts as merged here, as above) is handed back ready, so CRs above it do not
  hold it back (all CRs when there is no such release, as today).
- `forge-stack` (`commands/forge_stack.py`, `forge_stack_gh.py`, `forge_stack_gitlab.py`):
  check 5 holds each release's PR or MR at its place in the chain (the CR above it may target its
  branch); the success line says "the release on top" only when the top row is a release; the
  create, rebuild and unstack orders follow the chain.
- Merging a release PR merges what is under it; the PRs above form the next stack, as a partial
  merge does today.

## 7. Close, retro

- The close waits for every release to be finished or gone, like any CR
  (`core/endblockers.py`, unchanged: every CR must have ended).
- `history.release_retro_line` gives one line per release that has its `work/retro.md`, not only
  the first.

## 8. Cards, help topics and docs

Under `skills/chantier/references/`, remove "one release per batch", "trash only", "waits for every
other CR, later ones too", "`order add` stays refused once it has started" and "the release stays
last / is the top", and say the rules above:

- `concepts.md` (the batch's merge order, the drop destinations, the release CR);
- `topics/order-verbs-p1.md`, `order-drop.md`, `drop.md`;
- `topics/release-chief-p1.md`, `release-chief-p2.md`, `release-take.md`, `merge-under-grant.md`,
  the `release-chief-auto-*`, `-approve-*` and `-after-*` topics where they assume one release;
- `topics/refusals-to-say-p1.md` and `refusals-to-say-more.md` (rows B and E);
- `topics/chain.md`, `delivery-time-p1.md`, `stack-run.md`, `stack-takes.md`, `stack-make.md`,
  `stack-checks.md`, `stack-changes.md`, `stack-drop.md`;
- `topics/hold.md`: only a held or parked CR that a release waits for stops that release
  (`rails._check_no_held`, section 4);
- any other card or topic found saying the same, `release-driver.md` and `foreman.md` included.

The same sayings outside the cards change too:

- `CONTRIBUTING.md`, "Release", step 3 (the release PR merged "last");
- `docs/use-cases-foreman.md` (lines 59 and 132-133) and `docs/use-cases-direct.md`;
- `docs/batch-modes.svg` with its texts file `docs/batch-modes-texts.md`, and
  `docs/batch-pace.svg` (line 168);
- `evals/SCORECARD.md`, rows C2 and C18;
- `evals/claude-planted/RUNBOOK.md` (lines 28, 74 and 102);
- `docs/protective-rules.md`, rule B12, changed by `rails._check_no_held`, with its quotes of
  `topics/hold.md`;
- the messages at `commands/orders_after.py:84-86` (`order after` on a release: "every other CR of
  the batch"; what the command then allows is Q5) and `commands/orders_hold.py:30` ("the release is
  the top piece of the stack"; the refusal itself stays).

Also: `commands/opening.py`, `_release_tag`; the `--release` help of `declare/opening.py`;
`docs/protective-rules.md` (a row for the new refusal of section 2, and the release rows that change);
`README.md` where it says a release CR is the top of a series or stack; `scenario/README.md`.
Role contracts stay in the cards; the CLI gains only the refusals above.

## Decisions from the grill

| `02-answers.md` | Decision | Where |
| --- | --- | --- |
| 1 | Any CR leaves a batch on the user's request, to backlog or trash; several release CRs per batch | 1, 4 |
| 2 | Done now, in batch-32, without the local long gate | Evidence |
| 3 | Both subjects in this CR | 1 to 8 |
| 4 | A release that did an irreversible action stays (refused) | 2 |
| 5 | A leaving release's approvals lapse, asked again if it comes back | 3 |
| 6 | Its fix CRs stay; each leaves only on the user's request | 1 |
| 7 | By default each release waits for all the others; the user can instruct otherwise | 4 |
| 8 | One release at a time, in the order added | 4 |
| 9 | Approvals and grant per release | 5 |
| 10 | `many-releases-per-batch` to the trash if all its points are handled | below |
| 11 | Restatement accepted (a release never waits for a later release; a CR added after a start goes to the next one; the close waits for every release; cards updated); destination batch-32 | 1 to 8 |

### `many-releases-per-batch`

Its points and where they are handled: several release CRs per batch (4); which CRs each waits for
(4); the cards and help topics saying one per batch, `help release-chief` among them (8); the grant
and approvals (5); the close (7). All are covered, so the Chief of Staff moves
`2-backlog/P1/many-releases-per-batch` to the trash. This is no part of the code change.

## Out of scope

- Releases running in parallel.
- Any way to remove a release that acted.
- The inbox as a drop destination.
- `order hold`, `park`, `order waive` and the reorder at `order mode` applied to a release or fix
  CR: their refusals and exclusions stay.
- A CR waiting for a release.
- Several `--release` items at `open`.
- The web board, the live view and the mod pane.
- Dropping a particular CR (the release CR of batch-32 included): the user's own order, once this
  change is merged.

## Evidence

- `just check` passes on Linux, macOS and Windows; `just eval-dry-run` passes at the pushed head
  (the CLI's `src/` changes).
- Long gate: the pipeline's `just scenario (ubuntu-latest)` is green at the PR's head. The local
  Windows long gate is waived on the owner's word (answer 2). `order waive <cr>` is refused without
  `--follow-up <folder>`, the change request that runs the gate on main afterwards
  (`commands/orders_waive.py`, `waive_cr`): the Chief of Staff files that follow-up change request
  and names it in the waiver.
- Tests in `skills/chantier/scripts/cli/tests/`, few, parametrized, in-process:
  - `test_order_drop_to.py`: the trash-only test becomes: a release and a fix leave to `ready`, a
    `P<n>` and the trash; a release that acted is refused for each destination and by `cancel`,
    with an unchanged record;
  - approvals (and, per Q2, procedure word and grant) are gone after the drop and after the return;
    `release go` on a release that left is refused;
  - two releases: the second is accepted; the first does not wait for it; the second waits for the
    first until it ended; a CR added after the first started is waited for by the second only;
    one release's approval or grant allows nothing on the other;
  - stack and series: the chain order, the release's base, the `stack` refusal and the `order
    mode` reorder, with a CR above a release;
  - a record with the old single `release` grant is read and written back without loss;
  - a release of a record written before this change, with a `merged_pr`, a published count or a
    logged `release go` answered `go` (as far as question 1 counts them), is refused by `order drop`
    and `cancel`;
  - the existing tests that build a `release` grant (`test_rail_refusals.py`, `test_batch_end.py`,
    `test_park.py`, `test_stack_hold.py`, `test_ready_line.py`) still pass, changed only where the
    record's shape or a message changed;
  - the card tests (`test_card_homes.py`, `test_card_names.py`, `test_brief_bytes.py`) read the
    shipped cards at the head under test.
- Scenario (`scenario/run_scenario.py`): `release_last` no longer expects the refusal of a second
  release or of `order add` after a start; it and `release_on_stack` cover, across the three modes:

| Mode | Proved in the scenario or a test |
| --- | --- |
| parallel | two releases in turn; the second starts once the first ended and its own CRs merged |
| series | a CR added after a release started sits above it: the open release is its predecessor for the start branch, base, chain check and next merge |
| stack | two releases at their places in the chain; a release that never acted leaves to `3-ready` |

## Questions for the Chief of Staff

1. **What counts as an irreversible action done?** The CLI sees no tag or publication. Recommended:
   any of a `release go` answered `go` for that release (the steering session's merge `go`
   included), its release PR recorded merged, or `release published`. An action that failed after
   its `go` still counts. A fix's merge does not count for its release. The narrower reading
   (published or release PR merged only) would let a release with a pushed tag leave, which
   answer 4 refuses.
2. **Do "the approvals" that lapse include the procedure word (`order confirm`) and the grant
   (`order grant`)?** Recommended: yes, all three, and the published count with the grant.
3. **A CR added after a release started, with no later release in the batch.** Recommended:
   accept it; `order add` says that no release waits for it yet; the next `order add --release`
   takes it. The other choice keeps today's refusal until a next release is added.
4. **May the user merge such a CR while the earlier release is still running?** Merged into the
   default branch, it could ship with that release, not the next. Recommended: its ready line and
   `judge` say "do not merge until `<release>` is finished"; the CLI still records a merge the user
   made, since it never decides a merge.
5. **How are "other instructions" (answer 7) given?** Recommended: `order after <release>` becomes
   allowed while the release has not started: `--remove <refs>` excludes those CRs (later arrivals
   still join), `--add <refs>` puts them back, `--note <refs>` fixes the list (later arrivals do not
   join it); a later release or an earlier release's wait is refused; in a stack or series, only a
   CR still `queued` and not placed can be excluded, and it moves above the release.
6. **A fix CR whose release left the batch.** Recommended: it stays an ordinary CR that each
   release not yet started waits for; its merge is the user's (no grant); its link is kept, so it
   counts again as that release's fix if the release comes back.
7. **A release that comes back to a batch.** `formerly.json` does not record the kind, so
   `order add` without `--release` would make it an ordinary change. Recommended: `formerly.json`
   records the kind, and a former release joins only with `--release` (`open` or `order add`
   refuses otherwise, naming the option); a former fix comes back as a change unless `--fix-for`.
8. **What does a release's own budget bound (answer 9's question named the budget in the grant)?**
   Today `budget=<usd>` sets the batch's one budget. Recommended: each grant records its own amount,
   which bounds the spend of that release CR and its fixes for what the grant allows; the batch's
   budget (`open --budget`, `order budget`) stays and still stops everything; a grant still needs
   one of the two. The other choice keeps one batch budget shared by every grant.
