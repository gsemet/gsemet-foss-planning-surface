# Stack delivery 'final': one merge ask at the end, opt-in

## Goal

For a stack batch, the user chooses when they are asked to merge:

- `continuous-stack` (the default): asked as soon as a bottom part of the stack is mergeable. This
  is what chantier does once CR `continuous-stack` is in.
- `final` (this CR): asked once, when everything they have to merge is ready. For a night, for
  instance.

The user says which one, at the go or during the batch ("passe en continu"). The Chief of Staff
records it and `status` shows it.

Why: in batch-33 the user had ordered one whole stack and was asked for partial stacks four times
first (A-22 to A-25).

Guiding rule from the user: "il faut guider l agent pas trop le contraindre". The CLI says what is
due, what is held, and why. No new rail on an ask or a merge.

## Depends on CR `continuous-stack`

This CR is the second half of one specification, cut in two. It is built on top of CR
`continuous-stack` (CR-596 in batch-34; `depends.json` once both are in the batch) and takes as
already there:

- the one-PR ask for a single ready CR before the first stack, and the lone `ready-to-merge` item, in
  `next`, `judge` and `status`;
- the short form `stack-ready-to-merge <cr> <pr>`, and a CR's own `ready-to-merge`, counting as
  naming that CR, like a `<cr>=<link>` pair;
