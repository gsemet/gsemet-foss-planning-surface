# Spec critic, round 1 (2026-12-02)

Checked against origin/main fd348eb2 of chantier, the batch-33 state (`4-batch/batch.json`,
`events.jsonl`, `brief.md`) and the batch-33 CRs' specifications. `test_brief_bytes.py` was run on
an export of origin/main.

## Blocking

1. **Intent.** S1, S2, S4, S9 and the host matrix. The owner asked for "un settings qui permette de
   placer un autocompact autour de 300K ... configurable par l'utilisateur" (Answers 10 and 12). As
   specified, `context.autocompact` moves no compaction on any host. On Claude Code the plugin's
   Drivers compact at the `autoCompactWindow: 300000` in their agent files, and S2 says a user value
   "does not reach the plugin's Drivers" (W2 only reports it). On Copilot and T3 Code chantier sets
   no window. The only host the value would act on ("measures but cannot compact") does not exist.
   So the user's setting changes a printed figure and a warning, not when a Driver compacts. The S4
   line would even print the user's value as "autocompact <a> (<host> compacts)" while the Driver
   compacts at 300000. CR-540's configure question wakes on this key (S8) and would ask the user to
   set a value that has no effect. This touches behaviour.
   Draft question: "The autocompact setting cannot reach the plugin's Drivers on Claude Code. What
   should a changed value do?"
   - (a, recommended) Ship it with its limit stated: the value is the documented default, it acts
     only through the user's own Driver agent (`agent:` key) and the `does not compact` rule, and
     the board, `playbook --context` and the configure question say so next to the field.
   - (b) The CLI or `just` writes the four Driver agent files' window from the shipped value at build
     time, so the shipped default stays the one place; a user value still needs the user's agent.
   - (c) Keep only the maximum as a setting; the autocompact stays a fixed property of the agent
     files and is listed read-only.

2. **Intent and inconsistency.** S6: "a QA order records no agent, so its context cannot be read".
   This is false. `agents set O-k` records the QA Driver's agent (`commands/agents.py` lines 32 to 35
   and 57), and `activity.py` line 68 reads `o.agent` for an open QA order. Answer 12 ruled that the
   QA Driver uses "the same two settings" (context-limits-Q7). The spec drops the maximum for it on
   that false premise. The real gap is that the QA Driver runs no command that prints the `context:`
   line (`round`, `note` and `phase` are commands of a CR). This touches behaviour.
   Draft question: "The QA Driver has a recorded agent but no `context:` line. Should its maximum
   apply?"
   - (a, recommended) Yes: one QA command it already runs (`lease O-k renew`, at each wake) prints
     the `context:` line, and its card gets the same one-clause rule.
   - (b) No: S6 stays, its reason is corrected to "no command prints it", and the gap is stated
     against Answer 12.

