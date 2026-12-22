# Answers

Destination: running batch batch-16.
The owner (2026-12-22, Chief of Staff session), verbatim: "`cyber-medium-2` et `cyber-medium-3` => oui si pas d'impact utilisateur on fait"
Rule: no behaviour change the user can see. A finding whose fix would change one is left out and reported, with the reason.
The report and the rules of cyber-analysis are in intake/.

Chief of Staff (2026-12-22), by the owner's rule "no user impact", on the specification's open questions:

1. Glob classes starting with `]`: closing them would change which documents such a pattern lists, so that part stays out and the pull request reports it. The owner is asked in the morning.
2. Neighbouring slow scans absent from the report (`<details>`, `<kbd>`, `<div `, colour `<span>`): not in this CR. The owner decides in the morning whether they become an item.

Spec critic: due (rewrites of rendering scans across several areas).

The owner (2026-12-22), replacing the two rulings above:

1. Glob classes starting with `]`: fix it in this CR; such a pattern matches nothing. The behaviour change is accepted for these patterns only, and `5e9de338` is then fully closed.
2. The neighbouring slow scans (unclosed `<details>`, `<kbd>`, repeated `<div `, and the colour `<span>` scan of the same shape, to be measured): add them to this CR, with identical output.

Critic's findings (2026-12-22), Chief of Staff: apply 1, 3, 4 and 5 in the light of the owner's two answers above (for 5, drop the perf-kpi item and keep the per-finding times). Finding 2 is settled by those answers. Finding 6 (split the glob) is settled too: the owner chose to close the `]` case in this CR, so no fallback and no split.
