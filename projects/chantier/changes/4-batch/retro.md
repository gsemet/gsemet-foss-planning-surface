## 2026-12-09: CR-580, CR-581, CR-582, CR-583, CR-584, CR-585, CR-586, CR-587, CR-588, CR-589, CR-590, CR-591, CR-592, CR-593, CR-594, CR-595, CR-596, CR-597, CR-598

- [project] A card edit selects neither byte-figure test in the fast gate (`scripts/changed_tests.py` reads Python imports only), so `test_brief_bytes.py`'s figures (qa-driver 3445 over 3_400, demo-explorer 2919 over 2_900) go red in CI after a card change: one round each for CR-584 and CR-598, CR-591 blocked, A-14 open 3 h, 1 of CR-598's 4 rounds: select the byte-figure tests when a card changes, or derive the figures from the cards.
  - home: test or rule
  - count: 3 CRs
  - why not code: the fast gate's test selection could read card paths, not only Python imports
  - evidence: CR-598 work/ci-job-148397866183.log; ask A-14 (event 1587); CR-584 and CR-591 notes
  (critic: kept 1, dropped 8)

## 2026-12-10: CR-598, CR-599

- nothing worth changing (critic: 3 points dropped)

## 2026-12-10: CR-600

- nothing worth changing (critic: 1 point dropped)
