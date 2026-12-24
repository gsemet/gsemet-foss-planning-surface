# CR-669 restack onto CR-668 (6d6ee44d)
result: rebased, f9eda222 -> 83f18799 (one commit, `rebase --onto 6d6ee44d 19ec4d0d`), worktree clean, not pushed
gate: `just check-changed 6d6ee44d` (new base): pass, 595 tests in 42 of 277 files; log work/gates/conflict-resolver-check-changed.log
tests: test_help_topics.py, test_brief_bytes.py, test_release_template_card.py: 68 passed
open: none

## skills/chantier/scripts/cli/tests/test_help_topics.py (byte figures and their comment)
- Base side: comment lines for CR-663 to CR-668; TOPICS_TOTAL 385_100, REFERENCES_TOTAL 727_300.
- CR side: comment line for CR-669; TOPICS_TOTAL 382_900 (unchanged by the CR then), REFERENCES_TOTAL 724_900.
- Choice: kept all the base's comment lines and added CR-669's after them; figures from the measure after the rebase.
  - topics: 385,157 bytes -> TOPICS_TOTAL = 385_200
  - references: 729,623 bytes -> REFERENCES_TOTAL = 729_700
- CR-669's comment now says it raised both: its two topic lines no longer fit under the base's topics figure.

The other four files of the commit applied with no conflict.
