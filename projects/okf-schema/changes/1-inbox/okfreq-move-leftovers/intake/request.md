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
Added from CR-129 (PR #114, 2026-12-27), known gaps of okfreq purge:
- In a list written with leading commas, removing a middle item can leave a line with only a comma (the file stays valid).
- A purge is slow on a large bundle (1336 requirements, 672 retired, Windows: about 15 s to preview, 25 s with --yes).

Joined from findings-on-drive-w (2026-12-26): okfreq treats any finding whose text starts with W as a warning (cli.py lines 361, 408, 826 and core.py 3968 at 6d01bc2), and an error starts with the file's absolute path, so the errors of a bundle on a real drive W: count as warnings. A `subst` drive is not concerned: its path is resolved to the real one.
Found on 0.22.0 (2026-12-27): `okfreq validate <folder>` with no config.yml in the folder ends with a Python traceback (FileNotFoundError), exit 1.
