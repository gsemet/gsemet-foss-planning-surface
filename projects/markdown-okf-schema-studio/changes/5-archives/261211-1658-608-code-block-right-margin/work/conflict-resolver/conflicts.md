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

# CR-608 restack onto CR-593 (c09fbf1f)

Old head a760cc0f (old base 12fa1adb). Rebased head: da6104cf825366348e95acaf3c0ecb6f0cce496e (two commits:
beda568b, da6104cf; no merge commit, tree clean, not pushed).

## Conflicted hunks

- Commit 1/2 (a506e399), `CHANGELOG.md`, top of "Unreleased": the base added the CR-593 `Test-only:` entry where
  this branch added the CR-608 `fix:` entry. Kept both, wording unchanged: CR-608 first (stacked on top), then
  CR-593 with its PR #680.
- Commit 2/2 (a760cc0f), `CHANGELOG.md`, same place: the commit adds "PR #682" to the CR-608 line, next to the
  CR-593 entry. Kept the CR-608 line with "PR #682", then the CR-593 entry as in the base.

## Auto-merged, checked

- `.secrets.baseline`, `docs/how-we-test.md`, `requirements/tiers/log.md` (changed on both sides): against the
  new base each shows only the CR-608 change.
- `just requirements-update` not run for this restack.

## Fast gate

`just check` at da6104cf: passed (15 steps, no failing line); tree still clean afterwards.
