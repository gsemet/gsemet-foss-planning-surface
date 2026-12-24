# CR-668 restack on CR-667's head 6a58d656: conflicts

- rebase: done, `git rebase --onto 6a58d656 ff87bc10`; old head 6d6ee44d, new head 97484aff (one commit), not pushed
- gate: `just check-changed 6a58d656` passed (format, lint, types, biome, 850 tests in 58 of 277 files, release notes)
- byte tests: `test_brief_bytes.py` and `test_help_topics.py`, 54 passed
- open: none

## `test_help_topics.py`, comment and figures above `_run`

Both sides raised `REFERENCES_TOTAL` (base 727_000 for CR-667, CR-668 727_300).
Kept both comment sentences, CR-667's then CR-668's, and `REFERENCES_TOTAL = 727_300`:
the references measure 727,259 bytes. `TOPICS_TOTAL` 385_100 on both sides (measured 385,055).

`test_brief_bytes.py` applied with no conflict.

## Earlier restack (`--onto ff87bc10 19ec4d0d`, ecf11ff7 to 6d6ee44d)

- `test_brief_bytes.py` docstring: kept the base's CR-663, CR-664, CR-665 sentences, then CR-668's.
- `test_help_topics.py`: `REFERENCES_TOTAL` set to 727_300 (no textual conflict, the test failed).
