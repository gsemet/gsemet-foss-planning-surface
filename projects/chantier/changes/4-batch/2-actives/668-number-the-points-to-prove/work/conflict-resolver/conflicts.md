# CR-668 restack: conflicts

- rebase: done, `git rebase --onto ff87bc10 19ec4d0d`; old head ecf11ff7, new head 6d6ee44d (one commit), not pushed
- gate: `just check-changed ff87bc10` passed (lint, types, 850 tests in 58 of 277 files, release notes)
- byte tests: `test_brief_bytes.py` and `test_help_topics.py`, 54 passed
- open: none

## `test_brief_bytes.py`, module docstring

Kept both sides: the base's CR-663, CR-664 and CR-665 sentences, then CR-668's sentence.
The `BRIEF_BYTES` figures merged without conflict (base's raises, and `spec-writer` 3_600 from CR-668).

## `test_help_topics.py`, `REFERENCES_TOTAL` (no textual conflict, the test failed)

References measured 727,259 bytes, past 726,900: set to 727_300, with a CR-668 comment line.
`TOPICS_TOTAL` unchanged.
