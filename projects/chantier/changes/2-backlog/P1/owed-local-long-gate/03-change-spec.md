# Say a local long gate is owed until it has really run

## Goal

The project's rule stays as it is (AGENTS.md, "Windows coverage": before a PR is called ready to
merge, it passes the long gate `scenario` locally at its head; in a stack, the top of each part
owes it). What changes is what chantier shows (owed-gate-Q1, « L'affichage »): chantier says the
local long gate is still owed until it has really run at that head, and never shows `passed` for a
run that did not hold what the head now holds.

Two faults of batch-33 it ends (intake):

- A stack top whose pass was only carried from a head without the CR below was shown `passed`, and
  the stack-ready ask went out on it (ask A-19; CR-571).
- Drivers handed back `--no-gate`, citing the pipeline job, for CRs that owed the local run; CR-571
  was taken back for a second Driver, CR-566 merged with no local Windows run.

## Words

- **Run**: a `gate` event that passed, at a head (`core/heads.py`, `gate_passed`). In chantier the
  `gate` command runs the project's long gate on this machine: every pass the record holds is a
  local run.
- **Carry**: the `carry` event `ship` records when the pass judged at an older head carries to the
  shipped head by the patch-id proof of `commands/crs.py`, `carry_check` (the CR's own commits,
  same exact patch-ids, in order). Its `gate_from` key names the head the run really happened at
  (the origin of a chain of carries).
- **Across**: the CRs of the batch, other than the CR itself and not ended (not merged, done,
  cancelled or abandoned), whose branch's remote tip is an ancestor of the shipped head and not an
  ancestor of the `gate_from` head: what now sits under the head that the run did not hold.
- **A CR above it in the stack**: in a `stack` batch, a change CR of the chain above this CR in
  the same part (`stack_parts.py`, `parts`); a CR that is its part's top (`part_tops`) has none.
  In a parallel or series batch, no CR has one.

## What changes

### 1. `ship` records what a carried pass crossed

`commands/carry.py`, `ship_carry`: when the pass carries (the `gate_from` key is set), compute the
CRs across (above) in the CR's worktree, read-only git (`merge-base --is-ancestor`, as `_ancestor`
does), and record them on the `carry` event as `gate_across: [<cr id>, ...]`, in chain order for a
stack, else in the record's order; the key is absent when none. The verdict's carry
(`verdict_from`) is unchanged: a verdict judges the CR's own diff.

The `carried:` line `ship` prints (`_lines`) gains, when the list is not empty:
`carried: long gate from <sha7> (clean rebase onto <branch>); local run owed at <head7>: <cr>,
<cr> below since <sha7>` (the tail's exact words are the Coder's, held by the tests, as long as
it names the origin head, the shipped head and the CRs across). The carry itself is still
recorded: `handback`'s refusal of a head with no pass (`driver_checks.py`, `_gate_missing`) keeps
accepting it; nothing new is refused (« L'affichage »).

A `carry` event written before this change has no `gate_across` key and reads as today.

### 2. One view of the gate: `status/gate.py`

`gate_view`: a CR whose head's pass is a carry with `gate_across` (from `carry_at(mine, c.head,
"gate_from")`, or the ready hand-back's `gate_from` when the hand-back was on such a carry) gets
the state `carried`, as today, plus a key `owed_across: [<cr>...]` (empty list otherwise, on every
`gate` object). `gate_text` for it: `carried from <sha7>; local run owed (across <cr>, <cr>)`.

Every surface reads this object (`chantier status`, STATUS.md, STATUS.json, the pane, the web
board, `batch_status_rows.py`), so each says the same words.

### 3. `status`: the `handed back:` line and the owed list

`status/ready_line.py`:

- `_result`: a carried pass with `owed_across` reads `not run (carried from <sha7> across <cr>,
  <cr>)`, never `passed`.
- `gate_owed`: such a CR counts as open, like `OPEN_GATE`, so `owed()` adds
  `its long gate passes at <head7> (<who>)` to `owed before the merge:`, and the batch line's
  owers (line 186) name it.

### 4. `next`

`status/advice.py`, `_gated`: a head whose only pass is a carry with `gate_across` is not gated,
so `next <cr> --lease <n>` advises the gate step at the head, and the steering session's due list
(`next --epoch`) shows the gate owed through `gate_owed`. The other `next:` lines (printed by
`round`, `gate`, `push`, `ship`, `verdict`, `handback`, `order ...`) read the same function and
follow.

### 5. `judge` and its local gate clause

`status/judge_words.py`, `local_gate_clause`: a carry with `gate_across` gives
`local gate <cr> at <sha7>: not run (carried from <sha7> across <cr>, <cr>)`, never
`passed (carried ...)`. A carry with none keeps `passed (carried from <sha7>)`.

The stack's clauses (`commands/judge.py`, `_no_ask`, one per part's top) follow, so the
stack-ready ask of A-19 would have carried `not run`.

### 6. `--no-gate` on a CR that owes the local run: `handback` and `judge` say it

When the project's `chantier.yaml` names a long gate (`playbook/long_gate.py`,
`load_long_gate(repo).commands` not empty), a CR handed back ready with `--no-gate "<reason>"`
and with no CR above it in the stack (Words):

- `handback` (`commands/driver.py`, the lines after the hand-back is recorded) adds one line:
  `owed: local gate <cr> at <head7>: not run; --no-gate (<reason>) does not stand for a local run
  the project's rules ask (help local-gate)`. The hand-back is recorded as today; nothing is
  refused.