- the `status` line that flags a ready part of the stack with no ask;
- the shape line's `alone asks: through the stack's ask` in place of `alone asks: refused`;
- its changes to the cards `stack`, `stack-outside`, `stack-asks`, `merge-stack-ready`,
  `merge-series-stack` and `stack-checks`.

Read each of these at the head under work and keep it. The names it gave them win over the ones
written here.

## Decisions (grill of 2026-12-08)

1. `continuous-stack` is the default of a stack batch ("Continu"). `final` is chosen by word.
2. "En le disant": the user says it at the go or during the batch, the Chief of Staff records it,
   `status` shows it. No `chantier.yaml` setting, no field on the board's Configuration page.
3. The names are `continuous-stack` and `final`.
4. Releases in `final`, "Une seule fois": one ask when everything the user has to merge is ready; one
   per part only when CRs above a release cannot start without that merge.
5. A CR that cannot become ready in `final`, "Demander ce qui est prêt": once no CR is working and
   none can start, one ask for what is mergeable, naming what is left out and why.
6. (CR `continuous-stack`: one ready CR before the first stack is asked "Tout de suite".) In `final`
   that ask waits like any other.
7. `final`, PRs above a release not yet mergeable, "Pas de 2e demande": the single ask names them as
   to merge after the release is published; the next report says when they can be merged.
8. A partial ask reaching the Chief of Staff in `final`, "Une ligne d'info": the Chief of Staff does
   not ask the user to merge; one information line in the next report, and it tells the Foreman the
   delivery is `final`.
9. The closing cost eval runs with the default ("Continu, le défaut"). The first run after the merge
   is noted as not comparable with run 8 on asks and merges.

## What changes

Paths are under `skills/chantier/` unless said otherwise; code is under `scripts/cli/src/chantier/`.

### The record and the commands

- `core/records.py`, `BatchRecord`: a new field, `delivery`. Absent reads as `continuous-stack`, so
  an existing record needs no migration. A new batch starts with it absent: nothing carries over
  from the batch before.
- `declare/opening.py`, `commands/opening.py`, `commands/opening_record.py`: `open --delivery
  continuous-stack|final`, for a word given at or before the go.
- `declare/orders.py`, `commands/orders_apply.py`: `order delivery --note continuous-stack|final`,
  either direction, at any time before the batch closes. Applied at once, printed as the line to send
  the Foreman, logged as an event (new and previous value). It does not resume a paused batch.
- The value already in force: one plain line saying so, exit 0, no order and no event recorded (as
  `order merged` of a merged CR does).
- The exits `order delivery` keeps, as `order mode` and every order have them: a word other than the
  two (usage error naming both), a closing batch, no batch to apply it to, an `--epoch` on it (only
  `order merged` and `order add --fix-for` take one). `open --delivery` with another word is a usage
  error.
- The printed line says what changes now:
  - to `final`: no further partial ask; the one ask comes when the stack is complete, or when nothing
    more can move; PRs already asked stay mergeable and a merge the user makes is recorded as any
    merge.
  - to `continuous-stack`: when a part is mergeable and not asked yet, it names its top PR, and
    `next` lists the ask as due at once.
- On a parallel or series batch the value is recorded, the line says it applies once the batch is a
  stack, and nothing else changes. `order mode` keeps the value.

### What both deliveries keep

The delivery changes only when the user is asked to merge. The stack is made, rebuilt and restacked
as today, PRs leave draft as today, and the stack driver runs and hands back as today. A merge the
user makes at any moment is recorded as any merge, never questioned.

Not affected: blocked hand-backs; questions; approvals; release approvals; a grant's own merges; the
ask of a CR outside the stack (a release's fix, a held CR); the ask that accepts a CR ending with no
PR (CR-590, `close-no-pr-cr`: such a CR takes no place in the stack, so it neither holds the final
ask back nor counts as left out); an ask recorded with `--outside-stack` on the user's word. The
`deliver by <time>` order note keeps overriding: at that time the stack is asked as it stands, in
`final` too.

### `final`: when the ask is due

One predicate, read from the record and the events only (beside `stack_upkeep.py`), used by `next`,
`status`, `judge`, `asks` and the shape line, so they never disagree. It reads the same on a running
and on a paused batch.

The stack's ask is due in `final` when no stack driver is recorded, no `take stack` is due
(`stacks.stack_due`), `next` lists no restack owed to the stack (`status/due._restacks`, the
`release done:` item included), and one of these holds:

- **Complete**: every CR of the stack's chain (`stacks.chain`) has handed back `ready`, a release
  included, and no CR outside it is about to come back into it (a parked CR whose wait is cleared). A
  release PR that its grant lets the steering session merge counts as ready; it is not in what the
  user merges.
- **Nothing more can move**: no CR of the batch is working and none can start. "Can start" means: a
  queued CR that `take` would accept once a slot is free (`status/words.next_to_start`'s rule: none
  once the budget is spent, none of a release whose amount is spent; none under `order slots 0`), or
  a blocked CR that comes back with nobody's word (a `waits:` reason or an open pipeline wait, an
  `unheld:` CR to take back, a parked CR whose wait is cleared). A CR blocked on an answer, an
  approval or a merge, waiting on a CR that is cancelled or cannot move, held or still parked cannot.
  A full batch has working CRs anyway.

Releases need no rule of their own for the timing (decision 4). While the release or the CRs above it
can still move, nothing is asked, so everything the user has to merge goes in one ask. When what is
above a release cannot start without the user's merge (a later release waits for the earlier one to
be finished; a CR is blocked on that merge), nothing more can move: the ready part is asked, and the
next part's ask comes the same way.

While the predicate does not hold:

- `next --epoch` (`status/due.py`) lists no stack ask, neither the `handed back` item, nor the
  `stack mergeable up to` one, nor `continuous-stack`'s one-PR ask; `due N` of the `state:` line
  counts none.
- `judge <cr>` (`commands/judge.py`, `status/judge_words.py`) of a CR of the chain, a lone ready CR
  included, prints `no ask:` saying the delivery is `final`, which CRs are still to come, and the way
  out on the user's word (`order delivery --note continuous-stack`). `judge --record` there prints
  the same lines, records nothing and exits 0.
- `asks` (`rails_release.record_ask`) of a `stack-ready-to-merge`, or of a `ready-to-merge` of a
  chain CR, is recorded, not refused. The recorded text ends with a mark that it was sent while not
  due (`delivery final, not due; to come: <crs>`), and one more line says: send it only on the user's
  word or a `deliver by` time; the Chief of Staff will not ask for a merge on it otherwise. The
  existing stack guard (`check_shape`) is unchanged, and an `--outside-stack` ask is not marked.
- The shape line (`stack_shape.shape_line`), before the first stack: `alone asks: held until the
  stack's one ask`, whatever it would read in `continuous-stack` (`allowed`, `allowed for <cr> only`,
  `through the stack's ask`).

Once it holds:

- `next` lists the one stack ask as due while the mergeable part holds a CR that no stack ask sent
  since that CR's last ready hand-back has named. This replaces, in `final`, today's two stack items:
  the end of a release that held a PR back (`status/release_due.freed_since`) does not by itself make
  an ask due again.
- An ask sent before a switch to `final` counts as naming its CRs. An ask carrying the "not due" mark
  does not, since the user may never have seen it.
- With no stack standing and one CR mergeable, the ask is `continuous-stack`'s one-PR ask, or the
  lone `ready-to-merge` when it is the only CR of the chain with a PR; the shape line reads as in
  `continuous-stack`.
- With nothing mergeable, no ask is due and `status` says why.
- When the stack is not complete (decision 5), the `due:` line, `judge` (its lone ask text included)
  and `status` name each CR left out with why, from the record: its blocked reason, what it waits
  for, the CR under it that is not ready, PR in draft and what it waits for, held, parked, budget
  spent, no slots. Held and parked CRs, outside the chain, are named too. The ask carries them as
  `left out: <cr> <why>; …`, and the Chief of Staff tells the user.
