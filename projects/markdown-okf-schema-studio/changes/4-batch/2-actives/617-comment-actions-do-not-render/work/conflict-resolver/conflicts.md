# Conflicts, CR-617 rebase on origin/main

Commit 1 (conf.py context):
- SwRS-MDOKFSTUDIO-MYST-018.md, hunk after S4: main moved the conf.py watcher scenarios S5/S6 to MYST-028 and rewrote the notes. Kept main's text (S5/S6 dropped), kept this CR's "Related requirements" line (REVIEW-076), placed after main's Verification notes.
- SwRS-MDOKFSTUDIO-MYST-019.md, hunk before Verification notes: kept main's text and its existing "Related requirements" section (after the notes); added this CR's REVIEW-076 line to it.

Commit 2 (diagnostic shift):
- SwRS-MDOKFSTUDIO-MYST-018.md, frontmatter implemented_in_files: kept main's diagnostics.ts plus this CR's threadChanges.ts and hostEvents.ts. The REVIEW-076 line was updated by commit 2 on top of the resolved text (auto-merged).

After the rebase, `just requirements-update` (uncommitted, left for the driver to commit): drops src/session/hostEvents.ts from MYST-018 implemented_in_files (no marker there) and adds a blank line before the CR-617 entry in requirements/tiers/log.md.

Fast gate: `just check` -> passed (all 17 steps, 492 s).
