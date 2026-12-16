# Verify once: no re-check after a clean rebase, one description check

# Verify once: no re-check after a clean rebase, one description check

## Problem

In batch-35 (33 CRs, $289, all on Sonnet 5.5), workers cost $196 (68%) over 253 sessions, 7.7 per CR. The verifiers alone cost $67 over 88 sessions, as much as the coders ($76, 60 sessions). Measured from the batch's Claude transcripts (2026-12-13 cost study; method and scripts in this CR's `experiments/`):

- About 51 verifier passes were "description only" ($21), and about 34 verifier or inspector passes followed a rebase or a restack the Driver itself called clean ($23). Their findings are almost all wording or figures in `pr-body.md` that went stale when the base moved; 20 of 22 inspections after a move passed, and the other two were stale figures in the PR description. Hardly any found a code defect. Classification by keywords in the first prompt, so it shows the trend, not a case-by-case count.
- Repeat passes (43 inspector passes, $24.5) start cold: they read the specification, the diff and the files again instead of the previous findings and the interdiff.
- Verifiers go beyond their card: they ran `pytest` and `check-changed` again although `verifier.md` says a check owed to the Driver or CI "is not yours to run", and read 462 PNG screenshots, the same image up to 4 times.

## Outcome

- A rebase or restack whose interdiff is empty (`git range-diff` shows no change of the CR's own patches) starts no new inspector or verifier: chantier proves the move clean and records it, and CI at the new head covers the semantics.
- The PR description is checked once, just before the CR is asked as ready to merge, not after each move; the description holds no figure that drifts with the base (or it is produced by a command, not typed).
- A repeat pass (round 2+) receives the previous findings and the interdiff, and judges the delta.
- A verifier runs no check owed to CI or the Driver and opens each image once.
- Quality holds: the frozen 5-CR cost eval passes its audit and judge as run 12 did, with fewer worker sessions per CR and a lower cost; the next real batch tracks rounds per CR, red CI after a skipped pass and fixes after merge.

## Not in scope

- Model changes (Haiku tiering) and lower effort: a separate experiment.
- The fixed context of sessions: the sibling CR on lighter context.
