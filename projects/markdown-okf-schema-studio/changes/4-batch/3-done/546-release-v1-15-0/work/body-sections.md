## Summary

Version 1.15.0: review comment threads are stored in the Markdown file, around the selected words, and the bundled DOMPurify library takes a security update. This pull request carries the version commit, the changelog heading, the release notes and the announcement thread.

## Deliverables

- The version files say 1.15.0; `CHANGELOG.md` has the heading `1.15.0 - 2026-12-04` and an empty `Unreleased`.
- `docs/releases-notes/2026-12-04-v1.15.0/`: `release-notes.md`, `tweet.md` and two pictures, both shown below.

## Changes

- `chore: version 1.15.0`, one commit: version files, changelog, release folder. No code change.

## Impacts

Merging publishes 1.15.0 on the VS Code Marketplace, Open VSX and as a GitHub release.

**Rule conflict:** the release guideline says the owner merges the version pull request. For this release only, the owner asked that it be merged for them once ready ("Oui, merge et publie").

## Blast radius

A publication cannot be withdrawn; a defect is fixed by a later version.

Grade: 3

## Test plan

- [x] New or changed tests: none, no code change
- [x] Requirements: no behaviour change
- [x] Changelog: the two `Unreleased` lines moved under `1.15.0`, with their commit items
- [x] Local gates at `4ae77c2c`: `just release-notes-check` ok; `just package` ok, secret scan with no finding in 260 files; `just preflight` passed (static and security stages on Windows)
- [x] Review: the release notes self-check, ten questions, all yes (kind first in the subtitle; full version in the title; one tone; fixes start "Fixed:" (none listed); no restore; behaviour changes on `Changed:` lines; one sentence per line within budgets; consequences, no banned form; pictures within bounds with alt text; minor version matches a feature release)
- [x] CI green at `4ae77c2c`: run 47372272029, every job that ran succeeded (`static`, `static-windows`, `security`, `visual`, `visual-2`, `viewer-graph`, `report`, `checks`)
- [x] CI of the `main` commit this is based on (`f2fb635f`): run 47280337900, every job that ran succeeded, `integration (1)`, `integration (2)`, `acceptance (trust-security)`, `stress (1)` and `stress (2)` included

## Choices made in this release

- The two pictures are crops of the visual captures that the CI of `f2fb635f` drew; post 1 of the thread uses the first one. No dedicated hero image, no clip.
- No picture for the **Thread** button change: it starts the same highlighted thread as the first picture.
- The notes make no performance claim (the owner's release scope). The second changelog line, about redrawing large documents, is therefore one folded line without its figures, although the guideline asks for a highlight with figures for a visible performance gain.

## Internal references

- Release change request CR-546 of batch-11; CR-543, PR #606, issue #604 are what it ships.
- PR #607 is not part of this release.
