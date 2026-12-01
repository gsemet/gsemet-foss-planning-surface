# Say `take stack` every time a stack is due, not only the first

## Goal

In a stack batch, `status` and `next` tell the steering session `take stack now` every time a stack
is due: when enough CRs are handed back ready with a PR, no stack driver holds the stack, and those
CRs are not in a stack yet. Today they say it for the batch's first stack only. After a partial
merge, or when later CRs become ready with the stack driver gone, they stay silent, and the mergeable
part the user expects as soon as it exists waits for someone to remember the step.

The gap of `ready-crs-sit-in-draft-with-no-ask-parti` (ready CRs with no ask) stays a separate CR.

## Today

Read at `5776b305` (main). Paths are relative to `skills/chantier/scripts/cli/src/chantier/` unless
they say otherwise.

- `stacks.py`, `stack_due(b_data)`: returns the CRs of `forming(b_data)` when there are `FORMING`
  (2) or more, and `[]` when the batch is not a running stack batch, when a stack driver is
  recorded (`stack_agent`), or when **any** CR of the batch, merged and cancelled included, has
  `stacked` set (`if any(x.stacked for x in d.crs): return []`). That last test is what silences
  every stack after the first. `stacked` is set by `stack <crs>` (`commands/delivery.py`) and
  cleared only by `order mode` away from a stack, a hold, a park and `came_back`; a merge does not
  clear it, so after a partial merge the CRs left in the stack keep `stacked` and the reminder never
  returns.
- `stacks.py`, `forming(b_data)`: the CRs of `chain` that are neither a release nor a fix,
  `ready` with a PR, every open dependency `ready` too. It does not look at `stacked`.
- `stacks.py`, `stack_line(b_data)`: the `status` line, `stack: take stack now: <ids> ready with a
  PR, no stack made yet (`take stack --epoch <n>`)`; its docstring calls it "the batch's first
  `take stack`". `commands/batch_status.py` prints it.
- `status/due.py`, `_takes`: the `next` due line, `take stack now: <ids> ready with a PR, no stack
  made yet (<TAKE_STACK>)`, built from `stack_due` with its own copy of the words; its docstring
  says "the batch's first `take stack`".
- `stack_shape.py`, `next_step` (the `shape stack:` line of `status --refresh`) already says `take
  stack` when a stack exists and a CR ready with a PR is not stacked, with no threshold of two. It
  is a reminder, not the rule (`help stack`); this CR does not touch it (see the questions).
- After a merge, `status/due.py` (`_restacks`, `restack_line`) already says `restack owed` for the
  CRs that stood on the merged one's branch. That line is the restack of a stack that exists; this
  CR adds nothing to it.
- Words that say "first": `references/topics/stack-grows.md`, bullet 1: "While it is due, `status`
  prints `stack: take stack now: <crs> ...`: take it in that turn (only for the batch's first
  stack)."; `scenario/README.md`, the bullet "a stack batch's first `take stack` made due"; the
  comment on `FORMING` in `stacks.py`.

## What changes

### 1. When a stack is due (`stacks.py`, `stack_due`)

`stack_due` returns, in `chain` order, the CRs of `forming(b_data)` that are not `stacked`, when
there are `FORMING` (2) or more of them, and `[]` otherwise. It is due again whenever:

- the batch is a running stack batch (`mode == "stack"`, `status == "running"`, as today);
- no stack driver is recorded (`stack_agent` empty, as today): while one is, the reminder is silent
  and the stack driver's own notes carry what happens (`help stack-run`);
- at least two CRs are `ready` with a PR, are neither a release nor a fix, have every open
  dependency `ready` too (`forming`, unchanged), and are not `stacked`.

The test `any(x.stacked for x in d.crs)` goes. A CR that is `stacked` does not count and is not
named: it is already in the stack; a merged or cancelled CR is not in `forming`, so it counts for
nothing (a merged CR that was stacked no longer silences the batch). A CR that came back
(`came_back` clears `stacked`) counts again once ready with its PR.

What this gives, by case:

- first stack, as today: two CRs ready with a PR, none stacked, no stack driver: due;
- a stack that exists and a standing stack driver: silent;
- the stack driver ended and every ready CR is stacked: silent (nothing to take; a merge's restack
  is the `restack owed` line);
