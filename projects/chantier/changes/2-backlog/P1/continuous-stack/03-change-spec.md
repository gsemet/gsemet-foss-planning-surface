# Choose how a stack is delivered: continuous-stack or final

## Goal

The user chooses, for a stack batch, when they are asked to merge:

- `continuous-stack` (the default): the user is asked to merge the bottom part of the stack as soon
  as it is mergeable (say 3 PRs of 7, or a first PR alone), and the batch goes on with the rest. For
  the day.
- `final`: the user is asked once, when everything they have to merge is ready. For a night, for
  instance.

The user says which one, at the go or during the batch ("passe en continu"). The Chief of Staff
records it and `status` shows it.

Why: in batch-33 the user had ordered one whole stack and was asked for partial stacks four times
first (A-22 to A-25). In the other direction, inbox `ready-crs-sit-in-draft-with-no-ask-parti`
reports ready CRs left with no ask until the Chief of Staff pushed.

Guiding rule from the user: "il faut guider l agent pas trop le contraindre". The CLI says what is
due and what is held, and why. This change adds no refusal.

## Decisions (grill of 2026-12-08)

1. continuous-stack-Q1, "Continu": `continuous-stack` is the default of a stack batch. The single
   final ask is chosen by word.
2. continuous-stack-Q2, "En le disant": the user says it at the go or during the batch, the Chief of
   Staff records it, `status` shows it. No `chantier.yaml` setting (no key in the configuration,
   none on the board's Configuration page).
3. The names are `continuous-stack` and `final`.
4. Releases in `final`, "Une seule fois": one ask when everything the user has to merge is ready;
   one per part only when CRs above a release cannot start without that merge.
5. A CR that cannot become ready in `final`, "Demander ce qui est prêt": once no CR is working and
   none can start, one ask for what is mergeable, naming what is left out and why.
6. `continuous-stack`, one ready CR before the first stack, "Tout de suite": asked as a one-PR stack
   ask once it is based on the default branch.
7. `final`, PRs above a release not yet mergeable, "Pas de 2e demande": the single ask names them as
   to merge after the release is published; the next report says when they can be merged.

## What changes

Paths under `skills/chantier/` unless said otherwise; code is under `scripts/cli/src/chantier/`.

### The record and the commands

- `core/records.py`, `BatchRecord`: a new field, `delivery`. Absent reads as `continuous-stack`, so
  an existing batch record needs no migration. A new batch starts with it absent: nothing carries
  over from the batch before.
- `declare/opening.py`, `commands/opening.py`, `commands/opening_record.py`: `open --delivery
  continuous-stack|final`, for a word given at or before the go.
- `declare/orders.py`, `commands/orders_apply.py`: `order delivery --note continuous-stack|final`,
  either direction, at any time before the batch closes. It is an order like `order mode`: applied
  at once, printed as the line to send the Foreman, logged as an event (new and previous value).
  Setting the value already in force, or any other word, is answered as `order mode` answers it,
  naming the two words.
- The printed line says what changes now:
  - to `final`: no further partial ask; the one ask comes when the stack is complete, or when
    nothing more can move; PRs already asked stay mergeable and a merge the user makes is recorded
    as any merge.
  - to `continuous-stack`: when a part is mergeable and not asked yet, it names its top PR, and
    `next` lists the ask as due at once.
- The delivery only matters for a stack. On a parallel or series batch it is recorded, the line says
  it applies once the batch is a stack, and nothing else changes. `order mode` keeps it.

### What both deliveries keep

The delivery changes only when the user is asked to merge. The stack is made, rebuilt and restacked
as today, PRs leave draft as today, and the stack driver runs and hands back as today. A merge the
user makes at any moment is recorded as any merge, never questioned. Blocked hand-backs, questions,
approvals, release approvals, a grant's own merges, the ask of a CR outside the stack (a release's
fix, a held CR) and an ask recorded with `--outside-stack` on the user's word are not affected. The
`deliver by <time>` order note keeps overriding: at that time the stack is asked as it stands, in
`final` too.

### `final`: when the ask is due

One predicate, in `stack_upkeep.py`, read from the record only and used by `next`, `status`, `judge`
and `asks`. The stack's ask is due in `final` when no stack driver is recorded, no `take stack` is
due (`stacks.stack_due`), and one of these holds:

