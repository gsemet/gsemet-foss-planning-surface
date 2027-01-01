# CR-708 rebase onto origin/main f4767f4 (CR-707)
result: done, 3 of 3 commits: 89d80f49, 598ca44d, a6bd291d (was 1556c07f, 7c2b4018, df9ee107)
gate: `just check-changed origin/main` -> pass, exit 0 (5612 passed, 39 skipped), with the edit below in the tree
gate log: work/gates/conflict-resolver-check-changed-a6bd291d-3.txt
mod: `just mod` -> pass, exit 0
UNCOMMITTED, to commit: tests/test_help_topics.py (comment lines only). The merge made it 402 lines, limit 400
(test_code_targets failed: "tests\test_help_topics.py: over 400 lines"); now 400. The three commits alone fail that test.
open: none

## references/foreman.md (commit 1)
Both kept: CR-708's `help talk-to-user` line, then CR-707's "Goal: every CR ended." and its "Never stop for a
minor decision" paragraph. "fewest questions to the user..." was base text that CR-707 removed: stays removed.

## references/site-manager.md (commit 1)
- Opening: CR-707's paragraph ("While your batch runs, ask in text, never a form") plus CR-708's last sentence on `help talk-to-user`.
- CR-708's `[chief-of-staff->site-manager]` paragraph and relay table, then CR-707's shorter "Studies:" line
  (CR-708 had not changed that line).

## tests/test_brief_bytes.py (commits 1 and 3): measured on the merged files, rounded up to 100
- researcher 5_400 (5,373); foreman 8_900 (8,802).
- site-manager 13_800 (13,727), below CR-708's 13_900.
- griller 9_200 -> 9_300 (9,218): past the figure only with both CRs; the docstring now says "both Grillers'".
- chief-of-staff 5_300 at commit 1, 5_600 (5,546) at commit 3.

## tests/test_help_topics.py (commits 1 and 3): both comments kept, totals measured
- commit 1: TOPICS_TOTAL 405_200 (405,166), REFERENCES_TOTAL 773_600 (773,587).
- commit 3: TOPICS_TOTAL 405_300 (405,248), REFERENCES_TOTAL 774_000 (773,926).
- uncommitted: the CR-699, CR-705, CR-707 and CR-708 comment lines folded from six lines into four.

## Other runs
- After the rebase, the surface, brief, help, card names and watch test files: 750 passed.
- Gate run 1 (…-a6bd291d.txt): the line limit above. Run 2 (…-2.txt): ruff line-too-long in my comment, fixed. Run 3: pass.
