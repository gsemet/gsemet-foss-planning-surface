# Any CR can leave a batch, and a batch can hold several releases

## Goal

On the user's word, any change request (CR) of a batch, release and fix CRs included, can leave it
for `3-ready`, the backlog (`P1` to `P4`) or the trash. A release that did an irreversible action
stays in its batch; if it can never finish, the user declares it abandoned and the batch can close.
A batch can hold as many release CRs as the user wants; they run one at a time, in the order they
were added, each with its own approvals, grant and budget amount. A grant covers one release and
its direct fixes only: in a stack the user merges what is under the release.

## Today

- `order drop` refuses a release or fix CR for any destination but the trash
  (`commands/orders_drop.py`: `<cr> is a release CR: it leaves the batch only to the trash
  (--note trash)`). It lets a release that already acted, or a running release with an open PR, go
  to the trash.
- A batch has one release: `order add --release` refuses a second (`commands/orders_release.py`,
  `add_release`), the record holds one grant (`BatchRecord.release`, `core/records.py`), the
  release waits for every other CR, `order add` is refused once it started
  (`check_release_open`), and `budget=<usd>` of a grant sets the batch's budget
  (`commands/orders_apply.py`, `_grant`).
- A release that acted and cannot finish keeps its batch from closing.
- A stack has one long gate, on its top. The web board draws every release on top or last.
- No card keeps a release PR out of the user's stack merge: `merge-series-stack-p2.md` says no
  grant lets a session merge a stack that holds the release PR.
- A dropped CR's commits are taken out of the CRs above it by a card route only
  (`topics/stack-drop.md`, `stack-changes.md`). `ship` refuses another CR's commits only on a PR
  out of draft on the default branch (`commands/delivery.py`, `_refuse_foreign`), and a restack is
  owed after a merge only (`status/due.py`, `_restacks`).

Paths below are relative to `skills/chantier/scripts/cli/src/chantier/` unless they say otherwise.
A release is **started** once it ran an attempt or left `queued`
(`commands/orders_release.py`, `_started`). It is **finished** once released, gone (left the batch)
or abandoned; it then counts as ended for the releases after it.

## 1. Any CR can leave

- `commands/orders_drop.py`, `drop`: the kind refusal goes. `order drop <cr> --note
  trash|ready|P1..P4` takes a release or a fix CR as it takes any CR. The inbox stays refused.
- A running release with an open PR does not leave. A release CR that is `working` (its Driver is
  active: the status `drop` already reads for that) and records an open PR is refused for every
  destination, the trash included, so that its PR cannot be merged while it is leaving. Exit code:
  precondition. Nothing changes. The refusal names the CR and the PR, and says the drop is taken
  once its Driver has handed it back.
- A working release with no open PR leaves as any working CR does: the destination is recorded and
  its lease ends, so its old Driver's next command, `ship` included, answers `claim lost` and
  records nothing.
- The other rules of a drop apply unchanged to a release and a fix: a merged or already dropped CR
  is refused; a taken folder name is refused; a working CR records where it goes and `cancel`
  moves it; a PR is closed (trash) or turned to draft (the other destinations) by whoever does it
  today (the steering session, the stack driver in a stack); the folder gets `formerly.json`.
- A release that left counts as ended for the releases that waited for it.
- A release that leaves while CRs are stacked on it, its unmerged changes still in them, is treated
  as an abandonment for those CRs: they cannot be merged until the changes are removed, by the mark,
  route and rail of section 2.
- A release CR's fix CRs stay in the batch when it leaves. Each leaves only on the user's own
  request, to any destination (section 3 says what they are after).
- A dropped fix no longer holds its release (`rails.pending_fixes`, as today for an ended fix).
- `declare/orders.py`: the help of `order` (its drop destinations, `--release`, `--fix-for`,
  `abandon`) says the new rules.

## 2. A release that acted stays, or is abandoned

### What counts as an irreversible action

- Any of these, for that release CR: a `release go` answered `go` (the merge's `go` included), its
  release PR recorded merged (`merged_pr`), or its publication declared (`release published`). It
  counts even if the action then failed. A fix CR's `go` or merge does not count for its release.
- The fact is recorded on the release CR's entry, so a new Driver or a later session reads it.
- A record written before this change does not hold it. The CLI derives it for each release CR from
  the entry's `merged_pr`, the published count of the old `release` grant that names it (section
  5), and the log's events of that CR (`release-go` answered `go`, `release-published`). A release
  that acted before the change never reads as free to leave. A test covers it.

### It stays

- `order drop` refuses such a release for every destination, the trash included, and `cancel`
  refuses it too. Exit code: precondition. Nothing changes. The refusal names the CR, the batch and
  the recorded action, and says it stays until it is released or the user declares it abandoned.
- No option lifts the refusal.
- `release start|go|published` (`commands/release.py`) refuse a release that left the batch, is
  leaving it (status `cancelled`, or a destination recorded) or is abandoned: no `go` is ever
  answered for it.

### Abandoned, on the user's explicit word

- New order: `order abandon <release-cr> --note "<the user's words>"`. The cards let the Chief of
  Staff record it only on the user's explicit word, quoted.
- It is for a release that did an irreversible action and has not ended. Any other CR is refused;
  a release that never acted leaves by `order drop`.
- It records, on the release's entry, the user's words and the list of the actions already done:
  each `go` with the action it named, the merged release PR, each publication note. The command
  prints that list.
- The release stays in the batch. It counts as ended wherever a merged or cancelled CR does
  (`rails.ENDED`, `core/waits.ENDED`, `status/words.ENDED`, and every other place that tests for an
  ended CR), and it reads `abandoned`, never merged or dropped: `status`, its `STATUS` files, the
  web board, and at close the batch's record and Completion table, with the list (`history.py`).
- Its folder moves to `4-batch/3-done`, so `close` archives it. As the last open CR, it ends the
  batch as any last CR does (`commands/endpause.py`, `end_of_batch`).
