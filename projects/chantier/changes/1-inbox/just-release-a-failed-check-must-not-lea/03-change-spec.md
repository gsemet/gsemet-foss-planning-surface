# just release: check before the bump, and never bump twice

Short name: `just-release-a-failed-ch`

## Goal

A `just release` that fails or is killed leaves the version files as they were, and running it again releases the same version. Today the recipe is `release part="patch": (claims-file part) (bump-version part) check`, then `git add` and `git commit`: any stop inside `check` (a shell timeout, bad notes) leaves a bumped tree with no commit, and the next run bumps again.

The decision behind it is D1 of `02-answers.md`, a default taken by the Chief of Staff on the owner's word, reviewed at the PR. D1 allows "checks before the bump, or undo the bump". This specification runs the checks first, because a killed process cannot undo anything, and undoes the bump only for a failure of the short last step.

## What changes

### `justfile`

The `release` recipe does, in this order, stopping at the first failure:

1. `claims-file part`: refuses a missing claims table, as today.
2. The release notes check, for the version to be released. It comes before the long checks, so bad notes are refused in seconds.
3. `lint`, then `test`, on the tree not yet bumped.
4. One command, `uv run --script scripts/version.py commit-release {{part}}`: bump, stage, commit.

- `bump-version`, `version`, `check`, `check-changed`, `release-notes` and `tag` keep their behaviour. `check` still checks the notes of the version in the tree.
- The recipe's comment says: checks first, then bump and commit in one step; safe to run again; pushes nothing.
- The recipe works under both shells the justfile uses (PowerShell 5.1 on Windows, `sh` elsewhere).

### `scripts/version.py`

- **The version to release** is computed from the version committed at `HEAD` (the CLI's `__init__.py`, read with `git show HEAD:<path>`), never from the working tree. The part (`patch`, `minor`, `major`) is applied to that. This is what makes a second run unable to bump twice.
- The working tree may hold, in each version file, the version of `HEAD` or the version to release (a run killed during the last step). Any other version is refused before anything is written, with a message naming the file, the version found, the two accepted, and the way out: `just version <version of HEAD>`, then `just release` again.
- **`check-claims [part]`** uses that version. Its refusal text stays.
- **`next [part]`** (new) prints that version and writes nothing; the recipe passes it to the notes check.
- **`commit-release [part]`** (new):
  - writes the version in every file of `TARGETS`, finishing a half-written bump if there is one;
  - stages `docs/release-notes` and `evals/results/claims-v<version>.md` by name, never with `-A`;
  - commits with `git commit -am "release: v<version>"`, the same content as today's commit;
  - when a write, the staging or the commit fails, or on Ctrl-C, puts the version of `HEAD` back in the version lines, prints git's own error and says that the version was put back, and exits non-zero. It edits the version lines only: no `git reset --hard`, `git checkout`, `git restore` or `git stash`, so other edits in those files and in the tree survive. Release notes or claims already staged may stay staged.
- `show`, `set`, `bump`, `ff-main` and `check-tag` are unchanged. The module's docstring lists the new commands.

After a successful commit, `HEAD` holds the new version. Another `just release` then aims at the following version and is refused by `check-claims`, whose table does not exist yet.

### `scripts/release_notes.py`

`--check` takes an optional `--version X.Y.Z`: the notes folder, the thread and the 0.8.0 and 0.9.1 thresholds are then judged for that version instead of the tree's. Without it, nothing changes. A value that is not `X.Y.Z` is refused, as is `--version` without `--check`.

### Release card

`skills/chantier/references/release-driver.md` gets one line, in its list of rules:

> - A release command that runs the whole suite (for chantier, `just release`, over 12 minutes) never runs under a shell timeout that can cut it: a background task, waited for (`help session-shell`, `host end-turn-background`).

The Release Driver's brief is 7,734 bytes for a limit of 7,750 (`BRIEF_BYTES` in `skills/chantier/scripts/cli/tests/test_brief_bytes.py`, measured at `1c951531`). The line does not fit, so the limit is raised to the new measure, with the reason in that file's docstring as earlier CRs did. The agent files in `agents/` and `com.github.copilot/agents/` do not change.

### `CONTRIBUTING.md`, "Release", step 2

It says the new order (claims, notes, lint and tests, then bump and commit in one step), that a failed or killed run is simply run again, and that no shell timeout may cut the command. The sentences on the claims file and on `release: vX.Y.Z` staying `main`'s head remain true and stay.

## Accepted consequence

`lint` and `test` no longer see the bumped tree before the commit. The bump writes all its files or refuses, and the release PR's CI runs every `just check` job on the bumped commit before the merge.

## Out of scope

- `just tag`, the publication, the content of the notes, making the suite faster.
- The release scripts of the eval kit (`evals/kit/`).
- A release command in chantier's CLI: this is the project's own recipe.

## Evidence

Tests in `skills/chantier/scripts/cli/tests/test_release_tag.py`, few and parametrized, in throwaway repositories, never committing in the real one. Those that guard the recipe read the real `justfile` at the head under test.

1. **Recipe order**: in the real `justfile`, claims, then notes, then `lint` and `test`, and `commit-release` as the only step that writes; `bump-version` is no longer a dependency of `release`. This replaces the order asserted by `test_the_release_recipe_checks_the_claims_first_and_stages_them`.
2. **Version to release**: for each part, the same answer whether the tree holds `HEAD`'s version, the bumped one, or a mix; any other version is refused and nothing is written.
3. **Commit**: `commit-release` makes one commit `release: v<version>` holding the version files, the notes and the claims table (untracked, edited, unchanged: today's three cases), and leaves an unrelated untracked file alone. This replaces `test_the_release_lines_commit_the_claims_table`.
4. **Failed commit**: with a pre-commit hook that refuses, the exit is non-zero, every version file is back to its bytes from before the run, an unrelated edit survives, and a second run without the hook commits the same version.
5. **Resume**: from a tree bumped but not committed, and from a half-bumped one, `commit-release` commits the version to release, not the one after.
6. **Notes**: `release_notes.py --check --version` accepts the shipped notes of the current version, and refuses a version with no folder.

Also shown in the PR:

- `just --dry-run release` on Windows (PowerShell) and in one POSIX shell: the commands in the new order.
- On Windows, in a disposable clone outside the repository: `just release` with invalid notes for the next version stops before `lint`, and one killed during `test` leaves `git status` as before the run; for both, `version.py show` is unchanged.
- The Release Driver's brief measure, before and after.

Gates: a card changes, so the long gate applies: `just scenario (ubuntu-latest)` green at the PR's head, and the local Windows run as `AGENTS.md` says.

## Questions for the Chief of Staff

None.
