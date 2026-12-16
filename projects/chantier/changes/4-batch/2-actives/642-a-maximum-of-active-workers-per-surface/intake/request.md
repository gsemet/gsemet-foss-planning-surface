# A maximum of active workers per surface, clear in the UI, fairly shared

Today a project's batch has its own number of slots (for example 4), but nothing caps the active workers of a whole planning surface: several projects running batches at once can load the machine beyond what it can carry. The user stopped batch-36 on 2026-12-15 because the machine could not keep up.

## The user's words (2026-12-15)

"definir un nombre de slot max par surface (on a un nombre de slot par projet, par exemple 4, mais il faut pas plus de worker actif en parallel sur une surface, par exemple 6. il faut que la UI soit parfaitement claire sur la raison de blocage et de pkoi les slot d un projet peuvent ne pas etre rempli, et il faut que l allocation des slots dispo favorise de faire avancer tout le monde au lieu de privilegier un seul projet qui aurait bcp de CR dans son batch."

## Wanted

1. A maximum number of active workers per surface (example: 6), beside the per-project slots (example: 4). A project never runs more than its own slots, and the surface never runs more than its maximum.
2. The UI says exactly why a project's slots are not full: blocked by the surface's limit, by dependencies, by a lease, and so on, in plain words, per project and per CR.
3. The allocation of the free slots favours progress for everyone: a project with many CRs in its batch does not take all the surface's slots while another project waits.

Open for the grill: what counts as an active worker (Drivers, workers, every session?), where the limit is set (a surface's `chantier.yaml`, the board's Configuration page), the allocation rule (round-robin, fair share, priority), how a project learns the surface's load (other batches are already read by `P14`), the effect on a running batch when the limit is lowered, and what the CLI refuses or advises when a slot is denied.

Priority: P1, for the running batch (batch-36). Not grilled yet.