- **Complete**: every CR of the stack's chain (`stacks.chain`) has handed back `ready`, a release
  included. A release PR that its grant lets the steering session merge counts as ready; it is not
  in what the user merges.
- **Nothing more can move**: no CR of the batch is working and none can start. "Can start" means:
  a queued CR that `take` would accept (`status/words.next_to_start`; none once the budget is
  spent), or a blocked CR that comes back with nobody's word (a `waits:` reason or an open pipeline
  wait, an `unheld:` CR to take back, a parked CR whose wait is cleared). A CR blocked on an answer,
  an approval or a merge, waiting on a cancelled or blocked CR, held or parked cannot. A free slot
  is not required: a full batch has working CRs anyway.

When the ask comes needs no release rule of its own (decision 4). While the release or the CRs above
it can still move, the stack is not complete and nothing is asked, so everything the user has to
merge goes in one ask. When what is above a release cannot start without the user's merge (a later
release waits for the earlier one to be finished; a CR is blocked on that merge), nothing more can
move, so the part that is ready is asked, and the next ask comes the same way for the next part.
What that ask says about ready PRs held above a release is in "PRs above a release" below.

While neither holds:

- `next --epoch` (`status/due.py`, both `_stack_pieces`' item and `_grown`'s) lists no stack ask,
  and the `due N` of the `state:` line does not count one.
- `judge <cr>` (`commands/judge.py`, `status/judge_words.py`) of a CR of the chain prints `no ask:`
  saying the delivery is `final`, which CRs are still to come, and the way out on the user's word
  (`order delivery --note continuous-stack`). This covers the lone `ready-to-merge` ask that a stack
  batch allows today before its first stack: in `final` it is held too. `judge --record` records
  nothing in that case, as for any CR with no ask.
- `asks` (`rails_release.record_ask`) of a `stack-ready-to-merge`, or of a `ready-to-merge` of a
  chain CR, is recorded, not refused, and prints one more line: the delivery is `final`, the stack
  is not complete (to come: the CRs), send it only on the user's word or a `deliver by` time. The
  existing stack guard (`check_shape`) is unchanged.

Once one holds:

- `next` lists the one stack ask as due while the mergeable part holds a CR that no stack ask sent
  since that CR's last ready hand-back has named. This replaces, in `final`, both of today's stack
  items: the end of a release that held a PR back (`status/release_due.freed_since`) does not by
  itself make an ask due again. A partial ask sent earlier (before a switch to `final`) does not
  silence it unless it already named all of that part. With no stack standing and one CR mergeable,
  it is the one-PR ask described below. With nothing mergeable, no ask is due and `status` says why.
- When the stack is not complete (decision 5), the `due:` line, `judge` and `status` name each CR
  left out with why, from the record: its blocked reason, what it waits for, held, parked, budget
  spent. Held and parked CRs, outside the chain, are named too. The ask the Foreman records carries
  them as `left out: <cr> <why>; …`, and the Chief of Staff tells the user.
- A CR that moves again afterwards (an answer, a take-back) and later adds to the mergeable part
  makes a new ask due under the same predicate.

### `final`: PRs above a release (decision 7)

- Which PRs: the CRs of the chain that have handed back `ready`, are not in the mergeable part, and
  wait only for a release to be published: a running release does not wait for them
  (`core/releases.holding`), or they stand above a release whose PR is in this ask, is already
  merged, or is held for its grant. A CR held back for another reason (carried changes, held,
  parked, or a release that has not handed back its PR) is not one: it is named as left out, with
  why.
- The ask names them apart from what can be merged now:
  `after <release> is published: <cr>=<link> …`, each CR's gaps after its link, and the local-gate
  clause of that part's top when the project's rules ask one. The `due:` line, `judge` and `status`
  list the same CRs under the same words, from the same predicate, so the Foreman copies them.
- Written as `<cr>=<link>` pairs, they count as named (`stack_upkeep.grown` already reads pairs).
  So when the release is published and the stack driver turns those PRs out of draft (the `release
  done:` item of `next` stays), no second ask is due, in `next`, in `judge` or on the stack driver's
  hand-back.