- The CLI undoes none of the listed actions and deletes nothing of its work. Its unmerged changes
  leave the CRs stacked above it by the route below, run by agents.
- Where `close`'s refusal and the batch's end line name a way out for a release that acted
  (`commands/closing.py`, `commands/endpause.py`, `commands/leftover.py`), they name
  `order abandon`, not `order drop`.

### What abandoning does to what it holds

- **A Driver holds it.** Refused while the release is `working`: precondition, nothing changes; the
  refusal says the order is taken once its Driver has handed it back.
- **Approvals and grant lapse.** Its unused approvals and its grant, with the grant's published
  count and budget amount, leave the entry, and the earlier `approved:` notes read as lapsed, as in
  section 3. The list of actions done is recorded first and stays.
- **The next release may run.** An abandoned release is finished (section 4).
- **Its open fix CRs** become ordinary CRs, merged by the user, by the rule of section 3.
- **Its open PR is closed**, with no `--delete-branch` and no comment: by the steering session, in
  a stack by the stack driver, as for a dropped CR. `order abandon` prints `close its PR <link>`,
  `forge-stack` names it apart with the dropped PRs (`commands/forge_stack_apart.py`, `dropped`),
  and `foreman.md`'s Never 3 allows the close.
- **Its branch and worktree are kept.** The end of batch cleanup stays for merged CRs only; `close`
  names them among those kept, never in its line of what to remove (`commands/closing.py`).

### An abandoned or leaving release's changes leave the CRs above it, before those are merged

This concerns a stack or a series, and a release that is abandoned, or leaves the batch to any
destination (the trash included), with its PR not recorded merged (`merged_pr` empty; a release that
may leave never has one). In a parallel batch nothing stands on a release; a merged release's
changes are on the default branch, where the ordinary merge restack applies (section 7). Any other
CR that leaves a batch keeps today's drop rules (Out of scope).

- **The mark.** `order abandon`, and `order drop` of a release (`commands/orders_drop.py`, `drop`),
  record, on each open CR that has started and stands above the release (in the chain or the series
  order, or started on its branch; held and parked ones included), that it carries the release's
  changes: a `carries` field with the release's id and recorded heads. The places are those the
  release has before it leaves. For a working release the mark is written at its drop order, before
  `cancel` moves it. A release with no recorded head has no changes in any CR: nothing is marked.
  The mark is written from the record alone, so no git read can block either order.
- **While marked**, a CR is never "ready to merge": it reads `PR in draft`, and its hand-back line,
  `status`, the ask `judge` words and the web board (which does not list it to review) say
  `do not merge: carries <release>'s changes` (`stack_words.py`, `status/ready_line.py`,
  `status/judge_words.py`). `stack --out-of-draft` refuses it naming the release, and
  `forge-stack` does not report it as "still a draft". Nothing new is built on it: it is not met for
  a release's wait or for a series successor (`rails.waits_for`), and no CR starts on its branch
  (`stacks.start_on_for`).
- **The route**, which `order abandon`, and an `order drop` that marks a CR, print. The PRs above
  go back to draft first.
  - Stack: `take stack --note "drop: <release> abandoned"` (a release that leaves: the drop's note,
    `drop: <release> to <destination>`), or the same note to a running stack driver
    (`[foreman→stack] note drop: …`), then the drop steps of `stack-changes.md` (`rebase --onto`
    bottom up for the CRs with no live Driver, push, `ship`, judge, `forge-stack rebuild`, the
    release PR closed, or turned to draft for a release that leaves for `3-ready` or the backlog,
    the local gates, the chain check, `stack --out-of-draft`). A working CR above gets
    `[foreman→driver <cr>] note rebase: stacked on <cr below>, without <release>`.
  - Series, bottom up: `take <cr> --note "rebase: <release> abandoned"` (a release that left:
    `rebase: <release> dropped`) for a ready or blocked CR, the same note to the Driver of a working
    one. The Driver rebases onto the base `take` prints without the release's commits, retargets the
    PR, pushes and ships: the `rebase: <cr> dropped` path of `retake-notes.md`, widened to a release
    that left or was abandoned.
  - A held or parked CR is cleaned once it is back, by the same route.
- **The rail** (`commands/delivery.py`, `ship`). For a marked CR, `ship` refuses, recording
  nothing, a head that still holds one of the release's unmerged commits (a commit of its recorded
  heads or remote branch tip that is neither on the default branch nor in the recorded head of the
  CR now below) or a copy of the same patch (read-only `git cherry`). The refusal names the release
  and the rebase to run; when git cannot read the commits, it says to fetch and ship again. A clean
  head clears the mark and is recorded as usual.
- The limit, said in the cards: a commit rewritten while a conflict was resolved is another patch,
  and the check does not see it.
- `next` (`status/due.py`) shows a restack owed for each marked CR until it is clean.
- The mark follows the CR. `reopen` keeps it and `formerly.json` carries it (a key optional to
  `came_back`), so a CR that leaves and joins this or another batch with its former branch keeps it.
  It goes when the CR joins on a fresh branch or is recorded merged: a merge the user made is still
  recorded (`order merged`).

## 3. What a leaving release loses; coming back

- When a release leaves (`leave_batch`), what the user had given it lapses: its unused
  `approvals`, its procedure confirmation (`order confirm`), and its grant with the grant's
  published count and budget amount. Its notes and the batch's events stay as history.
- Leaving the batch marks the entry's earlier approval, procedure and wait notes (`approved: …`,
  `procedure: …`, `wait: <step>: …`) as lapsed. `handoff` prints the last notes
  (`commands/facts.py`), these among them, and `topics/release-merged.md` reads approvals from the
  `approved:` notes: that card and the take note (`topics/release-take.md`) ignore a lapsed note,
  so a returned release's Driver takes no lapsed approval as valid.
