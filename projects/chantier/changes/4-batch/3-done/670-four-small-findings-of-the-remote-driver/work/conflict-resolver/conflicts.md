# CR-670 restack onto CR-669
rebase: done, `git rebase --onto 83f18799 19ec4d0d`; old head ea66ce23, new head f4072470; 2 commits, no merge; not pushed
gate: `just check-changed chantier/batch-37/cr-669-release-notes-written-for-readers-who-do` passed (49 of 277 test files, 757 passed)
byte tests: `pytest test_brief_bytes.py test_help_topics.py` 54 passed
open: none

## Hunks (both in commit 99729292, now ad97f389; ea66ce23 replayed unchanged as f4072470)

### skills/chantier/scripts/cli/src/chantier/commands/seat.py, imports
- base side (CR-665) added `import re`; CR-670 added `import os`.
- choice: kept both, `os` then `re`. The rest of the file merged by itself.

### skills/chantier/scripts/cli/tests/test_help_topics.py, byte totals
- base side: comments of CR-663 to CR-669, `TOPICS_TOTAL = 385_200`, `REFERENCES_TOTAL = 729_700`.
- CR-670: its comment line, `TOPICS_TOTAL = 382_900` (unchanged by it), `REFERENCES_TOTAL = 723_000`.
- choice: all comments kept, CR-670's line last; `TOPICS_TOTAL = 385_200`; `REFERENCES_TOTAL = 730_100`,
  the measured size after the rebase (730092 bytes, CRLF as LF) rounded up to the next 100. Topics measure 385157.
