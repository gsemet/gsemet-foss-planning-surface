# CR-588 rebase onto origin/main 3701e616 (CR-587 and CR-585 merged)

New head: 85cc9e4c5d90df69923192a171ea7d8bde0826b4 (one commit on origin/main, tree clean). Not pushed.

## Conflicted hunks

- `CHANGELOG.md`, "Unreleased": both sides added a bullet at the same place. Kept both, CR-588 above
  CR-587 (newest first).
- `requirements/tiers/swrs/review-annotations/index.md`, generated block: regenerated with
  `just requirements-update`, not hand-edited. It holds CR-587's text for REVIEW-232 and 234, CR-588's
  for 233, and CR-588's new 237 to 240.

## Other edit

- `requirements/tiers/log.md` (auto-merged): added the blank line missing between the CR-587 entry and
  the CR-588 heading.

## Auto-merged review skill, both intents

- `skills/review/SKILL.md`: holds CR-587's two wait forms and CR-588's target element text; 118 lines
  (SwRS-MDOKFSTUDIO-REVIEW-234 allows 160).
- `test/build/test_review_skill.py`: holds both sets of tests; it runs in the `release-tests` step.

## Fast gate

- `just check` at the resolved tree: exit 0, "check: passed", all 15 steps passed, no failing line
  (log: `just-check.log` next to this file). Tree still clean afterwards.
- `just requirements-lint`: passed as the `requirements-lint` step of that `just check` run (same
  recipe), not run a second time alone.
- `just requirements-ids-check`: passed (4 ids added, 34 refs compared).
- Not run: `just preflight`, the long gate.
