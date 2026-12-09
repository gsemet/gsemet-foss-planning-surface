# Conflicts, rebase of 306084a7 on origin/main

- concepts.md `$CHANTIER`: kept main's paragraph (no `models` in the output list) and added the CR's `handback ... --no-pr` sentence before "Output is ten lines".
- verifier.md line 3: main's wording "meets its specification" plus the CR's "(a CR that opens no PR: ...)" clause.
- verifier.md PR-description paragraph: main's two-line text with the CR's "when there is one".
- test_help_topics.py figures: took main's figures, added no-pr-handback=1663 and no-pr-accept=1733 (the CR's new topics).
- Not conflicts, but main's text moved: re-measured and raised the figures of 10 topics (spec-writer-extras, cr-handback, cleanup, release-take, retro, grill-backlog, refusals-to-say, order-verbs, merge-words, batch-pause) and BRIEF_BYTES release-driver 7_700 -> 7_750 (7744), verifier 6_500 -> 6_550 (6545). Left UNCOMMITTED in the worktree (test_help_topics.py, test_brief_bytes.py).

Fast gate: `just check-changed origin/main`: 3484 passed, 22 skipped; lint and release-notes ok (after the figure fixes; before them 3 failed: the two figure tests).
