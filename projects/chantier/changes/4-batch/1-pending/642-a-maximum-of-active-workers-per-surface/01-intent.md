# A maximum of active workers per surface, clear in the CLI and the board, fairly shared

Short name: `surface-slots`.

Add a limit on the Drivers running at once across a whole planning surface, beside each project's own `batch.slots`. A project never runs more than its own slots, and the surface never runs more than its limit. When the limit holds a project's slots back, the CLI says why in plain words and what to do, and the board shows the same words. Free surface slots go to the least served project with a CR ready, so a project with a large batch cannot starve another.

Why: batch-36 was stopped on 2026-12-15 because the machine could not carry the load of several projects running batches at once.

The user's decisions are in `02-answers.md` (Q1 to Q9, destination: running batch batch-36). Overlap: CR 638 `timeline-show-project-slots-and-surface` reads the limit this CR creates.
