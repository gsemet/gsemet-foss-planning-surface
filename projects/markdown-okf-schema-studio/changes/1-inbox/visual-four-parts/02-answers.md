# Answers (Chief of Staff, 2026-12-06, routine gaps, owner's batch plan approved)

1. Named jobs `visual-3` and `visual-4`, no matrix.
2. Keep the rule that each part is a run of consecutive groups in e2e order (about 241 s for the slowest part).
3. The 6-minute figure is measured and reported in the pull request body, not a pass criterion.
4. Accept that Pages cannot use heavy runs made before the change (as CR-515 did); no fallback.
5. Stack order: `ci-concurrency-pr`, then this CR, then `integration-three-parts`; the later CR rebases onto this one's `ci.yml`, CORE-076 and docs edits.
