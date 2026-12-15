Short name: `verify-once`

1. verify-once-Q1: **Filed from the batch-35 cost study.** 2026-12-13, the user, after the study (levers 1 "verify once", 2 "lighter prefix", 3 "Driver context discipline"): "je suis d'accord avec 1 et 2 et 3 aussi. prepare une ou 2 CR en P1." Two CRs, P1: levers 1 and the verifier half of 3 in `verify-once`; levers 2 and the Driver half of 3 in `lighter-context`. Not grilled yet; no specification.
2. verify-once-Q2: **Destination.** 2026-12-15, the user, asked whether the CR goes alone or waits for the cache-warm Griller's measurement study (long commands and cache expiry, a different lever): alone, in the running batch (batch-36). Destination: running batch. The cache-warm Griller's thread was not found to hold an instruction to fold this CR into its study.
3. verify-once-Q3: **Existing carry noted before grilling.** `topics/verifier-delta-matrix.md` and `ship` already carry a clean rebase whose patch-ids are unchanged (a `carry` event, no Verifier). Batch-35 still shows about 34 passes after a move; open: whether the patch-id criterion is too strict (a changed context around the patch) or the Drivers do not rely on it.
4. verify-once-Q4: **Clean-move criterion.** 2026-12-15, the user: a rebase or restack is clean, and starts no inspector or verifier, when `git range-diff` shows no change of the CR's own patches, even if the context around them moved (broader than today's exact patch-ids). No extra rule on files the base touched. CI at the new head covers the semantics.
5. verify-once-Q5: **PR description check.** 2026-12-15, the user: the description is checked once, just before the CR is asked as ready to merge, not after each move. It holds no figure that drifts with the base (commit, file or line counts); a figure that is useful is produced by a command, not typed by hand.
6. verify-once-Q6: **Late drift.** 2026-12-15, the user: if the description drifts after the single check (a late move), no new pass: after a clean move (empty range-diff) with no drifting figure there is nothing to redo; otherwise the Driver corrects the text itself and the CLI notes it. No extra verifier.
7. verify-once-Q7: **Repeat pass.** 2026-12-15, the user: a pass after a real change of the patch (non-empty range-diff, or a round 2+) receives its previous findings and the interdiff, judges only the delta and carries the rest (`carried from <sha7>: <reason>`). It does not read the whole specification again. No size threshold.
8. verify-once-Q8: **Verifier discipline.** 2026-12-15, the user: both. The verifier card says more plainly which checks it never runs (those owed to the Driver or CI) and that each image is opened once; and the CLI guards it: a verifier that runs a check owed to CI or the Driver is told so, with a way out (a single case when the CR changes what the check covers stays allowed, as the card says today).
9. verify-once-Q9: **Proof of quality.** 2026-12-15, the user: the frozen 5-CR cost eval passes its audit and judge as run 12 did, with fewer worker sessions per CR and a lower cost; the next real batch tracks rounds per CR, red CI after a skipped pass and fixes after merge. No numeric target.
10. verify-once-Q10: **Grilled enough.** 2026-12-15, the user, after the full restatement (Q2 destination, Q4 range-diff criterion, Q5 to Q6 description, Q7 delta pass, Q8 verifier discipline, Q9 proof): yes, final. Destination: running batch (batch-36).

Chief of Staff's decisions on the spec-writer's four questions (user not asked; the writer's recommendations kept, one narrowed), 2026-12-15:
- Q11: the inspector stops auditing `pr-body.md` on each round; it is checked once before ready-to-merge (Q5 read literally).
- Q12: `brief verifier` lists the checks that are not the verifier's own, and `verdict` prints the message when `verify.md` cites one; the list is the rule in words only, no new key in `chantier.yaml`.
- Q13: a `NOT VERIFIED` on the single description check: the Driver fixes the text, then one short pass judges only the failed items.
- Q14: "as run 12 did" means the frozen 5-CR eval must pass its whole audit, J6 included.
Spec critic: runs (changes two roles' contracts and their cards, costly if wrong).

Spec critic's findings, the user's answer "ok" to the four recommendations, 2026-12-15:
- Q15: a move with the same added lines elsewhere in the file is clean only if the lines kept their place relative to the surrounding code; otherwise a delta pass runs.
- Q16: `brief verifier` states the rule (a check that is not the verifier's own) and the way out before the work; `verdict` matches nothing and prints no message. This replaces the `verdict` message of Q12.
- Q17: an image attached after the single description check gets a short verifier pass on that image alone.
- Q18: a CR taken back for a new round has its description checked again once before the next ask, on what changed.
The other findings (inconsistencies, files to list, Q11-Q14 and Q15-Q18 written into the decisions table and sections, the questions section removed, the 21/10/5 figures sourced or marked unreproduced) are applied by the spec-writer with no question.
