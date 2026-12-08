Short name: `models`

Read first the grill of `model-lists-per-role` (CR-584): its `02-answers.md` and `03-change-spec.md`, under the planning folder's `4-batch/`. This CR builds on them.

1. model-lists-Q2: **A CLI command.** B: add one, to read and set the model lists.
2. model-lists-Q6: **Split.** A: this CR holds the command `chantier models` and the board's list editor; both CRs are in batch-34, and no release holds the first without this one.
3. models-Q1: **`models set` without an external planning surface.** A: it writes the code repository's root `chantier.yaml` (2026-12-08); the user commits it. The command's write rule in `AGENTS.md` names it.
4. models-Q2: **Scope, grilled enough.** A: the command (read and set a role's list) and, on the board, adding, removing and reordering a role's models; specify for batch-34, after CR-584 (2026-12-08).
5. Settled earlier, to keep: the published API stays protocol 1; an agent runs the command's write only on the user's word.

Spec critic: yes, a new command that writes the user's configuration.

Destination: running batch batch-34.

6. models-Q3: **Removing a setting.** A (2026-12-08): the removal flag is `--reset`, not `--inherit`; `set <role> inherit` writes the model `inherit` ("the parent's model"); on T3 Code the board has a distinct action for it.
7. models-Q4: **Host.** A (2026-12-08): `models set` requires `--host`; a read uses the detected host, or shows every host when none is detected.
8. models-Q5: **The rest.** A, "Oui, tout" (2026-12-08): the board editor starts from the project's own list, else the weaker layers' list, never the overriding one, and shows "overridden by"; `models set` writes no `config@1` journal line (the user typed it), the board-only wording of `AGENTS.md` stays; `/chantier:configure` is left unchanged.

## Spec-critic fixes for the writer (apply each, or say why not)

1. The in-project output line and `docs/agents-and-models.md` say that until the root `chantier.yaml` is committed, the main checkout may not be fast-forwarded after a merge.
2. Add the write statements of `README.md` lines 38-41 and `CONTRIBUTING.md` lines 47-49 to §4.
3. Say "no other configuration file; the store's lock may create the planning folder and its own files".
4. State the refusal with an external surface when the writer is not running (`check_publish` `config=True`) in §1, the refusal tests and the docs.
