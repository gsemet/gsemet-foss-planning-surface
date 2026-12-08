Short name: `models`

Read first the grill of `model-lists-per-role` (CR-584): its `02-answers.md` and `03-change-spec.md`, under the planning folder's `4-batch/`. This CR builds on them.

1. model-lists-Q2: **A CLI command.** B: add one, to read and set the model lists.
2. model-lists-Q6: **Split.** A: this CR holds the command `chantier models` and the board's list editor; both CRs are in batch-34, and no release holds the first without this one.
3. models-Q1: **`models set` without an external planning surface.** A: it writes the code repository's root `chantier.yaml` (2026-12-08); the user commits it. The command's write rule in `AGENTS.md` names it.
4. models-Q2: **Scope, grilled enough.** A: the command (read and set a role's list) and, on the board, adding, removing and reordering a role's models; specify for batch-34, after CR-584 (2026-12-08).
5. Settled earlier, to keep: the published API stays protocol 1; an agent runs the command's write only on the user's word.

Spec critic: yes, a new command that writes the user's configuration.

Destination: running batch batch-34.
