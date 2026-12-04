## Summary

`just release` is meant to leave the release as one commit, `release: vX.Y.Z`, so that once the release
PR is merged by rebase that commit is `main`'s head and `just tag` passes. It did not when the release's
claims table (`evals/results/claims-vX.Y.Z.md`) was not yet committed: the recipe commits with `-am`, which
takes tracked files only, so the table stayed untracked. At v0.15.0 the table had to be added as a second
commit, `main`'s head was no longer the version commit, `just tag` stopped at `check-tag`, and the tag was
made by hand.

`just release` now stages the release's claims table together with the release notes, so the version
commit holds both and stays the one commit. It also refuses at its start, before any version bump, when
the claims table is missing.

## Deliverables

What `just release` does, before and after:

| | Before | After |
|---|---|---|
| Claims table untracked | left out of the commit; a second commit was needed | staged by name, in the version commit |
| Claims table committed and unchanged | nothing to do | `git add` is a no-op for it |
| Claims table committed and edited | taken by `-am` | taken by `-am` and by `git add` |
| Claims table missing | release prepared, `just check` and the commit run, the problem found later | refused first, tree untouched |
| Other untracked files | left untracked | left untracked (nothing else is staged) |

```mermaid
flowchart LR
  R[just release] --> C[claims-file: check-claims part]
  C -- missing --> X[refuse, nothing written]
  C -- present --> B[bump-version part]
  B --> K[check]
  K --> A["git add docs/release-notes + claims-vX.Y.Z.md"]
  A --> M["git commit -am 'release: vX.Y.Z'"]
```

The choices: the recipe stages the files the release names itself (the Release driver's procedure is not
changed); the files are named, never `git add -A` or `git add .`; the early check tests that the claims file
exists in the release branch's tree (committed or untracked), not what it says; no fallback, no flag to go
without it.

## Blast radius

Grade: 1

Only `just release` and a new read-only subcommand of `scripts/version.py` change; a `git revert` restores
the previous recipe. `just tag`, `check-tag`, `ff-main` and the release-notes checks are untouched.

## Autonomous decisions

- The early refusal (`check-claims`, run before the bump) rather than a failure after it: a missing claims
  file never leaves a version bump in the tree. Decided for the owner, who was not available that night.
- Releases below 0.9.1 are not handled (see Known gaps).

## Known gaps

- Releases below 0.9.1 have no claims file (`FIRST_CLAIMS_VERSION` in `scripts/release_notes.py`). The
  recipe now always names one and refuses without it, so it would refuse a release prepared again below
  0.9.1. Not handled: no one prepares one.
- `just release` itself was not run end to end, since it bumps the version. The tests run its real `git add` and
  `git commit` lines in a throwaway repository, and `check-claims` through its function.
- **UNVERIFIED:** `just tag` passing after the next release with no hand-made tag. That proof comes with the
  next release, not from this PR.

<details>
<summary>Details</summary>

## Changes

- `justfile`: `release` depends on a new `claims-file part` recipe, then `bump-version part`, then `check`;
  its `git add` line names `docs/release-notes` and
  `"evals/results/claims-v$(uv run --script scripts/version.py show).md"` before the unchanged
  `git commit -am "release: v…"`.
- `scripts/version.py`: `check-claims [patch|minor|major]` computes the version `bump` would write, writes
  nothing, and exits 1 with a one-line message on stderr when `evals/results/claims-v<version>.md` is not a
  file under the repository root.
- `skills/chantier/scripts/cli/tests/test_release_tag.py`: a structure test of the real `justfile`, a
  parametrized behaviour test of the real `git add` and `git commit` lines in a throwaway repository
  (claims file untracked, committed and edited, committed and unchanged), and a parametrized test of
  `check-claims`.
- `CONTRIBUTING.md` ("Release", step 2) and `evals/README.md` ("Before a release: the claims") say what the
  recipe stages and that the claims file must exist in the release branch's tree.

## Human decisions

- The recipe stages the files the release names, rather than the Release driver committing them beforehand.
- The version commit stays `main`'s head, so `just tag` passes with no manual step.

## Impacts

Release maintainers no longer commit the claims table by hand or tag by hand. A release prepared without
its claims table in the branch is refused at its start with a plain message. No visual change.

## Test plan

- [x] New or changed tests (they fail on the previous code): `test_release_tag.py`
- [x] Local gates at `007cfe7`: `just check` pass (3002 passed, 19 skipped; release notes ok)
- [x] Evidence: after at `007cfe7`: tests of the real `justfile` and script, see above
- [x] Review: approved at `007cfe7` (carried from `2b67758`)
- [x] Verified at `007cfe7`
- [x] CI green at `007cfe7`: `gh pr checks 501` lists five checks, all pass

## Internal references

CR-529 release-recipe-stages-the-claims-table-with-the-release-notes (batch-33, stacked on CR-528).

</details>
