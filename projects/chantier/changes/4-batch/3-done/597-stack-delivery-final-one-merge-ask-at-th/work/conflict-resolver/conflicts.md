# Conflicts, rebase onto restacked CR-596 (8bd45c41)

- declare/orders.py `--note` help: kept base's "abandon, accept" and this CR's "delivery: continuous-stack or final".
- rails_release.py: kept base's CR_READINESS with "findings-ready"; dropped the local STACK_READINESS (now imported from stack_words, where this CR defines it).
- stack_words.py: kept both: base's FINDINGS_READY, this CR's STACK_READINESS, CONTINUOUS/FINAL, delivery_of, is_final.
- status/judge_words.py: kept base's findings_ask and this CR's final-delivery clauses in ask_text.
- tests/test_help_topics.py: base's figures plus stack-final=2156; recomputed batch-plan-show 2296, batch-plan-mode 4272, order-verbs 3127, merge-series-stack 3252, merge-stack-ready 4068, status-notes 2946.
- Post-rebase gate fixes (UNCOMMITTED in the worktree): complexity of judge/ask_text (helpers _decide, _state_part), orders.py register 51 -> 50 lines (help text reflowed).

Fast gate: `just check-changed chantier/batch-34/cr-596-ask-to-merge-a-stack-s-first-ready-pr-at` after those fixes: 3053 passed, 22 skipped; lint and release-notes ok.
Not run: the rebase onto origin/main (needs the three fixed files committed first).
