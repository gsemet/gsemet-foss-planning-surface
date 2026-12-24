## Summary

`just release` bumped the version before it ran the checks. A stop inside the checks (a shell timeout, bad notes) left a bumped tree with no commit, and the next run bumped again. The checks now run first, and the bump and the commit are one short last step.

## Deliverables

- The `release` recipe order: claims table, release notes for the next version, `lint`, `test`, then `version.py commit-release`.
- The version to release is read from the version committed at `HEAD`, so a second run cannot bump twice.
- A failed write, staging or commit, or Ctrl-C, puts `HEAD`'s version back in the version lines.
- The Release Driver's card says never to run a whole-suite release command under a shell timeout that can cut it.

## Blast radius

The maintainers' release path, and one new rule in the Release Driver's card, which every project's release reads; a plain `git revert` restores both. It is shared release code, so it needs a check at the next release.

Grade: 2

## Autonomous decisions

- The checks run before the bump, instead of undoing the bump after a failure: a killed process cannot undo anything. The undo covers only a failure of the short last step.
- The Release Driver's brief limit goes from 7,750 to 8,000 bytes: it measured 7,734 bytes before this change and 7,960 after.

## Known gaps

- A run killed in the middle of writing the version files leaves them disagreeing, and the next `just release` stops at `lint`. `uv run --script scripts/version.py commit-release <part>` finishes the bump and commits, without running the checks again. In that window, "simply run again" in CONTRIBUTING does not hold.
- The refusal of an unexpected version names `just version <version of HEAD>` as the way out. That works when every file holds the same other version, not when the files disagree.
- `lint` and `test` no longer see the bumped tree before the commit; the release PR's CI runs them on the bumped commit.
- The scenario runs in CI on Linux only; no local Windows run was made for this PR.

<details>
<summary>Details</summary>

## Changes

- `justfile`: the new `release` recipe and a `notes-file` recipe.
- `scripts/version.py`: `next`, `commit-release`, and the version read from `HEAD`; `check-claims` uses it.
- `scripts/release_notes.py`: `--check --version X.Y.Z`.
- `skills/chantier/references/release-driver.md`, `CONTRIBUTING.md` ("Release", step 2) and the tests.
- `test_help_topics.py`: `REFERENCES_TOTAL` goes to 723,000; stacked on its base, the cards measure 722,908 bytes.

## Impacts

A maintainer runs `just release` again after a failed or killed run. Bad release notes are refused before the long checks.

Tried on Windows in throwaway clones: the dry run lists the new order under PowerShell and `sh`; invalid notes stop the run before `lint`; a run killed during `test` leaves the tree and version unchanged, where the previous recipe left the version files bumped.

## Test plan

- [x] New or changed tests (they fail on the previous code)
- [x] Local gates at `50db1c3`: None: the PR's CI is the pre-push gate
- [x] Evidence: before on the base code, after on the change, both taken before the restack (carried to `50db1c3`: clean rebases and one test-figure commit)
- [x] Review: approved at `50db1c3` (first round carried by clean rebases; the figure change was reviewed before its commit)
- [x] Verified at `50db1c3`
- [x] CI green at `50db1c3`

</details>

## Internal references

CR-663, batch 37; stacked on CR-660's branch.

## After the stack restack

Head `e04a3cc`: the stack was rebased on CR-673 (#720) without conflicts, so the review and Verifier verdicts carry to this head. The SHAs above are older ones.
