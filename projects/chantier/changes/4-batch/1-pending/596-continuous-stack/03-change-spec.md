# Ask to merge a stack's first ready PR at once (continuous-stack)

## Goal

In a stack batch, the user is asked to merge the bottom part of the stack as soon as it is mergeable,
even when that part is one PR and no stack exists yet. The batch goes on with the rest. The user's
name for this way of delivering a stack is `continuous-stack`, and it is the default.

Why: inbox `ready-crs-sit-in-draft-with-no-ask-parti` reports ready CRs left with no ask until the
Chief of Staff pushed, while `status` printed `alone asks: refused`. Today, a first ready CR behind
other CRs' draft PRs waits for a second ready CR, and no line says an ask is owed.

This CR is the first of two (the user: "Deux CRs"). The opt-in `final` delivery is CR
`stack-delivery-final-one-merge-ask-at-th`, which depends on this one. This CR closes the inbox item
`ready-crs-sit-in-draft-with-no-ask-parti`.

Guiding rule from the user: "il faut guider l agent pas trop le contraindre". The CLI says what is
due and which command to run. No new rail on an ask or a merge.

## Decisions (grill of 2026-12-08)

Applied here:

- "Tout de suite": in `continuous-stack`, one ready CR before the first stack is asked as a one-PR
  stack ask once it is based on the default branch.
- continuous-stack-Q1, "Continu": `continuous-stack` is the default of a stack batch. In this CR it
  is the only delivery: today's growth asks plus the decision above. No word is recorded for it.
- "Deux CRs": this CR holds the one-PR ask, the short form counting as named, the `status` flag, the
  `alone asks` wording and the cards.
- The closing cost eval, "Continu, le défaut": it uses the default; the first run after this merge is
  noted as not comparable with run 8 on asks and merges.

Carried by CR `stack-delivery-final-one-merge-ask-at-th`, none applied here: continuous-stack-Q2 ("En
le disant", no `chantier.yaml` setting), "Une seule fois", "Demander ce qui est prêt", "Pas de 2e
demande" and "Une ligne d'info".

## What changes

Paths under `skills/chantier/` unless said otherwise; code is under `scripts/cli/src/chantier/`.
All of it is read from the record and the events: no forge, no git, no new record field or command.

### When one ready CR before the first stack is due

One predicate, in `stack_upkeep.py`, used by `next`, `status` and `judge`. It holds when all are true:

- the batch is a stack, no stack stands (`stacks.standing`), no stack driver is recorded and no
  `take stack` is due (`stacks.stack_due`);
- exactly one CR of `stacks.chain` reads `ready to merge` (`stack_words.ready_word`), and its PR's
  base (`stack_words.pr_base_of`) is the default branch. It may stand anywhere in the record's order:
  `mergeable`'s bottom-up prefix is for a standing stack;
- no ask sent since that CR last became askable (`status/release_due.freed_since`) names it.

Which ask it is follows from today's guard (`stack_shape.shape_blockers`):

- **Other CRs of the chain have PRs** (drafts): a one-PR stack ask,
  `asks "stack-ready-to-merge <cr> <pr>"`, which the CLI already accepts. It carries the CR's gaps
  and, under a project rule asking a local run, that CR's local-gate clause, as any stack ask (the CR
  is the top of what is to be merged).
- **It is the only CR of the chain with a PR**: today's lone `ready-to-merge` ask, which `judge`
  already words. Only the missing `due:` and `status` lines are added.

### `next` (`status/due.py`)

- First case, a `judge` item for the stack: `<cr> ready to merge, no stack yet, no ask yet
  (`asks "stack-ready-to-merge <cr> <pr>"`)`, with the real PR.
- Second case, a `judge` item for the CR: `<cr> handed back ready-to-merge, no ask yet
  (`asks "ready-to-merge <cr> …"`)`.
- One item, never two: when today's complete-stack item (`_judges`, `_stack_pieces`) would name only
  that CR, the item above replaces it. When it names other CRs too, it stays alone, as today.
- The `due N` of the `state:` line follows, as it counts these items.

### What counts as asked (`stack_upkeep.py`)

- A CR is named by an ask that holds its `<cr>=<link>` pair, by the short form
  `stack-ready-to-merge <cr> <pr>` (the word after the readiness word is a CR of the batch), or by
  its own `ready-to-merge <cr>`. Today `grown` reads pairs only.
- `grown` (a standing stack) reads the short form as well as pairs. So the one PR left of a shrunk
  stack, asked in the short form, is no longer listed again.
- The `merge <cr> <link>` words of a full stack ask are not a naming of their own, as today.
- A CR taken back and handed back ready again is due again, as for other asks.
- When a second CR turns ready, the stack is made as today; the first stack's ask then names the
  first CR again with the others.

### `judge` (`commands/judge.py`)

- In the first case, `judge <cr>` still prints `no ask:`, but says the CR is asked now as a one-PR
  stack ask and names the command, in place of `forge-stack show` (there is no stack on the forge to
  read). `for the stack's ask:` holds that CR's pair and gaps only, and with `--local-gate` the clause
  is that CR's, not the chain top's.
- `judge --record` there behaves as for any CR with no ask today (exit 2, `no ask to record`, nothing
  recorded); that message already says `asks "<text>"` records your own.

### `status` (`commands/batch_status.py`, `stack_upkeep.status_lines`)