- `judge` of any CR, a blocked one included, that finds the final ask due names it on its `next:`
  line: the hand-back that stops the batch is often a blocked one.
- A CR that moves again later (an answer, a take-back) and adds to the mergeable part makes a new ask
  due under the same predicate.

### `final`: PRs above a release (decision 7)

- Which PRs: the CRs of the chain that have handed back `ready`, are not in the mergeable part, and
  wait only for a release to be published: a running release does not wait for them
  (`core/releases.holding`), or they stand above a release whose PR is in this ask, is already
  merged, or is held for its grant. A CR held back for another reason (carried changes, held, parked,
  a release that has not handed back its PR) is not one: it is named as left out, with why.
- The ask names them apart from what can be merged now: `after <release> is published:
  <cr>=<link> …`, each CR's gaps after its link, and the local-gate clause of that part's top when
  the project's rules ask one. The `due:` line, `judge` and `status` list the same CRs under the same
  words, so the Foreman copies them.
- Written as `<cr>=<link>` pairs, they count as named. When the release is published and the stack
  driver turns those PRs out of draft (`next`'s `release done:` item stays), no second ask is due, in
  `next`, in `judge` or on the stack driver's hand-back.
- Once they read `ready to merge`, `status`'s `stack:` line gives `merge <cr> <pr>` again and the
  Chief of Staff says in one line of its next report that they can be merged now, after the same
  checks as for a stack ask (`forge-stack show`, the local run where the rules ask one). A report
  line, not a question.
- When the user has nothing to merge before the publication (every ready CR of theirs sits above a
  release its grant merges), nothing is mergeable and no ask is due yet; the ask that comes once the
  PRs are mergeable is then the first and only one.

### A partial ask that reaches the Chief of Staff (decision 8)

Card rules, no CLI refusal. In `final`, a `stack-ready-to-merge`, or a lone `ready-to-merge` of a
chain CR, that carries the "not due" mark, or that was recorded before the switch and is still unread
while `status` shows CRs to come:

- the Chief of Staff does not ask the user to merge;
- its next report has one information line (which part is ready, delivery `final`);
- it tells the Foreman the delivery is `final` (`order note - --note "…"`, the printed line sent).

It is relayed as an ordinary ask when the user asked for it or a `deliver by` time has come. This
takes the place, in `final`, of the "asked alone: sent back through the stack" handling of a lone ask
in `merge-series-stack`. When a due ask names only PRs the user was already asked to merge, the Chief
of Staff says so in one line and asks nothing new.

### What `status` shows

- A stack batch, `status` with and without `--refresh`: one line with the delivery.
  - `stack delivery: continuous-stack (asked as the mergeable part grows)`
  - `stack delivery: final (one ask when the stack is complete; <k> of <n> ready; to come: <crs>)`
  - `stack delivery: final (stack complete; <k> of <n> ready)`
  - `stack delivery: final (nothing more can move; <k> of <n> ready; left out: <cr> <why>; …)`
- In `final`, the `stack: <k> of <n> PRs mergeable` line drops `merge <cr> <pr>` only while the ask is
  not due and the part holds a CR that no stack ask has named. Once an ask has named the whole part
  (PRs above a release included, after the publication) or the ask is due, it says it. The flag for a
  mergeable CR with no ask (`continuous-stack`) follows the same predicate. While PRs named for after
  a publication are not mergeable yet, `status` adds `stack: after <release> is published: <cr> …`.
- The shape line of `status --refresh` and `brief foreman` adds the delivery when it is `final`, so
  the default's line does not change.
- The batch's `STATUS.md` and `STATUS.json` (`status/views.py`, `status/markdown.py`) carry the
  delivery for a stack ("a stack of PRs, delivered final"). The CR board pane draws nothing new.
- A parallel or series batch shows no delivery line.

### Cards and docs

The `final` rules go in one new topic, named by the CLI's lines when the delivery is `final`, so a
`continuous-stack` batch does not read them. Each other card gets at most a sentence and a pointer.

- New `references/topics/stack-final.md`, with its entry in `references/topics.json` (roles
  `foreman`, `chief-of-staff`): no partial or lone ask until the predicate holds; take back what you
  can before calling the batch stopped; the `left out:` clause, told to the user with the reasons;
  releases (one ask; one per part only when what is above cannot start); the `after <release> is
  published:` clause, how it is told (not to merge yet, no second ask) and the report line once those
  PRs are mergeable, with its checks; the partial ask that reaches the Chief of Staff (decision 8);
  `deliver by` still applies; a report's `partial stack mergeable below <sha7>` note is information,
  not an invitation to merge, except for PRs already named in an ask.
- `topics/stack-asks.md`: in `final` follow `next`, not the "grows the mergeable part" rule; pointer
  to `stack-final`.
- `topics/merge-stack-ready.md` and `topics/merge-series-stack.md`: a pointer to `stack-final` for a
  marked or early ask and for an `after <release> is published:` clause; the `alone asks: held …`
  word.
- `topics/order-verbs.md`: `order delivery --note continuous-stack|final`, with the user's own words
  in their language mapped to it ("passe en continu", "une seule fois à la fin").
- `topics/batch-plan-show.md`, `topics/batch-plan-mode.md`: for a stack, the plan says the delivery in
  one line (`continuous-stack` unless the user said otherwise) and how to change it; no extra
  question. A word the user gave earlier counts and is passed as `open --delivery`.
- `topics/status-notes-more.md`: a stack report names the delivery; in `final`, the line that says
  PRs named for after a publication can now be merged.
- `docs/use-cases-foreman.md`, "Build a stack of pull requests": one short paragraph on the two
  deliveries.
- `scripts/cli/tests/test_help_topics.py`: the size figures of the topics changed or added.

### Files shared with other CRs

`commands/orders_apply.py` and `topics/order-verbs.md` are also changed by CR-590 (`order accept`),
as are `commands/judge.py`, `status/judge_words.py` and `rails_release.py`. Keep what it and CR
`continuous-stack` leave there.

## Out of scope

- The one-PR ask before the first stack, the short form counting as named, the `status` flag and the
  `alone asks` rewording: CR `continuous-stack`.
- A `chantier.yaml` key, a Configuration page field, or any default other than `continuous-stack`.
- Delivery for parallel or series batches.
- How the stack is built, ordered, restacked or taken out of draft; the rules by which a release holds
  the CRs above it; when the local gate runs; the "final order" take (`take stack --note "final
  order"`), which keeps its name and is not the `final` delivery.
- Re-asking after a CR of an already asked complete stack is taken back: as today.
- Inbox `ready-crs-sit-in-draft-with-no-ask-parti` is the continuous side, closed by CR
  `continuous-stack`, not by this CR.
- The one CR left of a shrunk stack that keeps its `stacked` flag: left to inbox
  `the-last-cr-of-a-shrunk-stack-keeps-its-`; no test of it here.
- The web board and `chantier live` showing the delivery; the CR board pane.
- Any merge by chantier.

## Evidence

Tests in `scripts/cli/tests/`, parametrized, on a prepared state, few and fast, beside
`test_next_stack_upkeep.py`, `test_stack_due.py`, `test_stack_shape.py` and the order tests:

- no `delivery` in the record reads `continuous-stack`, and every case of `due`, `status` and the
  shape line keeps the output it has at CR `continuous-stack`'s head (`scenario/run_scenario.py`,
  `scenario/README.md` and `tests/test_stack_shape.py`'s shape-line assertions stay as that CR leaves
  them);
