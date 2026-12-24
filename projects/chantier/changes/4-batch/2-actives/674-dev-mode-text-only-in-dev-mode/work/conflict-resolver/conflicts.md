# CR-674 rebase onto origin/main (c1505b8f)

rebase: done, 32361866 -> c034d631 (one commit, worktree clean, not pushed)
fast gate: `just check-changed origin/main` passed (format, ruff, mypy, lock, biome, 1214 tests of 69 files, release notes)
sizes at c034d631: topics 385,602 (figure 385,700); references 730,899 (figure 730,900, 1 byte left)
open: none

## skills/chantier/scripts/cli/tests/test_help_topics.py, the totals block (above `_run`)

- origin/main (CR-671): TOPICS_TOTAL 385_700, REFERENCES_TOTAL 730_900, with its comment.
- CR-674 (32361866): REFERENCES_TOTAL 730_100 -> 730_200 for the dev-only reading's form in `topics.json`, with its comment.
- Choice: CR-671's figures and comment. CR-674's added bytes (59) fit within them (730,840 on main + 59 = 730,899), so no raise is owed. Its comment line now says so instead of claiming a raise.

The rest of this file and the six other files of the commit applied without conflict.
