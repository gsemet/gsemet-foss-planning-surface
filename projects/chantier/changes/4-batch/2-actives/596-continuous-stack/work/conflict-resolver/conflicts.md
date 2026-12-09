# Conflicts, restack of CR-596 onto the CR-594 branch (rebase --onto, 9ad74ca7 upstream)

- skills/chantier/scripts/cli/tests/test_help_topics.py, `_FIGURES` block, two hunks (byte figures per topic).
  Choice: kept the base side's figures, then set only the five topics this CR's text changes to their measured size:
  stack=2616, stack-checks=1793, stack-asks=2031, merge-series-stack=3075, merge-stack-ready=3921
  (the base's own changes to release-take, retro, order-verbs, merge-words, batch-pause kept). The figures test confirmed them.

Fast gate: `just check-changed chantier/batch-34/cr-594-a-stacked-cr-is-told-its-chain-base-befo`: 503 passed, release-notes ok.
