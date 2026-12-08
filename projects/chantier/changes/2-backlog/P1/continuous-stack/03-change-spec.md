# Choose how a stack is delivered: continuous-stack or final

## Goal

The user chooses, for a stack batch, when they are asked to merge:

- `continuous-stack` (the default): the user is asked to merge the bottom part of the stack as soon
  as it is mergeable (say 3 PRs of 7), and the batch goes on with the rest. For the day.
- `final`: the user is asked once, when the whole stack is complete. For a night, for instance.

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

## What changes

Paths under `skills/chantier/` unless said otherwise; code is under `scripts/cli/src/chantier/`.

### The record and the commands

- `core/records.py`, `BatchRecord`: a new field for the delivery, `delivery`. Absent reads as
  `continuous-stack`, so an existing batch record needs no migration. A new batch starts with it
  absent: nothing carries over from the batch before.
- `declare/opening.py` and `commands/opening.py` / `opening_record.py`: `open --delivery
  continuous-stack|final`, for a word given at or before the go.
- `declare/orders.py` and `commands/orders_apply.py`: `order delivery --note
  continuous-stack|final`, either direction, at any time before the batch closes. It is an order
  like `order mode`: applied at once, printed as the line to send the Foreman, logged as an event
  (new and previous value). Setting the value already in force, or any other word, is answered as
  `order mode` answers it, naming the two words.
- The printed line says what changes now:
  - to `final`: no further partial ask; the one ask comes when the stack is complete; PRs already
    asked stay mergeable and a merge the user makes is recorded as any merge.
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

### `final`: what is held, and how the agent is told

The stack is complete when every CR of the stack's chain (`stacks.chain`) has handed back `ready`.
Releases: question 1. A CR that cannot become ready: question 2.

While it is not complete:

- `next --epoch` (`status/due.py`, `stack_upkeep.grown`) lists no partial-stack ask, and the
  `due N` of the `state:` line does not count one.
- `judge <cr>` (`commands/judge.py`, `status/judge_words.py`) of a CR of the chain prints `no ask:`
  saying the delivery is `final`, which CRs are still to come, and the way out on the user's word
  (`order delivery --note continuous-stack`). This covers the lone `ready-to-merge` ask that a
  stack batch allows today before its first stack: in `final` it is held too. `judge --record`
  records nothing in that case, as for any CR with no ask.
- `asks` (`rails_release.record_ask`) of a `stack-ready-to-merge`, or of a `ready-to-merge` of a
  chain CR, is recorded, not refused, and prints one more line: the delivery is `final`, the stack
  is not complete (to come: the CRs), send it only on the user's word or a `deliver by` time. The
  existing stack guard (`check_shape`) is unchanged.

When it is complete, `next` lists the one stack ask as due until an ask names every CR of the
complete stack. A partial ask sent earlier (before a switch to `final`, say) does not count as that
ask: today `_asked` would let it, and the complete stack would then never be listed.

### `continuous-stack`: the part is asked as soon as it is mergeable

Today's growth rule stays (`grown`: the mergeable part holds a CR the last stack ask did not name).
Two additions, from the inbox item:

- `next --epoch` also lists the ask of a lone ready CR before the first stack: the only CR of the
  chain with a PR, reading `ready to merge`, with no ask yet. Today no `due:` line names it while
  the other CRs have no PR. A ready CR behind other drafts: question 3.
- `status` (`stack_upkeep.status_lines`) flags a mergeable CR with no ask: one line naming the top
  of the part not asked yet and the command (`asks "stack-ready-to-merge …"`, or the lone
  `ready-to-merge`). The same predicate as the `due:` line, so the two never disagree.
- The word `alone asks: refused` in the shape line (`stack_shape.shape_line`) reads as where the ask
  goes instead (`alone asks: through the stack's ask`); the cards that quote it follow. The
  one-PR stack ask (`asks "stack-ready-to-merge <cr> <pr>"`), which the CLI already accepts, is
  described in `references/topics/stack-asks.md` too, not only for the one PR a merge leaves.

### What `status` shows

- A stack batch, `status` (with and without `--refresh`): one line with the delivery.
  - `stack delivery: continuous-stack (asked as the mergeable part grows)`
  - `stack delivery: final (one ask when the stack is complete; <k> of <n> ready; to come: <crs>)`
- The existing `stack: <k> of <n> PRs mergeable: merge …` line stays in `continuous-stack`. In
  `final`, while the stack is not complete, it states the mergeable part without "merge <cr> <pr>".
