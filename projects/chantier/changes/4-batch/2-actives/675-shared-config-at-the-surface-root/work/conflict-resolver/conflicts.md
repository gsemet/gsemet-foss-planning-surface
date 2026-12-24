# CR-675 restack on CR-674's head (c034d631)
result: rebase finished, one commit 57d35d0a (was 4a1f6002), message kept, tree clean, not pushed
gate: `just check-changed chantier/batch-37/cr-674-serve-the-dev-mode-text-only-in-dev-mode` passed (ruff, mypy, biome, 678 tests in 47 of 278 files, release notes)
open: none

## skills/chantier/scripts/cli/tests/test_help_topics.py, the size ceilings
The only conflicted hunk. Common base (c1505b8f): 385_700 / 730_900.
- CR-674 (below): figures unchanged, one comment line ("no raise")
- CR-675: 385_800 / 731_300, two comment lines

Choice: both sides' comment lines kept (CR-674 then CR-675). `TOPICS_TOTAL` is CR-675's 385_800.
`REFERENCES_TOTAL` is neither side's: with both changes the references exceed 731_300, so it is the
measured size (CRLF as LF) rounded up to the next 100 bytes.
- topics: 385,760 bytes, `TOPICS_TOTAL = 385_800`
- references: 731,336 bytes, `REFERENCES_TOTAL = 731_400`

CR-674's note "fits within that references figure: no raise" stays true of CR-674 alone (CR-671's
730_900). The other 14 files of the commit applied with no conflict.

# Earlier round: rebase on origin/main (c1505b8f)
One commit 4a1f6002 (was 165b6c07). Same hunk: CR-671 (385_700 / 730_900) against CR-675
(385_400 / 730_600), from 385_200 / 730_100. Both comment lines kept, figures measured on the merged
cards: 385_800 / 731_300.
