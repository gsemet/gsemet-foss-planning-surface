# Spec critic's findings on 03-change-spec.md (2026-12-15), to apply

Apply every finding below; the four marked QUESTION are decided in 02-answers.md (Q15 to Q18). No
other question to the user.

1. Clean move before any verdict: `ship` says only that no new inspector is owed and the first verifier
   still is (`driver_checks.py` `_verdict_missing`, `advice.py` `_verified`). Fix the Evidence row.
2. The inspector's approval has nothing to compare against: name the recorded head and base that stand
   for the inspected state (a `ship` event records the base's name, not its SHA, `delivery.py:283`); add
   an Evidence row for the rebase between the approved commit and the first `ship`.
3. QUESTION, decided Q15. The `-U0` patch-id is equal when the same added line sits elsewhere in the
   file (checked in a scratch repo, git 2.56). A move is clean only if the lines kept their place
   relative to the surrounding code; otherwise a delta pass runs.
4. The cards must not drop the long gate: the gate keeps exact patch-ids. The shared sentence says a
   clean move owes no inspector or verifier, and the long gate is owed unless `carried:` names it.
   Check `conflicts.md:3`, `retake.md:6`, `stack-record.md`, `handback-refused.md:4`, `docs/gates.md`, C7.
5. QUESTION, decided Q16. `brief verifier` states the rule and the way out before the work; `verdict`
   matches nothing and prints no message (replaces Q12's `verdict` message; Q12's "words only" stays).
6. QUESTION, decided Q17. An image attached after the single description check: a short verifier pass on
   that image alone (floor rule 8, `topics/pr-images.md`, `topics/pr-extras.md`).
7. QUESTION, decided Q18. A CR taken back for a new round: description checked again once before the next
   ask, on what changed.
8. No git state exists between two rounds (work is committed after all approvals, `cr-path.md:44`):
   drop "a state git can still show"; require a saved copy of the reviewed diff in the CR's work folder,
   with no git write (AGENTS.md: the CLI keeps no git write).
9. `brief verifier` serves three passes (closing description pass, matrix probe, a normal pass): say how
   the brief knows which; exclude the description pass and the probe from the delta block; when the
   previous judgment is a probe, name the last `matrix-r<n>.md` (`cr-path.md:45`).
10. Delta after "a round or a move that is not clean": the inspector and the verifier from their second
    pass.
11. Add to section 2's list: `topics/study-pr.md` step 3, `docs/use-cases.md:163`, `evals/SCORECARD.md`
    J8, `evals/quiz/cr-driver/J8-cr-driver-fix-required-body.json`, `tests/test_cr_path.py:41`
    (pins `body re-inspection`), `topics/retake-notes.md` (`folded:`).
12. Write Q11 to Q18 into the Decisions table and their sections; remove the "Questions for the Chief
    of Staff" section and its "See question n" references.
13. The 21 / 10 / 5 figures have no source in `experiments/`: add the counting script and output there,
    or mark them an unreproduced reading.