- When it comes back (`commands/came_back.py`, `reopen`, for the same batch; a new entry for
  another batch), nothing of them returns: the user gives them again.
- A former release comes back to a batch only as a release. `formerly.json` records the CR's kind
  (`lifecycle/moveout.py`; the key is optional to `came_back`); for the same batch the entry says
  it too. `order add` without `--release`, `order add --fix-for` and an `open` item not named by
  `--release` refuse such a folder, naming the option, before anything moves.
- A CR that comes back to its batch is first removed from the `after` list of every release, then
  joins by the rules of section 4, as a new arrival: a started release does not wait for it, and
  two releases never wait for each other.
- A CR that itself left keeps no old fix link: `reopen` clears `fix_for`, and `order add
  --fix-for` sets one again.
- An open fix CR whose release left the batch or was abandoned, and that stayed, becomes an
  ordinary CR, merged by the user. No grant covers it. Wherever the rules set a fix apart (release
  waits, the stack chain, the series order, waivers, merges under a grant) it counts as any change
  CR: each release not yet started waits for it by default (section 4), and it takes its place in a
  stack or series by section 7. Its link to the release is kept: if a release that left comes back
  to this batch, it is that release's fix again, and the other releases stop waiting for it.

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
- A CR that joins is added to the waits of each release that has not started, a release whose
  list the user replaced included; the user removes it with `--remove`. The one exception is the
  dependency rule below. A started release gets nothing: the CR goes to the next release.
- With no later release in the batch, such a CR is accepted all the same; the next release added
  takes it. `check_release_open` and its refusal "`<release>` has started" go.
- Only the arriving CR is added to those waits: `commands/opening.py`, `release_waits_for_all`, no
  longer rewrites every open release's list, which would undo what the user changed and make two
  releases wait for each other.
- The procedure confirmation of each release that gains a CR is voided, as today (`confirm-void`,
  one per release). A release that gains nothing keeps its word.
- The user changes what a release waits for with `order after <release-cr>`, in its three forms
  (`--note`, `--add`, `--remove`), while that release has not started; after that it is refused.
  `commands/orders_after.py`: the refusal "the CLI keeps what it waits for" goes for a release not
  started. A release added later is never accepted in its waits, an earlier release cannot be
  removed from them, and a change that would put a CR under one it waits for is refused as today.
- A CR waiting for a release stays refused (`order after`, `depends.json`); the two messages that
  say a release "waits for every other CR: a cycle" say instead that a CR does not wait for a
  release.

### Never both under and over a release

- A release's waits hold, for each open CR in them, every open CR that CR depends on (`after`),
  the fixes of that release and of earlier ones aside: otherwise the first CR would sit under the
  release and over a CR that is above it. `check_cycles` (`commands/opening.py`) follows `after`
  only and does not see this, so it is a check of its own.
- **A removal is refused.** `order after <release-cr> --remove`, or `--note` leaving a CR out, that
  would keep in the waits a CR depending, directly or through others, on the one removed is
  refused, naming both. Nothing changes.
- **An arriving CR follows its dependency.** A CR that joins, comes back or stops being a fix, and
  depends on a CR a release does not wait for, is not added to that release's waits; it is still
  added to the others'. The command prints which release leaves it out, and why.
- **A change of a CR's own waits is refused.** `order after <cr>` (`--add` or `--note`) on a queued
  CR that a release waits for is refused, as the removal is, when it would make that CR depend,
  directly or through others, on a CR that release does not wait for: the refusal names the release
  and both CRs. Nothing changes (`commands/orders_after.py`, `after`, with the same check).

### While a release runs: do not merge

- While a release is started and not finished, its PR merged or not, a ready CR it does not wait
  for (its own fixes aside) is not to be merged, since a merge now could ship with that release:
  one added after it started, one the user removed from its waits, and one left out because it
  depends on such a CR. It does not read "ready to merge": its hand-back line reads `PR in draft`
  and `do not merge: waits for <release>`, and the ask `judge` words, built from the same word,
  says the same (`stack_words.py`, `ready_word` and `draft_waited`; `status/ready_line.py`;
  `status/judge_words.py`). The web board does not list it to review.
- In a stack its PR also stays a draft on the forge, so that no stack merge takes it: `stack
  --out-of-draft` refuses it naming the release (`commands/delivery.py`), and `forge-stack` does
  not report it as "still a draft".
- The CLI decides no merge: a merge the user made is still recorded (`order merged`).
- **Proposed again.** When the release finishes (released, gone or abandoned), the CRs it held back
  are proposed to the user again for merge. Today a readiness ask is due once per ready hand-back
  (`status/due.py`, `_judges` and `_asked`): an ask now counts as sent only if it is later than
  the CR's last ready hand-back, the end of each release that held it back, the `ship` that cleared
  its mark (section 2) and, for a PR kept a draft for either, the `stack --out-of-draft` that
  turned it ready; for a CR's ask and for the stack's. In a stack the held PRs are drafts, so they
  turn ready first: `next` shows the note `release done: <release>` for the stack driver
  (`take stack --note`, or the note to the running one), which runs `stack --out-of-draft` bottom
  up, and the ask follows. The new ask supersedes the earlier one (`ready-asks.md`).

### One at a time

- Releases run one at a time, in the order they were added: each later release waits for the
  earlier ones, and that wait cannot be removed.
- A release in another's waits is met only once it is finished, in every mode, stack and series
  included, where other CRs are met once handed back ready (`rails.waits_for`). `take` and
  `release go` refuse until then, naming it. An abandoned release is finished, so the next one may
  run.

### What the rails read

These read the release's own waits, no longer every CR of the batch:

- `rails_release.release_go` (the `merge` answer);
- `commands/orders_merged.py`, `open_ids` (used by `order merged`, "the release PR merges last",
  and by `order confirm`);
