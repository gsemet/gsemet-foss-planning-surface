## 2026-12-18: CR-634, CR-635, CR-636, CR-637, CR-638, CR-639, CR-640, CR-641, CR-642, CR-643, CR-644, CR-645, CR-646, CR-647, CR-648, CR-649, CR-650, CR-651, CR-652, CR-653, CR-654, CR-655, CR-656

- [project] Fixed byte figures in tests (test_brief_bytes, test_help_topics) went red whenever a CR grew a card, a brief or a topic: CR-642, CR-640 and CR-651 each stopped at its round limit on them, and CR-654 stood on a red base: raise the figures in the CR that grows the text, or give the tests headroom, so a card change does not block an unrelated CR. The fast gate `scripts/changed_tests.py` also selects neither byte test on a card edit, so the red shows only in CI.
  - evidence: asks A-3, A-10, A-17, A-21 in 4-batch/STATUS.md; events 409, 949, 1036, 1802, 2115; CR-654 work/debugger/diagnosis.md (a fourth red test, test_cli_runs copilot, owned by CR-651)
  - home: test
  - count: 4 CRs, 4 asks, one 4th round (CR-651); the second batch with it (batch-34's retro kept the same on 3 CRs)
  - why not code: the figures are a deliberate size guard; the cost is in who raises them and when

(critic: kept 1, dropped 10)
