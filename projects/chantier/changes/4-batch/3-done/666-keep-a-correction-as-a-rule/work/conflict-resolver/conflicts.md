# CR-666 restack onto CR-663's head (50db1c3c)
result: rebased, clean tree, head 8f8f72121deda36f4c47092660a3e7d09a76e416 (was e846deba); not pushed
gate: `just check-changed chantier/batch-37/cr-663-just-release-check-before-the-bump-and-n`: passed (609 passed, 43 of 276 test files; format, lint, mypy, lock, biome, release notes ok)
also: pytest test_help_topics, test_roles_data, test_brief_bytes, test_cards_correction_rule: 91 passed
long gate `scenario`: not run
open: none

## 7bbe9401 (now d1963c70), skills/chantier/scripts/cli/tests/test_help_topics.py, figures block
- CR-663 (base): REFERENCES_TOTAL = 723_000, with its comment line.
- CR-666 (commit): REFERENCES_TOTAL = 723_800, with its comment line.
- choice: both comment lines kept, CR-663's first; TOPICS_TOTAL = 382_900 (same on both sides);
  REFERENCES_TOTAL = 724_200. Measured on the rebased tree (CRLF as LF): references 724,164 B,
  topics 382,853 B; 724_200 is the next 100 bytes, the file's convention. Neither side's figure covered it.

The second commit (e846deba, now 8f8f7212) applied unchanged (range-diff `=`).