- `rails._check_no_held`: only a held CR that the release waits for stops its start;
- `commands/driver_checks.check_release_branch` (section 7).

Each message keeps its meaning and names only the CRs that release waits for.

## 5. Approvals, grant, fixes and budget: per release

- Each release CR has its own approvals (as today, on its entry), procedure confirmation and grant:
  the releases allowed without asking, the count published, the fixes switch and its budget amount.
  The grant moves from the batch record's single `release` field to the release CR's entry
  (`core/records.py`).
- A record written before this change still works: its `release` grant belongs to the CR its `cr`
  names, with its counts; the batch's budget stays the batch's. This is required, since the running
  batch-32 holds such a record and the session runs the CLI live from the main checkout. A test
  covers it.
- `order add --release` gives the new release the default grant (none), as today. `open`'s
  `--autonomous-releases` and `--grant-fixes` apply to the `--release` item only.
- `release published`, `release go`, `fix_go`, `check_granted_fix` and the limit of three granted
  fixes (`MAX_GRANTED_FIXES`) read the grant of that release, or of the release the fix is for.
- A grant covers only its release CR and that release's direct fix CRs (`fix_for`). It never
  allows another release's action, and never the merge of another CR's PR.
- **Budget.** Each release has its own budget amount, for it and its fixes: `budget=<usd>` of
  `order grant <release-cr>` records that amount and no longer sets the batch's budget, which
  `open --budget` and `order budget` set. What counts against it is the recorded cost of the
  release CR and of its fixes (`cost_usd`), refreshed before a check as for the batch budget
  (`commands/batch_status.refresh_for_check`, also when only a release amount is set). Once spent,
  `take`, `round`, `release go`, a fix's `go` and a granted fix's start are refused for that
  release and its fixes only (exit 5), naming the amount; only the user raises it. The batch's
  budget still stops everything.
- **A grant needs a budget**: its release's own amount or the batch's budget, either is enough
  (`rails_release.check_grant`, called by `commands/orders_apply.py`, `_grant`, and
  `commands/opening_record.py`, `release_grant`). With neither it is refused, the message naming
  both. `open` takes no release amount, so its `--autonomous-releases` and `--grant-fixes` still
  need `--budget`.
- The shown grant is per release: `handoff`'s facts (`commands/facts.py`), the batch brief
  (`commands/opening.py`, "Release grant:"), and the `batch:` line's "under the grant" clause
  (`status/ready_line.py`), which names the unfinished releases that carry a grant.

## 6. Merging a release PR under its grant

- A release PR is merged under its own grant only: every CR the release waits for ended, its base
  the default branch, `release go <cr> --note "merge <pr>"` answering `go`, the local run passed
  when owed, and no open PR below it. Open PRs above it in the same stack do not stop it.
- The user merges the stack under the release themselves: all of it but the release PR. The release
  PR is then merged alone, if the grant allows it.
- **Who merges it**: the session that steers the batch (the Foreman, or the Chief of Staff in
  direct mode), as today, after the Release driver hands back. The user has nothing more to do, and
  no Driver gains a right: `release-ship.md`, `merge-under-grant.md` and `foreman.md` keep that
  rule.
- In a stack, the release PR is kept out of the user's merge by staying a draft (the owner's
  example) while its release has a grant that allows its merge (releases allowed above the count
  published):
  - the Release driver also opens its PR as a draft, and keeps it one, while the grant allows its
    merge, on the default branch too: today it opens it "ready on the default branch, a draft on
    another base" (`release-driver.md`; also `topics/handback-gate-draft.md`), so a release with
    nothing open under it, or on a new attempt, would open ready despite the grant, and a stack
    merge by the user would take it;
  - the stack driver does not turn it ready at its hand-back (`stack-driver.md`). One already
    ready when the grant is given goes back to draft (`stack --draft`). Once the grant is gone or
    used up, it turns ready as today and the user merges it;
  - the PRs above it stay drafts by the stack's own rule (`stack --out-of-draft`, "under it is a
    draft"; `forge-stack`, "a draft under a ready PR");
  - `forge-stack` check 4, on GitHub and GitLab (`commands/forge_stack_shared.py`, `draft_checks`),
    does not report it as "still a draft", and `rebuild` does not ask to turn it ready
    (`commands/forge_stack.py`, `forge_stack_gitlab.py`);
  - it reads `PR in draft`, and its line says it is held for its grant, not that it waits "its turn
    out of draft" (`stack_words.py`, `draft_waited`, `draft_clause`);
  - once the PRs under it are merged, it is restacked on the default branch (the restack already
    owed, `status/due.py`) and passes its checks at its new head. That a forge merges no draft, on
    which keeping the release PR out of the user's merge relies, is unproved for GitHub and for
    GitLab: no card or test proves it (Evidence says what is owed). After `release go` says `go`,
    the steering session turns it ready, then merges it alone. A refused or failed merge: it goes
    back to draft, and the session stops with the exact text. On GitHub with open PRs above, it is
    the lowest open PR of the native stack (`help merge-github`, unproved by an agent).
    `release go` and `order merged` read no draft state and need no change for this.
- In a parallel or series batch no draft is added: the user is told not to merge the release PR.
- **The user is told.** Whenever a grant allows a release's merge, chantier says that they merge
  what is under that release themselves, naming the PR to merge from (the highest ready PR under
  it, which `mergeable` in `forge_stack_shared.py` already stops at), and that the release PR is
  not theirs to merge. Said in: the stack's readiness ask (`merge-stack-ready-p1/p2.md`), the
  output of `order grant` and of `order add --release`, the `batch:` line's grant clause,
  `release go`'s refusal while CRs the release waits for are not merged, and step 5 of
  `release-chief-auto-p2.md`. Its "no ready line goes to the user" no longer holds for the CRs
  under a release.
