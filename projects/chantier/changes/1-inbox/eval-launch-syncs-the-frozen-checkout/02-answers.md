# Answers

Owner order (2026-12-03): « Ok corrige », after the verdict of eval run 7 (failed). Standing: « Stop les questions »; every open point below is decided with the cautious default, taken for the owner.

- Q1 Scope: findings 1 and 11 of run 7. Docs, runbooks and cards only; no CLI code.
- Q2 The launch syncs after the checkout is at the head under test and before the operator starts, and goes on only on a check that exits 0. A process running from that checkout is stopped only on the user's yes, by the session that started it, as `sync-checkout.md` already says; the launcher's board and watchers are started again after.
- Q3 The line about the main checkout says it means chantier's own checkout; a sandbox's checkout is still fast-forwarded (J26).

Destination: running batch batch-33.
Spec critic: no (docs and card wording).

Grilled enough: yes.