3. **Inconsistency.** S12 and "Gates" say the CR "becomes the top of the stack, below CR-524", and
   the long-gate waiver moves to it. But `order after CR-532, CR-533, CR-535, CR-541, CR-542` leaves
   out two CRs of batch-33 that are `ready` and not merged:
   - CR-529, which shares `release-driver.md` (the spec's own overlap table lists it);
   - CR-534, which shares `run_scenario.py`.
   Neither is upstream of CR-541 in the `after` chain (CR-529 has none; CR-534 is after CR-530).
   CR-542 is redundant: CR-541 already waits on CR-546, which waits on CR-545, CR-544, CR-543 and
   then CR-542. CR-543 to CR-546 are not in the overlap table; all of them edit `AGENTS.md`, and
   CR-543 also edits `topics.json`. Also, "CR-516, 517, 527, 528 and 531 merged" leaves out CR-530,
   merged too (O-67). Does not touch behaviour.
   Fix: `order after <cr> CR-529, CR-532, CR-533, CR-534, CR-535, CR-541`; add CR-543 to CR-546 to
   the overlap table (`AGENTS.md`, `topics.json`); add CR-530 to the merged list.

## Non-blocking

4. **Intent.** S5 says the `context:` line is measured "at a worker's reply" by `note`. But `note`
   measures at every note a Driver writes, not only after a worker's reply. In batch-33, 101 notes
   are by Drivers, including "worktree rebased", "before first push" and "disclosure". Dropping
   `phase` (61) cuts about 35% of the measures, so "less often" holds, but Answer 12's three points
   are not what is built. The release Driver loses its main measuring point: its card runs `phase`
   before each step, and `note` only now and then. So its maximum is checked rarely. This touches
   behaviour.
   Draft question: "Measure at `note` always, or only at the notes of Answer 12's points?"
   - (a, recommended) Keep `note` always and accept it; say in S5 that the release Driver is
     measured only at its notes.
   - (b) `note` measures only on `r<n> ... done`, `... approved`, `FIX-REQUIRED` and `closing:`
     notes; `phase release` keeps the line for the release Driver.

5. **Claim.** Risk: "If it never compacts, the maximum ends the Driver at 400,000 by a hand-back."
   The Drivers run `claude-sonnet-5-5` (`agents/cr-driver.md` line 4). The proof page measured
   compaction at about 165k to 170k with a window of 300000 and reads it as a 200,000 cap
   (`docs/proofs/claude-code.md`, `compact`). If the cap is the model's window, a Driver that does
   not compact hits the window before 400,000, and the safety net never fires. Does not touch
   behaviour (the gap is accepted by Answer 12). Fix: state in Risk and in the known gap that both
   defaults may be above the Drivers' model window, so the maximum may not be reachable.

6. **Claim.** The new CR Driver bullet says "after a compaction, read this brief again whole". It
   relies on a subagent noticing its own compaction. The `reload-after-compact` row says the mod
   "leaves a subagent's own compaction alone", and Answer 10 listed this as not proved. The spec's
   known gaps do not name it. Does not touch behaviour. Fix: add it to the known gaps and to the PR
   body's unproved list.

7. **Inconsistency.** The section 3 acceptance (`git grep` for 115,000 and 130,000 on `docs/` and
   `evals/` returns nothing) cannot pass without rewriting history: `docs/release-notes/
   2026-11-15-v0.10.0/release-notes.md` line 137 and `evals/results/claims-v0.10.0.md` line 85
   carry 130,000. Fix: exclude `docs/release-notes/` and `evals/results/`.

8. **Inconsistency.** The release Driver row of section 3 replaces line 13 with one sentence. Line
   13 also carries "Never say `context:` otherwise ...", "`context: not measured`: go on" and "Never
   take a large output whole". Fix: say that only the figure clause is replaced and the rest of the
   line stays.

9. **Inconsistency.** S2: "The ten other plugin agents keep 200000; `board-griller.md` keeps none."
   `agents/` has 14 files: the four Drivers, nine others with 200000, and `board-griller.md` with
   none. Fix: "the nine other plugin agents".

10. **Inconsistency.** `test_cli_runs.py` line 119 asserts the exact `context: not measured (no
    agent recorded)` line, which S4 changes. The acceptance evidence lists the scenario lines but
    not this test. Fix: name it in the unit list.

11. **Inconsistency.** W2 fires on Claude Code whenever `context.autocompact` differs from the agent
    files, even when the user's own Driver agent (`agent:` key) carries the value. That is the case
    S2 recommends. Fix: W2 only when a Driver role uses the plugin's agent. This falls away if
    finding 1 is settled by (c).

12. **Inconsistency.** S3 freezes the limits at `take`. CR-538 states the pattern "read live, never
    frozen" for `limits` and `events` under `playbook --batch`. That is acceptable, since
    context-limits-Q8 asks for it, but the overlap row for CR-538 does not say so. Fix: one sentence
    in the CR-538 row that `playbook --context` reads live and the `context:` line uses the values
    of the take.

## Checked, no finding

- The owner's rules:
  - two settings, 300,000 and 400,000, configurable: S1 and S2, with the reservation of finding 1;
  - 115,000 and 130,000 removed: section 3 (the cards, `topics.json` line 334, `closing.md`,
    `lost-context.md`, scenario lines 7202 to 7204);
  - measured less often: S5;
  - the floor: the Driver ends itself, and the steering session stops nothing.
- `BRIEF_BYTES` at origin/main. Measured against the figures:
  - cr-driver: 11,106 of 11,200;
  - release-driver: 10,512 of 10,600;
  - stack-driver: 10,326 of 10,400;
  - qa-driver: 6,300 of 6,300.

  Every edit of section 3 shortens its card. A draft of the merged CR Driver bullet that keeps the
  "never say" and "not measured" clauses is 448 bytes, against 465 for lines 14 and 15. The edit of
  line 33 removes about 25 more. Nothing is added to `qa-driver.md`, which has no margin. The cards
  stay within the figures, including CR-520's lowered ones (the measure rounded up to the next 100).
- The line numbers cited are right at fd348eb2:
  - `driver.py`: `take` at 170, `context_line` at 246;
  - `driver_notes.py`: `note` at 42, `phase` at 70;
  - `delivery.py` line 297;
  - `config.py` `_KEYED` at 323 to 331;
  - `audit.py` lines 91 and 621;
  - `run_scenario.py` lines 1349, 7000 to 7021 and 7202 to 7204;
  - `AGENTS.md` lines 84 and 102;
  - `server-api.md` line 120;
  - `web-board.md` line 126.
- The batch-33 event counts match the snapshot (now: note 101, phase 61, round 18, handback 13,
  none for context).