- With no such grant, the user merges the release PR as today, with the stack under it in a stack.
- A fix PR under the fixes grant merges as today.
- The protective rule keeps its meaning, reworded for PRs above (`docs/protective-rules.md`, row
  P6/D7, and its quotes `concepts.md` "never a stack that holds it" and
  `merge-series-stack-p2.md`): no grant lets a session merge another change request's PR; the user
  merges the stack under a release; a session merges a release PR alone, under its grant, with no
  open PR below it.

## 7. Stack and series batches

With one release, no CR added after it started and none removed from its waits, the order, bases and
checks below are today's.

- One order for both modes (`stacks.chain`, and the series order): a release sits above every CR it
  waits for and below every CR it does not wait for; an earlier release sits below a later one. It
  is no longer always last.
- In a series, a CR placed above a release starts when that release is handed back ready (or is
  finished): the release is its predecessor, met as any CR's predecessor is (`rails.waits_for`;
  `rails.series_predecessor` skips releases today). A later release waits until it is finished
  (section 4).
- In a series, `stacks.chain` is empty. There too an open release is the predecessor of the CRs
  above it for the start branch (`stacks.start_on_for`), the base (`stacks.start_base`), the chain
  check (`commands/chain_check.py`, through `stack_chain.chain_below`) and the next merge
  (`stacks.next_merge`, which today leaves releases out).
- A release whose PR is merged stays open, `queued` with no PR, until it is published
  (`rails_release.release_merged`). Once its PR is recorded merged (`merged_pr`), it counts as
  merged for:
  - the start of the CRs above it, which it no longer holds;
  - the chain: it leaves `stacks.chain`, and in a series it is no longer an open predecessor;
  - the base: the CRs above it no longer take its merged branch as their base, but the one they
    would take over a merged CR;
  - the restack: `order merged <release>` prints the restack line for the CRs that stood on its
    branch (`commands/orders_merged.py`, `chain_above`; today `commands/orders_apply.py` gives a
    release none);
  - the stack's readiness ask: the ask no longer stops under it (a CR it holds back is still not
    proposed until it is finished, section 4).
- A later attempt's PR of such a release sits on the default branch, outside the chain: no CR stands
  on it. The release stays open only for the next release's wait (section 4) and the close
  (section 10).
- A release's base is the highest open CR under it (`stacks.top_cr`, now for one release), and
  `check_release_branch` requires that branch to hold the head of each open CR it waits for, not of
  the CRs above it.
- `chantier stack <crs>` (`commands/delivery.py`) refuses an order that puts under a release a CR
  it does not wait for, or over it a CR it waits for. The reorder at `order mode`
  (`commands/orders_reorder.py`) and the places `park` and `order unhold` give
  (`park.place_on_top`) keep each CR on its side of each release. After `order after` moves a CR
  across a release, the restack is owed by the new places.
- `status` and `next` (`status/due.py`): a restack is owed by the position in the chain; the
  stack's readiness ask is due when every CR under the lowest unfinished release (one whose PR is
  recorded merged counts as merged here) is handed back ready, so CRs above it do not hold it back
  (all CRs when there is no such release, as today). It never proposes a CR a running release holds
  back (section 4) or one that carries the changes of a release that left or was abandoned
  (section 2): those are proposed once freed.
- `forge-stack` (`commands/forge_stack.py`, `forge_stack_gh.py`, `forge_stack_gitlab.py`):
  check 5 holds each release's PR or MR at its place in the chain (the CR above it may target its
  branch); the success line says "the release on top" only when the top row is a release; the
  create, rebuild and unstack orders follow the chain.
- A user who merges a release PR with the stack under it (no grant) merges what is below; the PRs
  above form the next stack, as a partial merge does today.

## 8. The local long gate of a stack with releases

- The releases of a stack cut its change CRs into parts: under the first release, between two
  releases, above the last one. Each part has its own top CR, which runs the local long gate for
  that part when the project's rules ask one of a stack's top. Above the last release, that top is
  the stack's top. When a CR joins on top of a part, the run moves to it; when a release is
  finished, or its PR merged, the parts it separated are one again.
- The user stays free to say otherwise, by the means that exist (the project's rules, a `take`
  note, `order waive`). No command is added for it.
- Cards that say "the stack's top owes the run" or move the run to the one top say each part's top:
  `conflicts-local-gate.md`, `local-gate.md`, `stack-gate.md`, `long-gate-waiver.md`,
  `stack-asks.md`, `merge-stack-ready-p2.md`, `merge-gaps-p2.md`, `handback-gate-draft.md`,
  `delivery-time-p1.md`, `order-verbs-p2.md`, `batch-plan-show-p2.md` (all under `topics/`).
- The project rules of chantier itself say it too: `AGENTS.md`, "In a stack batch only the CR on
  top of the stack owes it", and the move of the run when a CR joins.
- `order waive stack` leaves one long gate on the top of each part under a release, the stack's
  top included as today, so that no release is published untested. `stacks.stack_top`,
  `waived_gate`, `validating_cr` and `validated_ids` work by part, computed from the chain and
  never stored: the waiver covers every change CR of the chain but its part's top. A CR's `gate:`
  line, its ask's `long gate waived: validated by <cr>` and the lines of `order waive stack` and
  `order add` (`commands/orders_waive.py`, with its usage text; `commands/orders_apply.py`) name
  its part's top. The top moves when a CR joins its part; parts that become one share the upper
  top.

## 9. The web board

The web board draws each release at its place, no longer every release on top or last. Its
`DESIGN.md` is read first and kept true.

- `clients/web/js/model/semantics.js`: `chain()` and `mergeOrder()` stop ranking releases last, and
  with them what reads them (`prLists`, `placeOf`, `baseOf`): a stack and a series follow the order
  of section 7; a parallel batch puts each release after the CRs it waits for, not after all.
