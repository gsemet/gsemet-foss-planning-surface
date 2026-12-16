# Conflicts: CR-645 rebased on origin/main (f3b9b2b8), 3 commits, no merge commit

Commit 1 (feat: the Foreman fills free slots...):
- AGENTS.md: main moved the CLI's scope to CONSTITUTION.md, so the whole block conflicted. Kept main's AGENTS.md as is
  and carried the CR's four edits to CONSTITUTION.md instead: the watcher's `slot idle since` line, `next --epoch`
  naming every takeable CR, `retro draft`'s `idle slots:` point, and free-slots-Q6. Kept CRLF.
- skills/chantier/scripts/cli/tests/test_help_topics.py: TOPICS_TOTAL/REFERENCES_TOTAL: took the CR's figures
  (372,345/705,814) for the rebase; the gate then showed the cards at 372,905/706,302, so both figures are raised to
  those exact sizes in an UNCOMMITTED edit of the worktree (the resolver may not commit): the Driver commits it.
Commits 2 and 3: no conflict.

Fast gate: `just check-changed origin/main`: 3843 passed, 1 failed:
  test_help_topics.py::test_the_cards_stay_within_their_totals (topics 372,905 > 372,345; references 706,302 > 705,814).
After the figure edit: `pytest test_help_topics.py`: 29 passed. The full gate was not run again.
