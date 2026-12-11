# CR-608 rebase on origin/main (12fa1adb)

Rebased head: 49b34581ccc62e93e06396bc088a04285f402369 (one commit, no merge commit, tree clean, not pushed).

## Conflicted hunks

- `CHANGELOG.md`, top of "Unreleased": the base added the CR-599 `chore:` entry and this branch added the
  CR-608 `fix:` entry at the same place. Kept both, unchanged in wording: CR-608 first (newest on top),
  then CR-599.

## Auto-merged, checked

- `requirements/tiers/log.md`: the CR-608 entry sits above the base's CR-598 and CR-599 entries under
  2026-12-11; none is lost.
- `just requirements-update` before `git rebase --continue`: log unchanged, 0 coverage files, 0 indexes and
  0 projections updated, no file changed; its lint warnings (W002, W2) did not stop it.

## Fast gate

`just check` at 49b34581: passed (all 15 steps, no failing line); tree still clean afterwards.