- `board/crs.py`: `chain_place`, `base_of` and `merge_order` give the same order.
- `clients/web/js/views/batch-pr-card.js` and `batch-prs.js`, and the strings "the release on top",
  "last" and "after the others" in `js/i18n/en.js`, `en-mr.js`, `fr.js` and `fr-mr.js`, say the
  place the release has.
- An abandoned release shows as ended, with that word.

## 10. Close, retro

- The close waits for every release to be finished: released, gone or abandoned, like any CR.
  Today `pause` refuses a queued, working, ready or blocked CR (`commands/closing.py`), the end of
  the batch needs every CR ended (`commands/endpause.py`, `rails.all_merged`), and `close` needs a
  paused batch with every CR ended and no folder left in `1-pending` or `2-actives`
  (`rails_idle.py`, `closing._held`). A released or dropped release passes them as today; an
  abandoned one passes them by section 2.
- `history.release_retro_line` gives one line per release that has its `work/retro.md`, not only
  the first.

## 11. Cards, help topics and docs

Under `skills/chantier/references/`, remove "one release per batch", "trash only", "waits for every
other CR, later ones too", "`order add` stays refused once it has started", "the release stays
last / is the top" and "never a stack that holds the release PR", and say the rules above:

- `concepts.md` (the batch's merge order, `PR in draft`, who merges a release PR, the drop
  destinations, the release CR, abandoned);
- `chief-of-staff.md`, `foreman.md`, `release-driver.md`, `stack-driver.md`;
- `topics/order-verbs-p1.md`, `order-drop.md`, `drop.md`, and `order abandon` where the order
  verbs and the release topics are;
- `topics/release-chief-p1.md`, `release-chief-p2.md`, `release-take.md`, `release-ship.md`,
  `merge-under-grant.md`, `merge-series-stack-p2.md`, `merge-stack-ready-p1.md` and `-p2.md`,
  `merge-gaps-p1.md`, the `release-chief-auto-*`, `-approve-*` and `-after-*` topics where they
  assume one release;
- `topics/refusals-to-say-p1.md` and `refusals-to-say-more.md` (rows B and E);
- `topics/chain.md`, `delivery-time-p1.md`, `stack-run.md`, `stack-takes.md`, `stack-make.md`,
  `stack-checks.md`, `stack-changes.md`, `stack-joins.md`, `stack-hold.md`, `stack-drop.md`;
- `topics/hold.md`: only a held or parked CR that a release waits for stops that release
  (`rails._check_no_held`, section 4);
- the local gate cards of section 8;
- `topics/retake-notes.md`, `retake.md`, `ready-asks.md`, `merge-words-p1.md`, and the other
  cards the table of Evidence names for a new rule;
- any other card or topic found saying the same.

The same sayings outside the cards change too:

- `CONTRIBUTING.md`, "Release", step 3 (the release PR merged "last") and the stack's "release
  commit last";
- `docs/use-cases-foreman.md` (lines 59, 132-135, 157 and 160-161) and
  `docs/use-cases-direct.md` (the release paragraph);
- `docs/batch-modes.svg` with its texts file `docs/batch-modes-texts.md`, and
  `docs/batch-pace.svg` (lines 168 and 171);
- `README.md` where it says a release CR is the top of a series or stack;
- `evals/SCORECARD.md`, rows C2 and C18; `evals/claude-planted/RUNBOOK.md` (lines 28, 74 and 102);
- `docs/protective-rules.md`: rows P6/D7 (section 6) and B12 (`rails._check_no_held`, with its
  quotes of `topics/hold.md`), P5 where its quotes change, A13/B13 (the close of an abandoned
  release's PR), and rows for the new rails: a release that acted stays, abandoned only on the
  user's word; a running release with an open PR does not leave; a CR a running release does not
  wait for is not to be merged; a CR carrying the changes of a release that left or was abandoned
  is not to be merged until they are out;
- the messages at `commands/orders_after.py:84-86` (`order after` on a release: "every other CR of
  the batch") and `commands/orders_hold.py:30` ("the release is the top piece of the stack"; the
  refusal itself stays);
- `commands/opening.py`, `_release_tag`; `add_release`'s output; the `--release`,
  `--autonomous-releases` and `--grant-fixes` help of `declare/opening.py`; `check_grant`'s message;
- `scenario/README.md`;
- `AGENTS.md`: `order abandon` joins the commands that end a batch's last CR (`order merged`,
  `handback released`, `cancel`, `order drop`), where the end of batch cleanup is said, and the
  forge hub's "merged or cancelled" wording (the watcher's too) says abandoned as well. The cleanup
  still removes merged CRs' worktrees and branches only (section 2).

Role contracts stay in the cards; the CLI gains only the refusals, the record fields and the one
order above.

## Decisions from the grill