- The shape line of `status --refresh` and `brief foreman` names the delivery.
- The batch's `STATUS.md` and `STATUS.json` (`status/views.py`, `status/markdown.py`) carry it for a
  stack ("a stack of PRs, delivered final"). The CR board pane draws nothing new.
- A parallel or series batch shows no delivery line.

### Cards and docs

Keep what every steering session reads short: the `final` rules go in one new topic, named by the
CLI's lines when the delivery is `final`, so a `continuous-stack` batch does not read them.

- New `references/topics/stack-final.md` (entry in `references/topics.json`, roles `foreman`,
  `chief-of-staff`): no partial ask and no lone ask; a stack driver's hand-back that does not leave
  the stack complete gets no ask; an unread partial ask from before the switch is not relayed to the
  user as mergeable now; the complete ask; `deliver by` still applies; reports keep the
  `partial stack mergeable below <sha7>` note as information, not as an invitation to merge.
- `topics/stack-asks.md`: the partial asks are those of `continuous-stack`; one pointer to
  `stack-final`. `topics/stack.md`, `topics/stack-checks.md`, `topics/merge-series-stack.md`,
  `topics/merge-stack-ready.md`: the sentences that say a CR or a part is asked at once say so for
  `continuous-stack`.
- `topics/order-verbs.md`: `order delivery --note continuous-stack|final`.
- `topics/batch-plan-show.md` / `batch-plan-mode.md`: for a stack, the plan says the delivery in one
  line (`continuous-stack` unless the user said otherwise) and how to change it; no extra question.
  A word the user gave earlier counts. The Chief of Staff's card maps the user's own words, in their
  language ("passe en continu", "une seule fois à la fin"), to the command.
- `topics/status-notes-more.md`: the stack line of a report names the delivery.
- `docs/use-cases-foreman.md` (the stack batch): one short paragraph on the two deliveries.
- The size figures of the topics changed or added, in `scripts/cli/tests/test_help_topics.py`.

## Out of scope

- A `chantier.yaml` key, a Configuration page field, or any default other than `continuous-stack`.
- Delivery for parallel or series batches.
- How the stack is built, ordered, restacked or taken out of draft; when the local gate runs; the
  "final order" take (`take stack --note "final order"`), which keeps its name and is not the
  `final` delivery.
- Re-asking after a CR of an already asked complete stack is taken back: as today.
- The web board and `chantier live` showing the delivery; the CR board pane.
- Any new refusal, and any merge by chantier.

## Evidence

- Tests in `scripts/cli/tests/`, parametrized, on a prepared state, beside
  `test_next_stack_upkeep.py`, `test_stack_shape.py` and the order tests:
  - no `delivery` in the record reads `continuous-stack` and today's cases of `due` keep their
    output;
  - `final`, stack not complete: no `due:` item for the stack, `judge` prints `no ask:` (a lone
    ready CR included), `asks` records and prints the extra line;
  - `final`, stack complete, with an earlier partial ask recorded: the complete ask is due; after an
    ask naming every CR, it is not;
  - `continuous-stack`: the lone ready CR before the first stack is listed by `next` and flagged by
    `status`, and neither once asked;
  - `open --delivery`, `order delivery` both ways, a wrong word, and a switch of `order mode` keeping
    the value;
  - the `status` delivery line and `STATUS.md` for each value, none for a parallel batch;
  - the card checks read `references/` at the head under test (topic resolves on every host, sizes).
- `just check` passes; `just eval-dry-run` (change under the CLI's `src/`); the long gate `scenario`
  as the project's rules say for a change to the CLI and the cards.
- In the PR body: the `status` output of one prepared stack batch in each delivery.

## Open questions (for the Chief of Staff)

1. Releases in `final`. A release cuts the stack into parts, and today the part under the lowest
   unfinished release is asked once it is ready; the release PR is prepared above it afterwards. In
   `final`, what is "the whole stack"? Recommended: one ask when everything the user is to merge is
   ready, the release PR included when the user merges it; only when CRs above a release cannot
   start until it is merged, one ask per part.
2. A CR that cannot become ready (blocked, or waiting on a cancelled or blocked CR) in `final`. The
   stack then never completes. Recommended: once no CR is working and none can start, ask once for
   what is mergeable, naming what is left out and why.
3. `continuous-stack`, before the first stack: one CR is ready while others only have draft PRs.
   Today it waits for a second ready CR (a lone ask is refused, and the forge takes no stack of one
   PR). Should it be asked at once (the inbox item says "even for a single PR"), at the price of
   rebasing the others after the merge? Recommended: yes, as a one-PR stack ask, once the CR is on
   the default branch.
