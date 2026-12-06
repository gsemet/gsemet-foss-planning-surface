## Summary

Version 1.15.1, a patch: a review comment that starts or ends on an image or a URL stays around it instead of taking the whole block. This pull request carries the version commit, the changelog heading, the release notes, the announcement thread and a feature clip.

## Deliverables

- The version files say 1.15.1; `CHANGELOG.md` has the heading `1.15.1 - 2026-12-06` and an empty `Unreleased`.
- `docs/releases-notes/2026-12-06-v1.15.1/`: `release-notes.md`, `tweet.md`, one picture and the comment thread clip (GIF and MP4), shown below.

## Changes

- `chore: version 1.15.1`, one commit: version files, changelog, release folder. No code change.

## Impacts

Merging publishes 1.15.1 on the VS Code Marketplace, Open VSX and as a GitHub release.

**Rule conflict:** the release guideline says the owner merges the version pull request. For this release only, the owner asked that it be merged for them once ready ("tu fais une dernière release patch", after "Tu peux merger la release tout seul" for 1.15.0).

## Blast radius

A publication cannot be withdrawn; a defect is fixed by a later version.

Grade: 3

## Test plan

- [x] New or changed tests: none, no code change
- [x] Requirements: no behaviour change
- [x] Changelog: the `Unreleased` line moved under `1.15.1`, with its commit items
- [x] Local gates at `3e16a206`: `just release-notes-check` ok; `just package` ok, secret scan with no finding in 260 files; `just preflight` passed (static and security stages on Windows)
- [x] Review: the release notes self-check, ten questions, all yes (kind first in the subtitle; full version in the title; one tone; the listed fixes start "Fixed:"; no restore; the behaviour change and the known issue on `Changed:` and `Known issue:` lines; one sentence per line within budgets; consequences, no banned form; the picture is the changed table before and after at 900 px, the clip GIF is exempt from the sizes, both with alt text; a patch matches a fix release)
- [x] CI green at `3e16a206`: run 47631279153, every job that ran succeeded (`static`, `static-windows`, `security`, `visual`, `visual-2`, `viewer-graph`, `report`, `checks`); the heavy jobs run on the version push
- [x] CI of the `main` commit this is based on (`0e617fde`): run 47421300083, every job that ran succeeded, `integration (1)`, `integration (2)`, `acceptance (trust-security)`, `stress (1)` and `stress (2)` included

## Choices made in this release

- The picture joins the before and after captures of the table taken when the change was verified, side by side.
- The second highlight is the comment thread clip. It films the thread of 1.15.0, not the image and URL fix, and its agent is scripted: no real AI agent runs in the take.
- The known issue (space under an `<img>` line that ends a directive or alert) and the linked-image copy behaviour are in the visible part. The user documentation still says such an `<img>` passage takes the whole block; the notes do not repeat it.
- No performance claim: the changelog section of this release holds no performance gain.
- No issue is closed by this release.

## Internal references

- Release change request CR-547 of batch-11; CR-545 and PR #607 are what it ships.