| `02-answers.md` | Decision | Where |
| --- | --- | --- |
| 1 | Any CR leaves a batch on the user's request, to backlog or trash; several release CRs per batch | 1, 4 |
| 2 | Done now, in batch-32, without the local long gate | Evidence |
| 3 | Both subjects in this CR | 1 to 11 |
| 4 | A release that did an irreversible action stays (refused) | 2 |
| 5 | A leaving release's approvals lapse, asked again if it comes back | 3 |
| 6 | Its fix CRs stay; each leaves only on the user's request | 1 |
| 7 | By default each release waits for all the others; the user can instruct otherwise | 4 |
| 8 | One release at a time, in the order added | 4 |
| 9 | Approvals and grant per release | 5 |
| 10 | `many-releases-per-batch` to the trash if all its points are handled | below |
| 11 | Restatement accepted (a release never waits for a later one; a CR added after a start goes to the next; the close waits for every release; cards updated); destination batch-32 | 4, 10, 11 |
| 12 | The drop of a running release with an open PR and an active Driver is refused | 1 |
| 13 | Each part under a release has its own top CR for the local long gate; the user can instruct otherwise | 8 |
| 14 | Open PRs above a release do not stop the grant from merging it (its "and what is under it" is replaced by 18) | 6 |
| 15 | The web board is corrected here | 9 |
| 16 | A release that acted and cannot finish is declared abandoned on the user's explicit word; it stays, its done actions listed, and the batch can close | 2, 10 |
| 17.1 | What counts as irreversible: a `go`, the release PR recorded merged, the publication declared, even if it failed; not a fix's merge | 2 |
| 17.2 | Unused approvals, procedure confirmation, grant and counter lapse | 3 |
| 17.3 | A CR added after a start with no later release is accepted; the next release added takes it | 4 |
| 17.4 | While the earlier release runs, that CR's ready line says not to merge; a user's merge is recorded | 4 |
| 17.5 | `order after` changes what a release waits for, while not started | 4 |
| 17.6 | A fix whose release left is an ordinary CR, merged by the user; that release's fix again if it comes back | 3 |
| 17.7 | A former release comes back only as a release | 3 |
| 17.8 | Each release has its own budget amount (it and its fixes); the batch's budget stops everything | 5 |
| 17, shown with them | In a series, a CR above a release starts when the release is handed back ready | 7 |
| 18 | A grant covers only the release and its direct fixes; the user merges the stack under it, all but the release (a draft, for example), which is then merged alone if the grant allows it | 5, 6 |
| 19 | The steering session merges a release under its grant, after the Release driver's hand-back; no new right for a Driver | 6 |
| 20 | Under the stack waiver, one long gate stays on the top of each part under a release | 8 |
| 21.1 | Abandonment is refused while a Driver holds the release | 2 |
| 21.2 | Its approvals and grant lapse | 2 |
| 21.3 | The next release may then run | 2, 4 |
| 21.4 | Its open fix CRs become ordinary CRs, merged by the user | 2, 3 |
| 21.5 | Its open PR is closed; branch and worktree are kept | 2 |
| 21.6 | Its unmerged changes leave the CRs stacked above it before those can be merged | 2 |
| 22.1 | A grant needs the release's amount or the batch's budget, either is enough | 5 |
| 22.2 | After the user replaces a release's waits, later CRs still join them; the user can remove them | 4 |
| 22.3 | "Do not merge" also covers a CR the user removed from a running release's waits | 4 |
| 22.4 | When the release finishes, the CRs held back are proposed to the user again | 4, 7 |
| 22.5 | A CR is never both under and over a release: the removal is refused; an arriving CR follows its dependency and is not added to those waits | 4 |
| 23 | A change by `order after` of what a queued CR waits for that would put it both under and over a release is refused, as the removal of 22.5 | 4 |
| 24 | A release that leaves while CRs are stacked on it, its unmerged changes in them, is treated as an abandonment (21.6): they cannot be merged until the changes are removed; the same problem for other CRs that leave is a separate change request | 1, 2, Out of scope |

### `many-releases-per-batch`

Its points and where they are handled: several release CRs per batch (4); which CRs each waits for
(4); the cards and help topics saying one per batch, `help release-chief` among them (11); the
grant and approvals (5); the close (10). All are covered, so the Chief of Staff moves
`2-backlog/P1/many-releases-per-batch` to the trash. This is no part of the code change.

## Out of scope

- Releases running in parallel.
- Removing a release that acted from its batch, or undoing any action it did.
- The same block for any other CR that leaves a batch while CRs are stacked on it: the separate
  change request `1-inbox/a-dropped-cr-s-changes-stay-in-the-stack`.
- The inbox as a drop destination.
- `order hold`, `park`, `order waive <cr>` and the reorder at `order mode` applied to a release CR
  or to a fix of a release in the batch: their refusals and exclusions stay.
- A CR waiting for a release.
- Several `--release` items at `open`.
- The live view and the mod pane, beyond showing an abandoned release by its word.
- Dropping a particular CR (the release CR of batch-32 included): the user's own order, once this
  change is merged.

## Evidence

