# CR-578 restack onto CR-576

Old head b6c5fce0 on base 1e2d475; new base 71600ca5; new head c76ed4c6. Not pushed.

## Conflicted hunks (commit 97fcbb6b, now 6d36170a)

1. `skills/chantier/references/foreman.md`, "Starting Drivers": kept this CR's cut ("never edit or cut it") and CR-576's "agent, model and effort".
2. `skills/chantier/references/stack-driver.md`, "Start each worker": kept CR-576's "agent, model and effort" and "(no effort: `host effort-at-start`)", with this CR's cut ("never edit, cut (no `head`) or rebuild it").

The second commit (b6c5fce0, now c76ed4c6) applied unchanged (`git range-diff`: `=`). No BOM added.

## Fast gate

`just check` at c76ed4c6: pass (exit 0; 3822 passed, 39 skipped; release notes ok).

## Not run here

`just eval-dry-run` and the long gate `scenario`: the earlier results are for b6c5fce0, not this head. The card byte figures in the PR body were measured on the old base.
