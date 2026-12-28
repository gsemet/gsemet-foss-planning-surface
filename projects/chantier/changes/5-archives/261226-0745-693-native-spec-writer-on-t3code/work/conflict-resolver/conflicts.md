# CR-693 restack above CR-692

result: rebased, 1 commit; 8d2f77c5 -> d46ebab5 on 12993046 (old base 7247439); not pushed
gate: `just check-changed chantier/batch-37/cr-692-a-shorter-ci-page-and-driver-list-the-pr`: passed (632 tests, 44 of 295 files)
open: none

## Hunk 1: skills/chantier/scripts/cli/tests/test_help_topics.py, the two size figures

- Base side (CR-692): `TOPICS_TOTAL` 393_700 -> 396_100; `REFERENCES_TOTAL` kept at 749_800.
- CR side (CR-693): `REFERENCES_TOTAL` 749_800 -> 753_200; `TOPICS_TOTAL` kept at 393_700.
- Choice: both comments kept, `REFERENCES_TOTAL` = 753_200, `TOPICS_TOTAL` = 396_500.
- 396_500 is on neither side: the combined topics measure 396,437 bytes, past CR-692's 396_100, since CR-693's
  387 bytes of topic lines had fitted in the old base's margin. Comment extended to say so.
- `REFERENCES_TOTAL`: the combined measure is 752,658 bytes (CR-692 shrank the rest by 475), so CR-693's figure holds.

## Merged without conflict, read

`CONTRIBUTING.md` and `docs/proofs/t3code.md` were changed by both sides, in different passages; both are kept.