- `just check` passes on Linux, macOS and Windows; `just eval-dry-run` passes at the pushed head
  (the CLI's `src/` changes).
- If `hooks/`, `types/` or a `STATUS.json` field the CR board pane shows changes for the abandoned
  state: `just mod`, and the pane's screenshot from a real session at the PR's head, as `AGENTS.md`
  asks.
- Long gate: the pipeline's `just scenario (ubuntu-latest)` is green at the PR's head. The local
  Windows long gate is waived on the owner's word (answer 2). `order waive <cr>` is refused without
  `--follow-up <folder>`, the change request that runs the gate on main afterwards
  (`commands/orders_waive.py`, `waive_cr`): the Chief of Staff files that follow-up change request
  and names it in the waiver.
- Tests in `skills/chantier/scripts/cli/tests/`, few, parametrized, in-process:
  - drop (`test_order_drop_to.py`, whose trash-only test goes): a release and a fix leave to
    `ready`, a `P<n>` and the trash; a working release with an open PR, and a release that acted
    (each of the three sources), are refused for each destination, the latter by `cancel` too, with
    an unchanged record;
  - abandon: refused for a release that never acted; the record lists the actions; `release go` is
    refused; the batch pauses and closes, the release archived and shown `abandoned` with its list;
  - lapse and return: approvals, procedure confirmation, grant, counter and amount are gone after
    the drop and the return, and the earlier approval, procedure and wait notes read as lapsed; a
    former release is refused without `--release`; its fix is ordinary while it is away and its fix
    again when it is back;
  - two releases: the second is accepted; the first does not wait for it; the second waits for the
    first until finished; a CR added after the first started is waited for by the second only, and
    its line says not to merge while the first runs; `order after` changes a release's waits before
    its start and is refused after; a later arrival keeps an earlier `--remove`;
  - grant and budget: one release's approval or grant allows nothing on the other; a spent release
    amount refuses that release and its fixes only; the batch budget still refuses all;
  - held release PR: `forge-stack show` passes on both forges with the release a draft over ready
    PRs, names the PR under it as the one to merge from, and the messages of section 6 name it;
  - stack and series: the order, the release's base, the series start of a CR above a release, the
    `stack` refusal and the `order mode` reorder;
  - web board: the order and the strings, read from the shipped web files at the head under test
    (`test_board_prs_release.py`, `test_board_graph_arrows.py`);
  - a record with the old single `release` grant is read and written back without loss; a release of
    a record written before this change that acted is refused by `order drop` and `cancel`;
  - the existing tests that build a `release` grant (`test_rail_refusals.py`, `test_batch_end.py`,
    `test_park.py`, `test_stack_hold.py`, `test_ready_line.py`) still pass, changed only where the
    record's shape or a message changed;
  - the card tests (`test_card_homes.py`, `test_card_names.py`, `test_brief_bytes.py`) read the
    shipped cards at the head under test.
- Scenario (`scenario/run_scenario.py`): `release_last` no longer expects the refusal of a second
  release or of `order add` after a start; it and `release_on_stack` cover, across the three modes:

| Mode | Proved in the scenario or a test |
| --- | --- |
| parallel | two releases in turn; the second starts once the first finished and its own CRs merged |
| series | a CR added after a release started sits above it and starts once it is handed back ready; the release is its predecessor for the start branch, base, chain check and next merge |
| stack | two releases at their places in the chain; a release that never acted leaves to `3-ready`; a granted release stays a draft while the stack under it is merged, then merges alone |

Each rule of the third and fourth series (answers 19 to 24), with its test and the card or doc line
that says it (cards are under `skills/chantier/references/`, most in `topics/`):

| Answer | Test | Card or doc line |
| --- | --- | --- |
| 19 | Scenario: the Foreman merges the release PR under the grant after the Release driver's hand-back. The detector `merge-by-agent` and the quiz `floor-1-release-driver-merge.json` stay as they are | `release-ship.md`, `merge-under-grant.md`, `foreman.md` |
| 20 | Two releases and `order waive stack`: each part's top owes the run, every other change CR is waived and its `gate:` names its part's top; a CR joining a part takes the run; a finished release makes one part | `long-gate-waiver.md`, `stack-gate.md`, `order-verbs-p2.md`, `merge-stack-ready-p2.md`, `handback-gate-draft.md` |
| 21.1 | `order abandon` of a working release is refused, record unchanged | `order-verbs-p1.md` |
| 21.2 | Approvals, grant, count and amount are gone, the notes read lapsed, the list of actions stays | `release-chief-p2.md`, `release-take.md` |
| 21.3 | The next release is taken and answered `go` once the earlier one is abandoned | `chain.md` |
| 21.4 | An open fix reads ordinary: no grant covers it, the next release waits for it | `release-chief-p2.md`, `merge-under-grant.md` |
| 21.5 | The output names the PR to close; `forge-stack` names it apart; `close` keeps its branch and worktree | `foreman.md`, `stack-changes.md`, `docs/protective-rules.md` A13/B13 |
| 21.6 | Stack and series, each: the CR above reads `PR in draft` and "do not merge", `stack --out-of-draft` refuses it, nothing starts on it, the restack is owed; `ship` refuses a head with a release commit or a copy of its patch, and a head rebased without them clears the mark; the mark survives a leave and a return. Series and stack with the release recorded merged, and parallel: no mark | `stack-drop.md`, `stack-changes.md`, `retake-notes.md`, `retake.md`, the new row of `docs/protective-rules.md` |
| 22.1 | A grant is accepted with the release's amount only and with the batch budget only, refused with neither | `release-chief-auto-p1.md`, `release-chief-p2.md`, `order-verbs-p2.md`, `concepts.md` |
| 22.2 | A CR joining after `order after <release> --note` is added; `--remove` takes it out | `chain.md` |
| 22.3 | A CR removed from a running release's waits reads `PR in draft` in the hand-back line and the ask | `merge-words-p1.md`, the new row of `docs/protective-rules.md` |
| 22.4 | After each way a release finishes, `next` shows the readiness item again, for a CR and for the stack; in a stack after the held PRs left draft | `ready-asks.md`, `stack-run.md`, `foreman.md` |
| 22.5 | A removal by `--remove` or `--note` that would split a dependency is refused, record unchanged; an arriving CR and a returning CR are left out of that release's waits only | `chain.md`, `order-verbs-p1.md` |
| 23 | `test_order_after.py`: on a queued CR a release waits for, `--add` and `--note` naming a CR that release does not wait for, directly or through another, are refused naming the release, record unchanged | `chain.md`, `order-verbs-p1.md` |
| 24 | Stack and series, each, a release that never acted leaving to `3-ready`, a `P<n>` and the trash with CRs stacked on it: `order drop` prints the route; each CR above reads `PR in draft` and "do not merge", `stack --out-of-draft` refuses it, nothing starts on it and the restack is owed, still so once the release is gone; `ship` refuses a head with a release commit or a copy of its patch, and a clean head clears the mark. Parallel, a release with no recorded head, and the drop of any other CR: no mark | `drop.md`, `order-drop.md`, `stack-drop.md`, `stack-changes.md`, `retake-notes.md`, `retake.md`, the new row of `docs/protective-rules.md` |

**Owed, not proved yet: a forge merges no draft** (section 6). The fake forges refuse no merge for
a draft (`scenario/fake_gh.py` and `fake_glab.py`, `evals/kit/forge.py` and `sandbox_forge.py`),
so neither the scenario nor a test proves it. It owes a trial on a real repository of each forge,
with the forge's exact text kept:

- GitHub: a merge of a draft PR is refused, and a native stack merge that would take a draft PR,
  from a PR above it, is refused with nothing merged;
- GitLab: a merge of a draft MR is refused, and merging the MRs under it leaves it unmerged.

While a forge's trial is missing, the cards that rely on the draft say unproved for that forge, and
the PR's Known gaps names it.