- The next report says it: once they read `ready to merge`, `status`'s `stack:` line gives
  `merge <cr> <pr>` again (see "What `status` shows"), and the Chief of Staff says in one line of its
  next report that they can be merged now, after the same checks as for a stack ask
  (`forge-stack show`, the local run where the rules ask one). It is a report line, not a question.
- When the user has nothing to merge before the publication (every ready CR of theirs sits above a
  release its grant merges), nothing is mergeable and no ask is due yet; the ask that comes once the
  PRs are mergeable is then the first and only one.

### `continuous-stack`: the part is asked as soon as it is mergeable

Today's growth rule stays (`stack_upkeep.grown`: the mergeable part holds a CR the last stack ask
did not name), releases included. Added:

- **One ready CR before the first stack** (decision 6): no stack standing, no stack driver recorded,
  no `take stack` due, and exactly one CR of the chain reads `ready to merge` (so its PR is based on
  the default branch and out of draft), wherever it stands in the record's order (`mergeable`'s
  bottom-up prefix does not apply before a stack exists). It is due at once:
  - while other CRs of the chain have PRs (drafts), as a one-PR stack ask:
    `asks "stack-ready-to-merge <cr> <pr>"`, which the CLI already accepts, with its gaps and any
    local-gate clause as any stack ask;
  - while it is the only CR of the chain with a PR, as today's lone `ready-to-merge` ask, which
    `judge` words. Only the missing `due:` line is added.
- `judge <cr>` of that CR, in the first case, still prints `no ask:` and records nothing, but names
  the one-PR command above instead of `forge-stack show` (there is no stack on the forge to read).
- The CR counts as named, and stops being due, once an ask names it: a `<cr>=<link>` pair, the short
  form `stack-ready-to-merge <cr> <pr>` (today `grown` reads pairs only), or its own
  `ready-to-merge`.
- `status` (`stack_upkeep.status_lines`) flags a mergeable CR with no ask: one line naming the top
  of the part not asked yet and the command. The same predicate as the `due:` line, so the two never
  disagree.
- The word `alone asks: refused` in the shape line (`stack_shape.shape_line`) reads as where the ask
  goes instead (`alone asks: through the stack's ask`); the cards that quote it follow.

After the user merges that first PR, the others are rebased by today's rules for a merge before the
first stack.

### What `status` shows

- A stack batch, `status` (with and without `--refresh`): one line with the delivery.
  - `stack delivery: continuous-stack (asked as the mergeable part grows)`
  - `stack delivery: final (one ask when the stack is complete; <k> of <n> ready; to come: <crs>)`
  - `stack delivery: final (nothing more can move; <k> of <n> ready; left out: <cr> <why>; …)`
- The existing `stack: <k> of <n> PRs mergeable: merge …` line stays in `continuous-stack`. In
  `final`, it states the mergeable part without "merge <cr> <pr>" only while the ask is not due and
  the part holds a CR that no stack ask has named. Once an ask has named the whole part (the PRs
  above a release included, after the publication) or the ask is due, it says "merge <cr> <pr>".
  While PRs named for after a publication are not mergeable yet, `status` adds
  `stack: after <release> is published: <cr> …`.
- The shape line of `status --refresh` and `brief foreman` names the delivery.
- The batch's `STATUS.md` and `STATUS.json` (`status/views.py`, `status/markdown.py`) carry it for a
  stack ("a stack of PRs, delivered final"). The CR board pane draws nothing new.
- A parallel or series batch shows no delivery line.

### Cards and docs

Keep what every steering session reads short: the `final` rules go in one new topic, named by the
CLI's lines when the delivery is `final`, so a `continuous-stack` batch does not read them.

- New `references/topics/stack-final.md` (entry in `references/topics.json`, roles `foreman`,
  `chief-of-staff`): no partial ask and no lone ask until the stack is complete or nothing more can
  move; take back what you can before calling it stopped; the `left out:` clause, told to the user
  with the reason; releases (one ask; one per part only when what is above cannot start); the
  `after <release> is published:` clause, how the Chief of Staff tells it (not to merge yet, no
  second ask) and the report line once those PRs are mergeable, with its checks; an unread partial
  ask from before the switch is not relayed as mergeable now; `deliver by` still applies; reports
  keep the `partial stack mergeable below <sha7>` note as information, not as an invitation to
  merge, except for PRs already named in the ask.
