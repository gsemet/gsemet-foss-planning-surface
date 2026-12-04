# Fold a Driver's note, phase and lease calls into other commands

Fold a Driver's bookkeeping calls into the commands it already runs.

Measured (cost study, 2026-12-03, run 8): of a CR Driver's 61 model calls, 7.6 are `note`, 6.8 `phase`, 5 `help`, 5 `brief`, 4.4 `lease`. Each is a model call that reads the whole context again ($0.02 to $0.03). Estimated saving: 3 to 6 % of a batch.

Scope: record the phase and renew the lease inside the commands that already run; let one command carry a note. The record keeps the same facts.

Done when a CR Driver of the batch's closing eval runs under 25 chantier commands and about 40 model calls.
