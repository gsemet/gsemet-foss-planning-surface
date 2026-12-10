# Conflicts, CR-594 restack onto CR-590's branch (97d5e4a)

- skills/chantier/scripts/cli/tests/test_help_topics.py, _FIGURES block (rows handback-gate-draft..stack-joins): both sides changed figures. Kept the base's cr-handback=1960 (CR-594 left it at 1891, unchanged by it); kept CR-594's retake=7309, retake-stack=2183, cr-ship=3705, stack-restack=3778.

Fast gate: `just check-changed chantier/batch-34/cr-590-finish-a-cr-that-opens-no-pr-and-archive`: 506 passed, 1 skipped; release-notes check ok. No failing lines.