- `topics/stack-asks.md`: the partial asks are those of `continuous-stack`; the one-PR ask before
  the first stack; one pointer to `stack-final`.
- `topics/stack.md`: a ready CR on the default branch behind drafts no longer waits for a second
  ready CR in `continuous-stack`. `topics/stack-outside.md`: the "waits" bullet says the same.
- `topics/merge-stack-ready.md`: a one-PR ask before any stack is checked on the PR itself (base the
  default branch, out of draft, checks), not by `forge-stack show`. A stack ask carrying `after
  <release> is published:` is told as such: those PRs are not in what to merge now; one pointer to
  `stack-final`.
- `topics/stack-checks.md`, `topics/merge-series-stack.md`: the sentences that say a CR or a part is
  asked at once say so for `continuous-stack`, and follow the new `alone asks` word.
- `topics/order-verbs.md`: `order delivery --note continuous-stack|final`.
- `topics/batch-plan-show.md`, `topics/batch-plan-mode.md`: for a stack, the plan says the delivery
  in one line (`continuous-stack` unless the user said otherwise) and how to change it; no extra
  question. A word the user gave earlier counts. The Chief of Staff's card maps the user's own
  words, in their language ("passe en continu", "une seule fois à la fin"), to the command.
- `topics/status-notes-more.md`: the stack line of a report names the delivery; in `final`, the one
  line that says PRs named for after a publication can now be merged.
- `docs/use-cases-foreman.md` (the stack batch): one short paragraph on the two deliveries.
- The size figures of the topics changed or added, in `scripts/cli/tests/test_help_topics.py`.

## Out of scope

- A `chantier.yaml` key, a Configuration page field, or any default other than `continuous-stack`.
- Delivery for parallel or series batches.
- How the stack is built, ordered, restacked or taken out of draft; the rules by which a release
  holds the CRs above it; when the local gate runs; the "final order" take (`take stack --note
  "final order"`), which keeps its name and is not the `final` delivery.
- Re-asking after a CR of an already asked complete stack is taken back: as today.
- The web board and `chantier live` showing the delivery; the CR board pane.
- Any new refusal, and any merge by chantier.

## Evidence

- Tests in `scripts/cli/tests/`, parametrized, on a prepared state, beside
  `test_next_stack_upkeep.py`, `test_stack_shape.py` and the order tests:
  - no `delivery` in the record reads `continuous-stack`, and today's cases of `due` keep their
    output;
  - `final`, a CR still working or able to start: no `due:` item for the stack, `judge` prints
    `no ask:` (a lone ready CR included), `asks` records and prints the extra line;
  - `final`, stack complete, with an earlier partial ask recorded: the complete ask is due; after an
    ask naming every mergeable CR, it is not;
  - `final`, nothing more can move (a CR blocked on a question; one waiting on a cancelled CR; a
    spent budget): the ask is due and names each CR left out with why; with a `waits:` blocked CR it
    is not due;
  - `final` with a release: no ask while the release can still start; with CRs above it that can
    only start once it is finished, the part under it is due;
  - `final`, ready CRs above a running release: the `due:` line and `status` list them as `after
    <release> is published:`; after an ask that names them, the release ends and their PRs turn out
    of draft: no stack ask is due and `status` says `merge <cr> <pr>`; a CR taken back and handed
    back again after that ask makes one due; a CR above a release with no PR handed back is listed as
    left out instead;
  - `continuous-stack`, one ready CR behind drafts: `next` and `status` give the one-PR command,
    `judge` names it, and neither lists it once asked; the only CR with a PR: the lone ask is listed;
    one ready CR still based on another branch: nothing;
  - `open --delivery`, `order delivery` both ways, a wrong word, and `order mode` keeping the value;
  - the `status` delivery line and `STATUS.md` for each value, none for a parallel batch;
  - the card checks read `references/` at the head under test (topic resolves on every host, sizes).
- `just check` passes; `just eval-dry-run` (change under the CLI's `src/`); the long gate `scenario`
  as the project's rules say for a change to the CLI and the cards.
- In the PR body: the `status` output of one prepared stack batch in each delivery.

## Open questions

None.