- A ready part of the stack with no ask is flagged: one `stack: …` line with the words of the `due:`
  item and its command. It covers the two items above, today's grown item (`stack mergeable up to
  <cr>`) and the complete-stack item. Same predicate as `next`, so the two never disagree. No line
  once asked.
- The shape line (`stack_shape.shape_line`, in `status --refresh` and `brief foreman`):
  `alone asks: refused` becomes `alone asks: through the stack's ask`. `allowed` and
  `allowed for <cr> only` are unchanged. This is also what it reads before the first stack with two
  PRs or more.

### What does not change

- The stack is made, rebuilt, restacked and taken out of draft as today. Before the first stack, with
  two CRs ready with a PR, `take stack` comes first, as today.
- The stack guard of `asks` (`rails_release.check_shape`) and its refusal text: a plain
  `ready-to-merge` of a CR that is not alone is still refused; `--outside-stack` is unchanged.
- Blocked hand-backs, questions, approvals, release approvals, a grant's own merges, the ask of a CR
  outside the stack (a release's fix, a held CR), the ask of a CR that opens no PR (CR-590, it takes
  no place in a stack), and `deliver by <time>`.
- A release PR held for its grant reads as a draft, so it is never the one PR asked.
- After the user merges the first PR, the others are rebased by today's rules for a merge before the
  first stack (`topics/stack-merge.md`). A merge made at any moment is recorded as any merge.

### Cards

- `references/topics/stack.md`: a ready CR on the default branch behind drafts no longer waits for a
  second ready CR; it is asked as a one-PR stack ask. A CR based on another CR's branch still waits.
  The `alone asks` wording follows. The bullets on a stack of one stay
  (`test_help_stack_explains_a_stack_of_one`).
- `references/topics/stack-outside.md`: the "waits" bullet says the same.
- `references/topics/stack-asks.md`: the one-PR ask before the first stack (command, gaps, local-gate
  clause; send only with `passed` under a rule asking the run, else take the CR back for it).
- `references/topics/merge-stack-ready.md`: a one-PR ask before any stack is checked on the PR itself
  (base the default branch, out of draft, checks), not with `forge-stack show`; tell the user that one
  PR can be merged and that the batch goes on.
- `references/topics/merge-series-stack.md`: the shape line's new word (a chain CR asked alone while
  it reads `through the stack's ask` is the mismatch); a one-PR stack ask is not a mismatch; the
  advice for a ready CR behind a blocked one says it is asked at once when on the default branch.
- `references/topics/stack-checks.md`: where it says a CR's readiness gets no ask, except the one-PR
  ask before any stack, which has no stack to check.
- The size figures of the changed topics in `scripts/cli/tests/test_help_topics.py` (`_FIGURES`).
- Keep the added text short: every steering session of a stack batch reads these.

### Scenario and tests that quote the old wording

- `scenario/run_scenario.py` (the shape line checks that assert `alone asks: refused`, and any
  `status` or `next` expectation that gains the new line) and `scenario/README.md`.
- `scripts/cli/tests/test_stack_shape.py` (`alone asks` values).

### Shared files

CR-590 (batch-34) also changes `commands/judge.py`, `status/`, `stack_words.py` and the topic size
figures. This is no dependency; whichever lands second rebases. `orders_apply.py` and
`order-verbs.md`, which it also touches, are changed by the `final` CR, not by this one.

## Out of scope

- The `final` delivery, in CR `stack-delivery-final-one-merge-ask-at-th`: the `delivery` field,
  `open --delivery`, `order delivery`, the `final` predicate, the PRs above a release, the `status`
  delivery line, `topics/stack-final.md`, and what `alone asks` reads in `final`.
- The shrunk stack whose last CR keeps `stacked`, so that a plain `ready-to-merge` is refused: left to
  inbox `the-last-cr-of-a-shrunk-stack-keeps-its-`. Only its short-form ask counting as named is
  covered here.
- A new command, refusal, record field or `chantier.yaml` key; any merge by chantier.
- Parallel and series batches; the web board, `chantier live` and the CR board pane.
- How releases hold the CRs above them, and when the local gate runs.

## Evidence

Tests in `scripts/cli/tests/`, parametrized, on a prepared state, beside `test_next_stack_upkeep.py`,
`test_stack_due.py` and `test_stack_shape.py`. Today's cases of `due` keep their output, except one
ready CR before the first stack.

- One ready CR behind drafts, in any place of the order: `next` and `status` give the one-PR command;
  `judge` prints `no ask:` with that command and that CR's pair and local-gate clause; after the short
  form, a pair or its own `ready-to-merge`, neither lists it; handed back ready again, it is listed.
- The only CR of the chain with a PR: `next` and `status` list the lone `ready-to-merge`, with others
  still working and with the chain complete, once only; nothing after the ask.
- Nothing listed: the one ready CR still based on another branch or a draft; a stack driver recorded.
  With two ready on the default branch, `take stack` as today and no one-PR item.
- A standing stack of one PR asked in the short form: no stack item (the shrunk-stack case's share).
- `status` flags the grown and complete items too, and no longer once asked.
- The shape line before the first stack and with a stack: `through the stack's ask`, `allowed`,
  `allowed for <cr> only`.
- `asks` records `stack-ready-to-merge <cr> <pr>` before any stack; the guard's refusals are unchanged.
- The card checks read `references/` at the head under test (topics resolve, sizes).

Then: `just check` passes; `just eval-dry-run` (change under the CLI's `src/`); the long gate
`scenario` as the project's rules say for a change to the CLI, the cards and the scenario. In the PR
body: the `status` and `next` output of a prepared stack batch with one ready CR behind a draft.

## Open questions

None.