- partial merge of the stack, then two later CRs ready with a PR and not stacked, no stack driver:
  due, naming those two; the `take stack` that follows rebuilds the stack as it stands, the CRs
  left in it included (`help stack-run`: "after a partial merge what remains is another stack of
  the same batch");
- one CR ready and not stacked beside a stack that exists: not due (two are needed, as for the
  first stack; see the questions).

### 2. The words (`stacks.py`, `stack_line`; `status/due.py`, `_takes`)

"No stack made yet" is false for a later stack. One wording in both places:

- `status`: `stack: take stack now: <ids> ready with a PR, not stacked yet (`take stack --epoch
  <n>`)`;
- `next`: `take stack now: <ids> ready with a PR, not stacked yet (`take stack --epoch <n>`)`, the
  `TAKE_STACK` form of `status/due.py` unchanged.

`<ids>` are the CRs `stack_due` returns, in `chain` order. `_takes` builds its text from the same
function as `stack_line` (a helper in `stacks.py`, the words written once) instead of keeping a
second copy. The docstrings of `stack_due`, `stack_line` and `_takes` and the comment on `FORMING`
drop "first".

### 3. The cards and the docs

- `references/topics/stack-grows.md`, bullet 1: the clause "(only for the batch's first stack)" is
  false and goes; the bullet says `status` and `next` name the take each time a stack is due
  (ready CRs with a PR, not stacked, no stack driver), after a partial merge too. Nothing else in
  the card changes: the bullet "Each later take" already says what a later `take stack` is for.
- `scenario/README.md`: the bullet "a stack batch's first `take stack` made due" says the new rule
  (the reminder is due while two CRs ready with a PR are not stacked and no stack driver is
  recorded; absent with one recorded, absent once `stack` marks the CRs; due again for two CRs that
  become ready after a merge) and names the renamed test.
- No other card says "first" about this line (`mode-switch-p1.md`, `stack.md`, `stack-merge.md`
  speak of the first stack itself, which stays true). `AGENTS.md` names no rule this changes. The
  release notes and claims files of v0.12.0 are history and stay as written.

## Decisions of `02-answers.md`

- Answer 1 (the owner, 2026-12-01): `status` and `next` say `take stack` every time a stack is due
  (ready CRs, no stack driver holding it, or the stack left behind them), after a partial merge too,
  not only the first time. Done by sections 1 and 2. The gap of
  `ready-crs-sit-in-draft-with-no-ask-parti` stays a separate CR: nothing here touches asks,
  `judge` or `ready_lines`.
- Defaults for the night (2026-12-01), **taken for the owner**: due again whenever at least two ready
  CRs with a PR are not stacked and no stack driver holds the stack, merged CRs aside (section 1);
  "first" dropped from the line (section 2); no reminder while a stack driver is recorded (section
  1). The CR goes after `a-dropped-cr-s-changes-stay-in-the-stack` (same files: `stacks.py`,
  `status/due.py`): the Chief of Staff puts the order in the batch (`after:`), and the Driver rebases
  on it.
- General rules for the batch's stack: a card sentence only where an old one becomes false (section
  3 edits one sentence of one card, and the scenario README line that describes the behaviour); an
  `AGENTS.md` edit only where a rule becomes false (none); tests parametrized in existing files
  (below); a cause that stays unfound after a time-boxed look is said in Known gaps and the rest ships
  (none expected: the cause is the one test named in "Today").

## Out of scope

- The gap of `ready-crs-sit-in-draft-with-no-ask-parti`: ready CRs with no ask.
- The `shape stack:` line (`stack_shape.py`): it keeps its own wording and test.
- `restack owed` (`status/due.py`, `status/release_due.py`): unchanged.
- Starting the stack driver: the CLI still only advises; the steering session runs `take stack` and
  starts the driver (`help stack-run`). No new command, no new event, no change to the record, the
  watcher or the web board.
- `FORMING` stays 2.

## Evidence

Tests, parametrized in existing files, no new file (`just test` keeps its 30 s allowance):

- `tests/test_stack_due.py`, the table of `test_the_first_stack_is_due` (renamed
  `test_a_stack_is_due`, its module docstring and the `scenario/README.md` reference with it). Rows
  change or are added:
  - `[cr(1, stacked=True), cr(2)]`: was `[]`; now `[]` still (one CR not stacked: below `FORMING`);
  - `[cr(1, status="merged", stacked=True), cr(2), cr(3)]`: was `[]`; now `["CR-2", "CR-3"]` (the
    partial merge);
  - `[cr(1, stacked=True), cr(2, stacked=True), cr(3), cr(4)]`: due `["CR-3", "CR-4"]` (only the
    CRs not in the stack are named);
  - `[cr(1, stacked=True), cr(2, stacked=True), cr(3)]`: `[]`;
  - `[cr(1, stacked=True), cr(2, stacked=True)]`: `[]` (every ready CR is stacked);
  - `[cr(1, stacked=True), cr(2), cr(3)]` with `{"stack_agent": "agent-s"}`: `[]` (a stack driver
    holds it);
  - `[cr(1, status="merged", stacked=True), cr(2, stacked=True), cr(3), cr(4, pr=None)]`: `[]`;
  - the existing rows stay (a dependency not ready, a release, a fix, a parallel or paused batch).
  The words of `stack_line` are asserted for the rows that are due: `... ready with a PR, not
  stacked yet (`take stack --epoch <n>`)`.
- `tests/test_next_advice.py`: the `STACK` constant takes the new words, and the `"take stack"` row
  of `DUE` still proves `next` and `status` print the same ids; one row, the partial merge
  (`mode: stack`, CR-1 merged and stacked, CR-2 and CR-3 ready with a PR, none stacked, no stack
  driver), proves `next` names CR-2 and CR-3 with no `restack owed` line beside it.
- `scenario/run_scenario.py`, the check at the first stack (around the `stack: take stack now:`
  expectation): the expected line takes the new words; its later steps, unchanged, still prove the
  line absent once `stack` marks the CRs and while a stack driver is recorded. The scenario adds no
  fixture for a later stack: the unit rows prove it.
- Grep proof, in the PR's Deliverables: no `no stack made yet` and no "first `take stack`" or
  "batch's first stack" is left in `src/`, `tests/`, `scenario/` or `references/` but in the
  history files named above.

## Questions for the Chief of Staff

1. One CR ready beside a standing stack. Today's `shape stack:` line says `next take stack` for one
   CR ready and not stacked once a stack exists, while this reminder, by the night's default, waits
   for two. Taken for the owner: two (`FORMING`), the shape line untouched. If the owner wants the
   reminder at one CR once a stack exists, `stack_due` reads one threshold for "a stack exists" and
   one for "none yet": a two-line change, and the rows above change with it.
2. Order in the batch: this CR after `a-dropped-cr-s-changes-stay-in-the-stack` (same files), as
   the defaults say; the `after:` is the Chief of Staff's to record.
