# Answers

Owner order (2026-12-03): « Ok corrige », after the verdict of eval run 7 (failed). Standing: « Stop les questions »; every open point below is decided with the cautious default, taken for the owner.

- Q1 Scope: findings 4 and 10 of run 7. Prove first, from the run's record, why `order merged` and `pause` still saw each merged CR's Driver as held after CR-561 (stack batch, T3 delegated tasks).
- Q2 The cleanup keeps its rails: no `--force`; a CR whose Driver has not ended or whose worktree is dirty is kept and named; only merged CRs of the batch; chantier stops no process.
- Q3 A second `order merged` on a CR already merged says so, exits 0 and records nothing: no order, no event.
- Q4 The test builds the run's record shape (stack batch on T3 Code, Drivers handed back, then the stack merged) and fails before the fix.

Destination: running batch batch-33.
Spec critic: yes (removes worktrees and branches).

Grilled enough: yes.
- Q5 (taken for the owner) `plugin-mode-uvx-build-stays-stale-when-c` goes into batch-33; the check at launch that the build `uvx` serves is the head under test goes to `eval-launch-syncs-the-frozen-checkout`.
- Q6 (taken for the owner) Yes: each CR filed from run 7 is checked against `main` before it is built.
- Q7 (taken for the owner) A release CR's second `order merged` is left out here and filed as its own item.
- Q8 (taken for the owner) Yes: the once-only removal of `merge_done`'s clearing lines is enough proof for the cleanup half.
- Spec critic: no, in place of the yes above (the cleanup is unchanged; the change is that a repeated `order merged` records nothing).
