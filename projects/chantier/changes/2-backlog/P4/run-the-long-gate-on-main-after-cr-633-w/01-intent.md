# Run the long gate on main after CR-633 (waived)

The user waived the long gate for CR-633 ("remet juste une parenthèse dans concepts.md mais ne passe pas la gate long", 2026-12-12): CR-633 edits one parenthesis in `skills/chantier/references/concepts.md`, a card-side file, plus docs. This follow-up runs the long gate (`just scenario`, the pipeline's ubuntu job on main, and `chantier gate <cr> scenario` locally on Windows) at main's head once CR-633 has merged, and reports. No code change expected; a red result becomes a CR of its own.