- `judge <cr>` adds the clause `local gate <cr> at <head7>: not run (handed back --no-gate)` after
  `no long gate: <reason>`, with or without `--local-gate`; with `--local-gate` it is printed once.

A CR with a CR above it in the stack gets neither line: its part's top owes the run. A CR handed
back with no PR (`no_pr.findings_ready`) gets neither: nothing is delivered. `status` keeps
`exempt: <reason>` for the gate column (the record of the hand-back), unchanged.

### 7. Cards

The cards that let a carried pass stand for the local run say it only of a carry with no CR
across:

- `skills/chantier/references/topics/conflicts-local-gate.md`, third bullet: "unless a pass or a
  carried pass is there" becomes "unless a pass, or a carried pass whose `carried:` line names no
  CR below since, is there".
- `skills/chantier/references/topics/stack-gate.md` and `stack-gate-t3code.md`, first bullet: "a
  head with a pass or a `carried:` is not run again" gets the same restriction.
- `skills/chantier/references/topics/local-gate.md`, second bullet: "holds no passed or carried
  long gate at its head" becomes "holds no pass at its head, or only a carried one that names CRs
  across (`status`: `not run (carried from … across …)`)".

The help topics' size figures in
`tests/test_help_topics.py` (and any brief figure a card change moves) are set again.

### 8. Web client

`clients/web/js/model/gate.js` and the i18n files (`en.js`, `fr.js`, key next to `gate.carried`)
show `owed_across` the way `gate_text` does (English: `carried from {head}; local run owed (across
{crs})`). The change reads `clients/web/DESIGN.md` first and keeps it true (AGENTS.md); a
screenshot of the gate cell before and after goes in the PR
(`.agents/guidelines/screenshots.guidelines.md`).

## Out of scope

- The rule itself (AGENTS.md "Windows coverage"), the pipeline's `just scenario (ubuntu-latest)`
  job, and which CRs a rule exempts (docs only, eval kit only).
- Any new refusal: `handback`, `ship`, `asks`, `judge --record` refuse nothing they accept today.
- The verdict's carry.
- A carry whose base moved with no CR of the batch across (a clean rebase onto a newer default
  branch, a CR merged below): unchanged, pending question 1.
- Who runs the owed gate and when (the cards' `take` notes, the stack driver's top run): unchanged
  but for the carry restriction of 7.

## Evidence

In-process tests on prepared states (`skills/chantier/scripts/cli/tests/`), parametrized, few:

- `test_carry_ship.py` / `test_carry_restack.py`: a stack of two CRs, the top passed at head A
  on a base without CR-x; CR-x inserted below, the top restacked cleanly, `ship` → the `carry`
  event holds `gate_across: ["CR-x"]` and the `carried:` line names CR-x and both heads. Same
  restack with no new CR below → no `gate_across` key, line as today.
- `test_gate_view.py`: a carry with `gate_across` → state `carried`, `owed_across` set, text
  `carried from <sha7>; local run owed (across CR-x)`; without → as today; an old `carry` event
  with no key → as today.
- `test_ready_line.py`: the `handed back:` line reads `not run (carried from … across CR-x)` and
  `owed before the merge: its long gate passes at <head7> (…)`.
- `test_next_advice.py`: `next <cr> --lease` advises the gate at the head for such a carry.
- `test_judge.py`: `local gate <top> at <sha7>: not run (carried from … across CR-x)` in the stack
  facts (the A-19 case); `--no-gate` on a parallel CR with a long gate named → the clause without
  `--local-gate`, once with it; on a CR with a CR above it in the stack → no clause; on a no-PR CR
  → no clause; with no long gate in `chantier.yaml` → no clause.
- A `handback --no-gate` test (where the hand-back's tests live, `test_cli_units.py` or its
  neighbour) for the `owed:` line, its absence for a CR with a CR above it, and that the hand-back
  is still recorded (exit 0).
- `test_help_topics.py` reads the shipped cards at the head under test (no copy) for the new
  words of 7, and their size figures.
- `just test` within its time budget (AGENTS.md: at most 30 s above 18.5 s); the change touches the
  CLI and the cards, so the long gate `scenario` passes (the pipeline's ubuntu job at the PR's head
  and, before the PR is called ready, the local run, AGENTS.md).

## Questions for the Chief of Staff

1. "Until it has really run" (owed-gate-Q1) read literally covers every carry, including a clean
   rebase onto a newer default branch with no batch CR below (a parallel CR after another merged):
   the head then also holds code the run did not. This specification limits the owed display to a
   carry across a CR of the batch, as the intake asks. Should every carried pass read `not run` for
   the local gate, or only one across a CR below?
2. "Across" also counts a CR below that was already there at the run but whose tip has moved since
   (new commits below, then a clean restack of the top). Is that meant, or only a CR that was not
   below at all?
3. Section 6 prints the `--no-gate` line whenever `chantier.yaml` names a long gate, since the CLI
   does not read the project's rules: a CR the rules exempt (docs only) gets it too, worded
   "the project's rules ask". Is that acceptable, or should it print only under `judge
   --local-gate` and a new `handback` flag the steering session passes?
