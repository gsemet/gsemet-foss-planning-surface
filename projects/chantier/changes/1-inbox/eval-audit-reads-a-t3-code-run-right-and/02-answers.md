# Answers

Owner order (2026-12-02): « Corriges et refait un run. Il faut un support nickel de t3code ». Standing: no questions; every open point below is decided with the cautious default, taken for the owner.

- Q1 Scope: exactly the 8 points of the intent, nothing else; the audit's other checks and the scorecard rows keep their meaning.
- Q2 A check that a run cannot satisfy stays a FAIL; nothing is relaxed except the J1 final period, J5 stack merges, J14's reader and the two id readings named. No check is deleted.
- Q3 Stack-merge rule (J5): a merged PR is right when its base is the head branch of another PR of the batch, that PR is merged too, and the chain ends on the default branch in one merge commit set; anything else stays a FAIL.
- Q4 Audit cost call: in-process import of chantier (the audit already imports it), falling back to nothing (no fallback: a CLI that cannot run is a stop).
- Q5 T3 opening budget $30 in the real-foreman runbook table; other campaigns' budgets unchanged.
- Q6 The sandbox repository's workflow file is changed by the eval kit's reset/setup path only, never by hand on the forge.
- Q7 Tests: `just eval-dry-run` and a few parametrized tests on the new readers.

Grilled enough: yes, the owner's order and the run 6 report (PR 536) hold the facts; nothing left to ask.
