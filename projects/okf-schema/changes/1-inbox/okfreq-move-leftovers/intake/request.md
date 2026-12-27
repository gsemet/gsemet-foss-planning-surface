# okfreq move: small gaps left by its first version

Known gaps of CR-128 (PR #108, 2026-12-27), to grill:
- An empty scopes: key in config.yml stops okfreq move with a Python error instead of 'unknown scope'.
- On Linux, a temporary copy folder that cannot be opened while being removed would stop it with a Python error (read in the code, not reproduced).
- A configured source or test folder given as an absolute path outside the project is not scanned: its markers keep the old ID, and move does not say so.
- With a case-insensitive markers.id_pattern, an ID written in another case is neither rewritten nor listed.
- The preview does not announce the W008 warning that a move into a scope with no standard adds.
- The reference page does not say that a read-only requirement cannot be moved on Windows.
- A Markdown reference-link definition in an unusual place gets the new ID but its relative path is not recomputed (documented).
Also, from CR-130: okfreq config-merge copies a wrong wording value, refused only by the next command (other settings do the same).