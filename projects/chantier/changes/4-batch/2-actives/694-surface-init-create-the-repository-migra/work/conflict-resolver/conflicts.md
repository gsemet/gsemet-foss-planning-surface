# CR-694 restack on CR-693 (join on top)
rebase: done, ed1b0cd3 (on 12993046) -> 0198b3a03de6cdb889f9259959f3239396cd65db (on d46ebab5); one commit, tree clean
fast gate: `just check-changed chantier/batch-37/cr-693-native-spec-writer-and-critics-on-t3-cod` -> pass (exit 0; 1814 passed, 38 skipped; 100 of 297 test files)
open: none

## skills/chantier/scripts/cli/tests/test_help_topics.py (size figures, one hunk)
- CR-693 side: TOPICS_TOTAL 396_500, REFERENCES_TOTAL 753_200, with its comment.
- CR-694 side: TOPICS_TOTAL 396_300, REFERENCES_TOTAL 750_400, with its comment.
- Choice: both comments kept, CR-693's then CR-694's; TOPICS_TOTAL = 396_700, REFERENCES_TOTAL = 754_000.
- Both figures are the measured merged size (topics 396,624; references 753,978; CRLF as LF) rounded
  up to the next 100 bytes, as the test's message asks.
- REFERENCES_TOTAL is not the sum of the two raises (753_800): the old base had 799 bytes unused
  under its figure, which CR-694 partly used, so its raise (600) is less than its added text (1,320).

## Other files
The other 18 files of the commit applied with no conflict.
