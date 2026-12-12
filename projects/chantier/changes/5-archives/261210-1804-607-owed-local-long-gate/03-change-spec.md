# Say a long gate is owed until it has really run

## Goal

The project's rule stays as it is (AGENTS.md, "Windows coverage": before a PR is called ready to
merge, it passes the long gate `scenario` locally at its head; in a stack, the top of each part
owes it). What changes is what chantier shows (owed-gate-Q1, « L'affichage »): chantier says the
long gate is still owed until it has really run at that head, and never shows `passed` for a run
that did not hold what the head now holds. One CR (owed-gate-Q2, « Une seule »).

Two faults of batch-33 it ends (intake):

- A stack top whose pass was only carried from a head without the CR below was shown `passed`, and
  the stack-ready ask went out on it (ask A-19; CR-571).
- Drivers handed back `--no-gate`, citing the pipeline job, for CRs that owed the local run; CR-571
  was taken back for a second Driver, CR-566 merged with no local Windows run.

The carried part applies in every project, whatever its rules (owed-gate-Q3, « Oui, partout »): a
pass carried over code it did not hold reads owed; its words say "run owed", not "local run owed".
The `--no-gate` part speaks of the local run, and only as the steering session says the rule
exists (section 7).

## Words

- **Run**: a `gate` event that passed, at a head (`core/heads.py`, `gate_passed`). The `gate`
  command runs the project's long gate on this machine: every pass the record holds is a run.
- **Carry**: the `carry` event `ship` records, or the `gate_from` key `handback ready` records,
  when the pass judged at an older head carries to the head by the patch-id proof of
  `commands/crs.py`, `carry_check` (the CR's own commits, same exact patch-ids, in order). Its
  `gate_from` names the head the run really happened at (the origin of a chain of carries).
- **Across**: the CRs of the batch, other than the CR itself and not ended (not merged, done,
  cancelled or abandoned), whose branch's remote tip is an ancestor of the carried-to head and not
  an ancestor of the `gate_from` head. This counts a CR that was not below at the run, and a CR
  that was below but whose tip moved since the run (answers, spec writer's question 2). A clean
  rebase with no batch CR across (onto a newer default branch, after a CR merged below) is not
  across and stays carried as today (answers, spec writer's question 1).
- **Not read**: git cannot tell what a carry crossed (the `gate_from` head, or a CR's remote tip,
  cannot be read in the worktree; `merge-base --is-ancestor` exits with neither 0 nor 1). A carry
  not read is shown owed, saying so (answers, finding 11).
- **Owes the run** (for a carry across): a CR with no CR above it, that is each part's top of a
  `stack` batch (`stack_parts.py`, `part_tops`), and every CR of a parallel or series batch
  (answers, finding 2). The other CRs of a stack keep `carried from`, with the CRs across named:
  their part's top owes the run.
- **A PR stacked on it** (for `--no-gate`): a CR above this one in the batch's chain whose PR is
  recorded and whose `pr_base`, as `ship` last read it (`core/records.py`, `CrEntry.pr_base`), is
  this CR's branch (answers, finding 1). Only such a CR takes the local run over from a `--no-gate`
  CR; a CR merely planned above does not.

## What changes

### 1. The carry records what it crossed: `ship` and `handback`

- `commands/carry.py`, `ship_carry`: when the pass carries (`gate_from` set), compute the CRs
  across in the CR's worktree, read-only git (`merge-base --is-ancestor`, as `_ancestor` does, but
  telling exit 1 from an error), and record them on the `carry` event as
  `gate_across: [<cr id>, ...]`, in chain order for a stack, else in the record's order; the key is
  absent when none. When not read, record `gate_across_unread: "<git's words, one line>"`
  instead.
- `commands/driver_checks.py`, `_gate_missing`: when `handback ready` proves the carry itself (no
  `carry` event at the head), the same computation; `GateBasis` gains the two values and
  `event_keys` records them on the `handback` event next to `gate_from` (answers, finding 5). A
  hand-back on a `carry` event copies that event's keys.
- The verdict's carry (`verdict_from`) is unchanged: a verdict judges the CR's own diff.
- Nothing new is refused (« L'affichage »): `handback` accepts the carry as today.
- An event written before this change has neither key and reads as today.

One function computes the list (in `commands/carry.py`, beside `head_base`), and one reads it from
the events (`carry_at(..., "gate_from")`, else the last ready hand-back's keys), for every surface
below.

### 2. The lines `ship` and `handback` print

- `ship`'s `carried:` line (`carry.py`, `_lines`), when the list is not empty or not read:
  `carried: long gate from <sha7> (clean rebase onto <branch>); run owed at <head7>: <cr>, <cr>
  below since <sha7>` for a CR that owes the run; `…; <cr>, <cr> below since <sha7> (<top>'s run
  covers it)` for the others; `…; what it crossed could not be read: <why>; run owed at <head7>`
  when not read. The exact tails are the Coder's, held by the tests, as long as they name the
  origin head, the shipped head and the CRs across.
- `handback`'s hand-back line (`commands/driver.py`, `_record_ready`): `long gate carried from
  <sha7> (clean rebase onto …)` gains the same tail (answers, finding 6).

### 3. One view of the gate: `status/gate.py`

`gate_view`: a CR whose head's pass is a carry keeps the state `carried`, and every `gate` object
gains `owed_across: [<cr>...]` (empty when none) and `across_unread: <why> | null`, plus
`owes_run: true|false` (true for a carry across or not read, on a CR that owes the run, Words).
`gate_text`:

- owes the run, across: `carried from <sha7>; run owed (across <cr>, <cr>)`;
- owes the run, not read: `carried from <sha7>; run owed (what it crossed could not be read)`;
- does not owe it: `carried from <sha7> (across <cr>, <cr>)`.

`event_step` (the "Long gate" step of a hand-back in STATUS.md) and `status/steps.py`,
`_carried_note` (the "Carried" step) say the same words (answers, finding 6). Every surface reads
these (`chantier status`, STATUS.md, STATUS.json, the pane, the web board,
`batch_status_rows.py`), so each says the same words.

### 4. The Driver's facts box

`commands/facts.py` (the `[x] long gate passed carried from …` box): a carry that owes the run
shows `[ ] long gate passed (carried from <sha7>; run owed across <cr>, <cr>)`, or `(…; what it
crossed could not be read)`; a carry across on a CR that does not owe it keeps `[x]` with
`across <cr>` named (answers, finding 6).

### 5. `status`: the `handed back:` line and the owed lists

`status/ready_line.py`:

- `_result`: a carried pass that owes the run reads `not run (carried from <sha7> across <cr>,
  <cr>)` (or `not run (carried from <sha7>; what it crossed could not be read)`), never `passed`.
- `gate_owed`: such a CR counts as open, like `OPEN_GATE`, so `owed()` adds
  `its long gate passes at <head7> (<who>)` to `owed before the merge:`, and the batch line's
  `long gate owed:` names it.
- A `--no-gate` hand-back that owes the local run (section 7's test) is named in
  `owed before the merge:` (`its local run at <head7>, if the project's rules ask one (handed back
  --no-gate)`) and in `long gate owed:`; the gate column keeps `exempt: <reason>` (answers,
  finding 10).

### 6. `next`

- `status/advice.py`, `_gated`: a head whose only pass is a carry that owes the run is not gated,
  so `next <cr> --lease <n>` advises the gate step at the head. The other `next:` lines (printed by
  `round`, `gate`, `push`, `ship`, `verdict`, `handback`, `order ...`) read the same function and
  follow.
- `status/due.py` (the steering session's due list, `next --epoch`): one item per ready CR whose
  carried pass owes the run, naming the CR, the head and the CRs across (or "could not be read"),
  and pointing at the take-back of `help local-gate`, for instance `CR-x long gate owed at
  <head7>: its pass is carried from <sha7> across CR-y; take it back to run it (help local-gate)`
  (answers, finding 4). It takes the place of that CR's `handed back …, no ask yet` item, or of
  the stack's ask item while a part's top owes it (question 1). Through the `state:` line, `status --since` and the steering watcher count
  it like the other items.

### 7. `--no-gate` on a CR that owes the local run: `handback` and `judge`

A CR **owes the local run after `--no-gate`** when it is handed back ready with `--no-gate
"<reason>"`, is not a release CR, has a PR (not `no_pr.findings_ready`), has no PR stacked on it
(Words), and the project's `chantier.yaml` names a long gate (`playbook/long_gate.py`,
`load_long_gate(repo).commands` not empty). One predicate says it, read by `handback`, `judge` and
`status` (section 5). Answers, finding 9:

- `handback` (`commands/driver.py`, after the hand-back is recorded) adds one reminder line:
  `owed: if the project's rules ask a local run, local gate <cr> at <head7>: not run; --no-gate
  (<reason>) does not stand for it (help local-gate)`. The hand-back is recorded as today, exit 0;
  nothing is refused.
- `judge <cr> --local-gate` (the steering session saying the rule exists) words its clause
  `local gate <cr> at <head7>: not run (handed back --no-gate)` after `no long gate: <reason>`,
  once. Without `--local-gate`, no clause (as `help local-gate` says: "With no such rule, no
  clause"); `judge` reads the record only, as AGENTS.md's `judge` paragraph says.
- In a stack batch, `judge --local-gate` today adds one clause per part's top
  (`commands/judge.py`, `_no_ask`); a `--no-gate` CR of the chain that owes the local run by this
  test, and is not a part's top, gets its clause too.

A release CR gets none of these ("A release driver runs no local gate for this rule").

### 8. `judge`'s local gate clause for a carry

`status/judge_words.py`, `local_gate_clause`: a carry that owes the run gives
`local gate <cr> at <sha7>: not run (carried from <sha7> across <cr>, <cr>)` (or `…; what it
crossed could not be read)`), never `passed (carried …)`. A carry with none keeps `passed (carried
from <sha7>)`. The stack's clauses (`commands/judge.py`, `_no_ask`, one per part's top) follow, so
the stack-ready ask of A-19 would have carried `not run`.

### 9. Cards and docs

A carried pass stands for the run only when it crosses no CR (answers, finding 7):

- `skills/chantier/references/topics/conflicts-local-gate.md`, third bullet: "unless a pass or a
  carried pass is there" becomes "unless a pass, or a carried pass whose `carried:` line names no
  CR below since, is there".
- `topics/stack-gate.md` and `topics/stack-gate-t3code.md`, first bullet: "a head with a pass or a
  `carried:` is not run again" gets the same restriction.
- `topics/conflicts.md`, first bullet: a clean rebase needs no long gate "unless `carried:` names a
  CR below since, which owes the run at the top (`next`)".
- `topics/retake.md`, "A clean rebase: no long gate" gets the same restriction.
- `topics/stack-record.md`: "Clean restack: no gate" and "after its proofs or a `carried:` line"
  get it for the part's top.
- `topics/local-gate.md`: second bullet, "holds no passed or carried long gate at its head" becomes
  "holds no pass at its head, or only a carried one that names CRs across (`status`: `not run
  (carried from … across …)`)"; fourth bullet, the ask "goes only with `passed`" (unchanged: a
  carry across now reads `not run`) and the `--no-gate` clause of section 7.
- `references/status-layout.md`, the gate words to copy (line 18) gain
  `carried from abc1234; run owed (across CR-k)`; the "What the batch did not prove" item (line
  70) says a carry across that owes the run is a gap.
- `docs/gates.md`, the long gate paragraph (line 16): a carry across a CR below leaves the run
  owed.

The help topics' size figures in `skills/chantier/scripts/cli/tests/test_help_topics.py` (and any
brief figure a card change moves) are set again (answers, finding 13).

### 10. Web client

`clients/web/js/model/gate.js` and the i18n files (`js/i18n/en.js`, `fr.js`, keys next to
`gate.carried`) show `owed_across`, `across_unread` and `owes_run` the way `gate_text` does
(English: `carried from {head}; run owed (across {crs})`). The change reads `clients/web/DESIGN.md`
first and keeps it true (AGENTS.md); a screenshot of the gate cell before and after goes in the PR
(`.agents/guidelines/screenshots.guidelines.md`).

## Out of scope

- The rule itself (AGENTS.md "Windows coverage"), the pipeline's `just scenario (ubuntu-latest)`
  job, and which CRs a rule exempts (docs only, eval kit only).
- Any new refusal: `handback`, `ship`, `asks`, `judge --record` refuse nothing they accept today.
- The verdict's carry.
- A carry with no batch CR across (a clean rebase onto a newer default branch, a CR merged below):
  unchanged.
- Who runs the owed gate and when (the cards' `take` notes, the stack driver's top run): unchanged
  but for the carry restriction of section 9.

## Evidence

In-process tests on prepared states (`skills/chantier/scripts/cli/tests/`), parametrized, few:

- `test_carry_ship.py` / `test_carry_restack.py`: a stack, the top passed at head A on a base
  without CR-x; CR-x inserted below, the top restacked cleanly, `ship` → the `carry` event holds
  `gate_across: ["CR-x"]` and the `carried:` line names CR-x and both heads with "run owed". The
  same for a non-top CR → `gate_across` recorded, the tail names the top's run. A restack with no
  batch CR across (onto a moved default branch) → no key, line as today. The moved-base cases of
  `test_carry_restack.py` ("A moved on") gain the `gate_across` they now record (answers, finding
  8). An unreadable origin head → `gate_across_unread`, owed.
- `test_gate_carry.py` or `test_handback_text.py`: `handback ready` proving a carry itself across
  CR-x records `gate_across` on its event and prints the tail.
- `test_gate_view.py`: a carry across on the top → `owes_run`, `owed_across`, the text `carried
  from <sha7>; run owed (across CR-x)`; on a CR below the top → `carried from <sha7> (across
  CR-x)`; not read → owed, saying so; an old event with no key → as today. The STATUS.md steps
  (`event_step`, `_carried_note`) say the same.
- `test_ready_line.py`: the `handed back:` line reads `not run (carried from … across CR-x)`,
  `owed before the merge: its long gate passes at <head7> (…)`, and `long gate owed:` names it; a
  `--no-gate` CR owing the local run is named in both owed lists, its gate column `exempt: …`.
- `test_next_advice.py`: `next <cr> --lease` advises the gate at the head for such a carry;
  `next --epoch` holds the one due item naming the CR, the head and CR-x.
- `test_judge.py`: `local gate <top> at <sha7>: not run (carried from … across CR-x)` in the stack
  facts (the A-19 case); `--no-gate` on a parallel CR, long gate named, with `--local-gate` → the
  clause once, without → none; on a CR with a PR stacked on it → none; on a CR planned above with
  no PR stacked → the clause; on a release CR, a no-PR CR, or with no long gate in
  `chantier.yaml` → none.
- A `handback --no-gate` test (with the hand-back's tests, `test_handback_text.py`) for the
  reminder line, its absence for a CR with a PR stacked on it and for a release CR, and that the
  hand-back is still recorded (exit 0).
- The Driver's facts box (`commands/facts.py`) for a top whose carry is across: `[ ]` with the
  owed words.
- `test_help_topics.py` reads the shipped cards at the head under test (no copy) for the new words
  of section 9, and their size figures.
- `scenario/run_scenario.py`, unit 12g ("CR-316's shape: a pass carries over a restack onto a
  rewritten branch") and the gates unit around it, and `scenario/README.md` line 379: the carry is
  still recorded; where the CR whose base was rewritten owes the run, the assertions read `run
  owed` and the `[ ]` box instead of `[x]`; where it does not, `across <cr>` (answers, finding 8).
- `just test` within its time budget (AGENTS.md: at most 30 s above 18.5 s); the change touches the
  CLI and the cards, so the long gate `scenario` passes (the pipeline's ubuntu job at the PR's head
  and, before the PR is called ready, the local run, AGENTS.md).

## Questions for the Chief of Staff

1. Section 6: when a ready CR's carried pass owes the run, the due list gains its owed item. Should
   that item take the place of the CR's `handed back …, no ask yet` item (`help local-gate`: "no
   ask"), or stand beside it? This specification has it take its place, so the steering session is
   not told both to ask and to take back.
2. Section 7 keeps the condition that the project's `chantier.yaml` names a long gate for the
   `handback` reminder and `status`'s owed lists (a project with no long gate gets no reminder).
   The answers leave it open; is that right?
