# Answers

Owner order (2026-12-02): « Corriges et refait un run. Il faut un support nickel de t3code ». Standing: no questions; every open point below is decided with the cautious default, taken for the owner.

- Q1 Scope: the three points. `conflict_cut` still voids a verdict at the first ship after a resolved rebase (the safe default); the idempotence rule only stops a second `--conflict` ship at the same head from voiding again.
- Q2 The "owed" line names the missing verdict by head (seven characters); a carry that git proves by exact patch-ids still covers the head and lists nothing.
- Q3 Nothing is auto-run (no auto verdict); the CLI advises, the steering session judges.
- Q4 Tests: parametrized on a prepared state (verdict at old head + restack, with and without a carry).

Grilled enough: yes.
- Q5 (taken for the owner) The new `owed()` item reads `no verdict VERIFIED at <head7>`, no suffix.
- Q6 (taken for the owner) The verdict test stays as `handback`'s (not cut-aware at the same head); run 6's case is a new head and is caught.
- Q7 (taken for the owner) A second `--conflict` ship at the same head prints no extra line.
