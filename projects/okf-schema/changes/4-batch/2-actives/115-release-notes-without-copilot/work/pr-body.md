## Description

Releases no longer depend on Copilot. The release notes become a file written and reviewed in the version pull request. Once that pull request is merged, the tag, the build, the PyPI publication and the GitHub release follow automatically, and the GitHub release shows the reviewed file.

- **Notes file:** one file per version, `docs/releases-notes/YYYY-MM-DD-vX.Y.Z/release-notes.md`, with the headings and rules `scripts/release_notes.py` already validates. `docs/releases-notes/2026-11-26-v0.19.0/release-notes.md` holds the text of the published `v0.19.0` release (identical to `gh release view v0.19.0 --json body`, apart from trailing blank lines), so the check passes on every other pull request.
- **`scripts/release_notes.py`:** the Copilot generator is removed. Two modes remain: `--check` validates the notes of the version in `pyproject.toml`; `--prepare vX.Y.Z [--output release-notes.md]` validates and copies the notes of a stable tag. Both refuse with exit code 1 and one `release-notes: <reason>` line. Standard library only; UTF-8 and LF on every system.
- **`just preflight`:** runs the new `release-notes-check` recipe after `requirements-lint`, so a version bump without its notes fails locally, in the pull request and on `main` (where `tag-release` then creates no tag). The recipe `release-notes FROM_REF TO_REF OUTPUT` is removed.
- **`publish.yml`:** the `release_notes` input, the generate, validate and report steps and `COPILOT_GITHUB_TOKEN` are gone. A new step `Prepare the reviewed release notes` runs before `uv build`, with no `continue-on-error`, so a tag without valid notes stops the run before anything is built or published. The GitHub release steps lose their `if:` conditions.
- **Removed:** `.github/workflows/release-notes.yml`.
- **Docs:** `CONTRIBUTING.md` (How to Release, GitHub Configuration, Recovery and Release Notes), a new `.github/guidelines/release-process.guidelines.md`, and `AGENTS.md` (registered guideline, preflight coverage).

## Type of Change

- [ ] Bug fix
- [ ] New feature
- [ ] Breaking change
- [x] Documentation update
- [x] Refactoring

(Release tooling and process only; no change to the shipped tool.)

## Checklist

- [x] I have run `just preflight` and all checks pass (at `4a2c616`)
- [x] I have added tests that prove my fix is effective or my feature works (`tests/test_release_notes.py`)
- [x] I have updated the documentation accordingly
- [x] My changes generate no new warnings (`just preflight` at `4a2c616`: pass)

## Blast radius

Grade: 3. It changes the release workflow and a check of `just preflight`. Rollback is a plain `git revert`, but the next real release is the only proof of `publish.yml`: it needs `ubuntu-latest`, the `pypi` environment and Trusted Publishing, which no local or CI run on a pull request reaches.

## Action for the maintainer after the merge

`COPILOT_GITHUB_TOKEN` is now unused. It is a repository secret of `gsemet/okf-schema`, and the workflows on `main` use it until this merge, so it was not deleted: delete it on GitHub after the merge.

## Product surfaces left unchanged

The runtime (`src/okf_schema/`), `docs/source/`, `skills/`, the scaffold data, `requirements/` and `examples/` describe the shipped tools. This change affects only how this repository is released, and none of them describes that.

## Known gaps

- **UNVERIFIED:** `publish.yml` is not exercised by this pull request: only the next real release shows one CI-started run ending green, with the version on PyPI and a GitHub release whose text is the committed file.
- If a macOS runner is not available on a version merge, `tag-release` is skipped until the failed job is rerun.

## Test plan

- [x] New or changed tests (`tests/test_release_notes.py`, 32 tests)
- [x] Local gates at `4a2c616`: `just preflight` passes, with `release-notes: docs/releases-notes/2026-11-26-v0.19.0/release-notes.md ok` in its output
- [x] Review: approved at `4a2c616` (carried from `5823bda`)
- [x] Verified at `4a2c616`; the real run of `publish.yml` is **UNVERIFIED** (see Known gaps)
