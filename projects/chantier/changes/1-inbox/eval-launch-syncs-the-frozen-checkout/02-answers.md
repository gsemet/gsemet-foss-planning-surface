# Answers

Owner order (2026-12-03): « Ok corrige », after the verdict of eval run 7 (failed). Standing: « Stop les questions »; every open point below is decided with the cautious default, taken for the owner.

- Q1 Scope: findings 1 and 11 of run 7. Docs, runbooks and cards only; no CLI code.
- Q2 The launch syncs after the checkout is at the head under test and before the operator starts, and goes on only on a check that exits 0. A process running from that checkout is stopped only on the user's yes, by the session that started it, as `sync-checkout.md` already says; the launcher's board and watchers are started again after.
- Q3 The line about the main checkout says it means chantier's own checkout; a sandbox's checkout is still fast-forwarded (J26).

Destination: running batch batch-33.
Spec critic: no (docs and card wording).

Grilled enough: yes.
- Q4 (taken for the owner) The launch also checks that the build `uvx --from <checkout>` serves is the head under test, and does not start otherwise. Run 7 ran a cached build of `55ae4bba` while the head under test was `36f7d4b`.
- Q5 (taken for the owner) The run 7 report gets a correction note: its CLI was that stale build, so the run exercised none of the CLI changes after `55ae4bba`.
- Q6 This CR runs after `plugin-mode-uvx-build-stays-stale-when-c` (`order after`).
