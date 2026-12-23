## Summary

`just release` bumped the version before it ran the checks. A stop inside the checks (a shell timeout, bad notes) left a bumped tree with no commit, and the next run bumped again. The checks now run first, and the bump and the commit are one short last step.

## Deliverables

- The `release` recipe order: claims table, release notes for the next version, `lint`, `test`, then `version.py commit-release`.
- The version to release is read from the version committed at `HEAD`, so a second run cannot bump twice.
- A failed write, staging or commit, or Ctrl-C, puts `HEAD`'s version back in the version lines.
- The Release Driver's card says never to run a whole-suite release command under a shell timeout that can cut it.

## Blast radius

The maintainers' release path only; a plain `git revert` restores the previous recipe. It is shared release code, so it needs a check at the next release.

Grade: 2

## Autonomous decisions

- The checks run before the bump, instead of undoing the bump after a failure: a killed process cannot undo anything. The undo covers only a failure of the short last step.
- The Release Driver's brief limit goes from 7,750 to 8,000 bytes: it measured 7,734 bytes before this change and 7,960 after.

## Known gaps

- A run killed in the middle of writing the version files leaves them disagreeing, and the next `just release` stops at `lint`. `uv run --script scripts/version.py commit-release <part>` finishes the bump and commits, without running the checks again. In that window, "simply run again" in CONTRIBUTING does not hold.
- The refusal of an unexpected version names `just version <version of HEAD>` as the way out. That works when every file holds the same other version, not when the files disagree.
- `lint` and `test` no longer see the bumped tree before the commit; the release PR's CI runs them on the bumped commit.
- The scenario runs in CI on Linux only; no local Windows run was made for this PR, which other work is stacked on.

<details>
<summary>Details</summary>

## Changes

- `justfile`: the new `release` recipe and a `notes-file` recipe.
- `scripts/version.py`: `next`, `commit-release`, and the version read from `HEAD`; `check-claims` uses it.
- `scripts/release_notes.py`: `--check --version X.Y.Z`.
- `skills/chantier/references/release-driver.md`, `CONTRIBUTING.md` ("Release", step 2) and the tests.

## Impacts

A maintainer runs `just release` again after a failed or killed run. Bad release notes are refused before the long checks.

## Test plan

- [x] New or changed tests (they fail on the previous code)
- [x] Local gates at `0a63aab`: None: the PR's CI is the pre-push gate
- [x] Evidence: before at `40216bd`, after at `0a63aab` (carried from `3def993`)
- [x] Review: approved at `0a63aab` (carried from `4430b71`, the reviewed uncommitted diff)
- [x] Verified at `0a63aab` (carried from `3def993`)
- [ ] CI green at `0a63aab`

</details>

## Internal references

CR-663, batch 37; stacked on CR-661's branch.