- `final`, a CR still working or able to start: no `due:` stack item; `judge` and `judge --record`
  print `no ask:`, exit 0, record nothing (a lone ready CR included); `asks` records with the mark and
  prints the extra line; the shape line says `alone asks: held until the stack's one ask`
  (`test_stack_shape.py`);
- `final`, stack complete, with an earlier unmarked partial ask: the complete ask is due; after an ask
  naming every mergeable CR it is not; a marked ask does not silence it;
- `final`, complete but a restack or a `take stack` still owed, or a stack driver recorded: not due;
- `final`, nothing more can move (a CR blocked on a question; one waiting on a cancelled CR; a spent
  budget; `order slots 0`): due, each CR left out named with why; with a `waits:` blocked CR or a
  parked CR whose wait is cleared, not due;
- `final` with a release: no ask while the release can still start; with CRs above it that can only
  start once it is finished, the part under it is due;
- `final`, ready CRs above a running release: `due:` and `status` list them as `after <release> is
  published:`; after an ask naming them, the release ends and their PRs turn out of draft: no stack
  ask is due and `status` says `merge <cr> <pr>`; one taken back and handed back again after that ask
  makes one due; a CR above a release with no PR handed back is listed as left out;
- `open --delivery`, `order delivery` both ways, the value already in force (exit 0, nothing
  recorded), a wrong word, a closing batch, and `order mode` keeping the value;
- the `status` delivery line and `STATUS.md` for each value, none for a parallel batch;
- the card checks read `references/` at the head under test (the new topic resolves on every host;
  sizes).

The project's checks as its rules ask them at the head under work, for a change under the CLI's
`src/` and the cards (`just check`, the eval dry run, the long gate `scenario`).

In the PR body: the `status` output of one prepared stack batch in each delivery.

## Open questions

None.
