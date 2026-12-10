# Spec critic findings (2026-12-10)

1. **intent** — §6 and Words, "A CR above it in the stack" (spec lines 30-32, 103). Touches behaviour.
   - Evidence: the intake says "unless a CR stands above it in a *forge* stack". The retro point it comes from (`5-archives/batches/batch-33.md:118`) names the fault as CRs "to stack above" that never did (CR-566). The spec reads the record's chain (`stack_parts.parts`), so a CR planned above but never stacked still silences the line.
   - Draft question: "When does a CR above take over the local run from a `--no-gate` CR?"
     1. (recommended) Only when a CR above has a PR stacked on it, as the record last read it.
     2. Whenever the batch's chain plans a CR above (the spec as written).
     3. Only when the CR above is itself handed back ready.

2. **inconsistency** — §2 to §5 against §6 and AGENTS.md "Windows coverage". Touches behaviour.
   - Evidence: the carried-across display applies to every CR. A non-top CR of a stack would read `local run owed`, count in `owed before the merge:` and get the gate step from `next`. AGENTS.md says only each part's top owes the run, and §6 itself says "its part's top owes the run".
   - Under the reading of the spec's question 2, each round on a low CR would make every CR above owe a full run.
   - Draft question: "Which CRs read `not run … owed` after a carry across a CR below?"
     1. (recommended) Only a CR with no CR above it (each part's top; every CR in parallel or series); the others keep `carried from`, with the CRs across named.
     2. Every CR, as written.

3. **intent** — §1 to §5, any project. Touches behaviour.
   - Evidence: the retro point (`batch-33.md:113`) is conditional: "when a project rule asks the top a local run". The spec applies it to every project with a long gate. `conflicts.md:3` tells every project's Driver that a clean rebase needs "no long gate".
   - The spec's question 3 raises this for §6 only.
   - Draft question: "For a project with no local-run rule, does a carry across a CR below read owed?"
     1. (recommended) Yes, everywhere: the pass did not hold that code, whatever the rules; the words drop "local".
     2. Only where the steering session says the rule exists (as `judge --local-gate` does today).
     3. Say `carried across <cr>` everywhere, and count it owed only in case 2.

4. **inconsistency** — §4, "the due list (`next --epoch`) shows the gate owed through `gate_owed`". Touches behaviour.
   - Evidence: `status/due.py` never reads `gate_owed`; only `ready_line.py` does (`owed()`, `batch_line`). As written, `next --epoch` gains nothing, though the intake asks that `next` say it.
   - Draft question: "What does the steering session's due list say for a ready CR whose pass is carried across?"
     1. (recommended) One due item naming the CR, the head and the CRs across, pointing at the existing take-back (`help local-gate`).
     2. Nothing new there; the `handed back:` and `batch:` lines carry it.

5. **inconsistency** — §1, `ship_carry` only. Touches behaviour.
   - Evidence: `handback` proves a carry itself when no `carry` event stands at the head (`commands/driver_checks.py:211-213`, `_gate_missing` returns the origin). It records `gate_from` on the hand-back event with no `gate_across`. §2 reads "the ready hand-back's `gate_from` when the hand-back was on such a carry", but nothing records that. Such a hand-back keeps `passed (carried from …)`.
   - Fix: §1 also covers the carry `handback` proves, with the same `gate_across` on its event.

6. **intent** — Goal, "never shows `passed` for a run that did not hold what the head now holds"; surfaces not named. Touches behaviour.
   - `commands/facts.py:323-324`: the Driver's box `[x] long gate passed carried from …`.
   - `commands/driver.py:360-364`: the hand-back line `long gate carried from <sha7> (clean rebase onto …)`.
   - `status/gate.py:87` `event_step` and `status/steps.py:48-53`: the "Long gate" step `carried from <sha7>` in STATUS.md.
   - `status/steps.py:15` `_carried_note`.
   - Fix: add these four to "What changes" with the same words, or list them under Out of scope with the reason.

7. **inconsistency** — §7, the card list is short. Does not touch behaviour. These cards would contradict `next` after the change:
   - `topics/conflicts.md:3`: "a clean rebase … no long gate".
   - `topics/retake.md:6`: "A clean rebase: no long gate".
   - `topics/stack-record.md:4-5`: "Clean restack: no gate"; "judged … or a `carried:` line".
   - `status-layout.md:18`: the list of gate words to copy.
   - `topics/local-gate.md` bullet 4: the ask "goes only with `passed`".
   - `docs/gates.md:16`.
   - Fix: add them to §7 with the same restriction; `scenario/README.md:379` follows finding 8.

8. **inconsistency** — Evidence, against the scenario. Does not touch behaviour (follows the spec's question 2).
   - Evidence: `scenario/run_scenario.py` (unit gates, about 7836-7910; `scenario/README.md:379`) asserts "a restack of a ready CR carries again" and "CR-316's shape, a restack onto a rewritten branch of the CR under it, carries", with `carried from`, the `[x]` boxes and no new gate. `test_carry_restack.py:41` has the case "A moved on". Under "Across" as worded, these cases become owed.
   - Fix: Evidence names the scenario's gates unit and `test_carry_restack.py`'s moved-base cases as updated, per the answer to question 2.

9. **inconsistency** — §6, against the cards and the project's rules. Touches behaviour; it widens the spec's question 3 and does not answer it.
   - `topics/local-gate.md:7`: "With no such rule, no clause". §6 puts the clause in every `judge` ask without `--local-gate`.
   - `topics/long-gate.md`: `--no-gate` "holds" when the rules exempt the CR. §6 prints "does not stand for a local run the project's rules ask" on it.
   - `topics/conflicts-local-gate.md:7`: "A release driver runs no local gate for this rule". §6 does not exclude a release CR.
   - AGENTS.md's `judge` paragraph says "from the record only"; §6 makes it read `chantier.yaml`.
   - Draft question (replaces question 3): "When do `handback` and `judge` print the `--no-gate` owed line?"
     1. (recommended) Only when the steering session says the rule exists (`judge --local-gate`; the hand-back line worded as a reminder, "if the project's rules ask a local run"); never for a release CR.
     2. Whenever `chantier.yaml` names a long gate, release CRs excluded, the cards and AGENTS.md's `judge` sentence changed to match.
     3. As 2, with words that claim no rule ("no local run recorded").

10. **inconsistency** — §6, last sentence, "`status` keeps `exempt: <reason>` … unchanged". Touches behaviour.
    - Evidence: `judge` prints the ask and the `handed back:` line together (`commands/judge.py:124`). The ask would say `local gate … not run`. The line under it would say `long gate …: exempt: <reason>` with nothing in `owed before the merge:`, and the `batch:` line would say `long gate owed: none`.
    - Draft question: "Does a `--no-gate` hand-back that owes the local run also count in `status`'s owed lists?"
      1. (recommended) Yes: `owed before the merge:` and `long gate owed:` name it; the gate column keeps `exempt: <reason>`.
      2. No: `handback` and `judge` only, as the intake lists.

11. **intent** — Words, "Across", when a head cannot be read. Touches behaviour.
    - Evidence: `gate_from` is the origin of a chain of carries. `carry_check` reads only the latest carried head (`crs.py:247`, `g.head`), never the origin. After several restacks the origin may be unreadable in the worktree. The spec does not say what is shown then; an empty list would read `passed`, against "owed until it has really run".
    - Draft question: "When git cannot tell what a carried pass crossed, what is shown?"
      1. (recommended) Owed, saying it could not be read.
      2. As today (`carried from`), with an `off:` line at `ship`.

12. **bundle** — §1-5 and §8 against §6. Does not touch behaviour.
    - Evidence: two faults and two mechanisms. The carry across is a new event key and one gate view. The `--no-gate` line is two printed lines read from the configuration. The open points of §6 (findings 1, 9, 10) do not bear on the carry part.
    - Draft question: "Split the CR?"
      1. (recommended) Two CRs: the carried pass (§1-5, its cards, §8), and the `--no-gate` owed line (§6, the `local-gate.md` bullets).
      2. Three: the web client (§8) alone as well, for its screenshots and `DESIGN.md`.
      3. One CR, as written.

13. **inconsistency** — §7, last sentence. Does not touch behaviour.
    - Evidence: `tests/test_help_topics.py` does not exist at the root; the file is `skills/chantier/scripts/cli/tests/test_help_topics.py`, as Evidence says.
    - Fix: correct the path in §7.

Not checked: the batch-33 `events.jsonl` lines the intake cites (3399, 3405, 3490-3494). The archive holds only `batch-33.md` and `batch-33.json`, so I read the retro points there.
