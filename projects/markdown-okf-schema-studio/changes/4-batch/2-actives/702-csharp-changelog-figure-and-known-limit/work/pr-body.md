## Summary

The changelog says that the slowest C# line of 3,000 characters takes under a second and a half to colour. That is not true: with a very long name in a non-Latin script, such a line can take several seconds (4.1 to 7.2 s measured on a loaded Windows 11 machine), as it does with the published C# grammar of Shiki, the library that colours code blocks, so this is not a regression. This pull request corrects the texts. The extension behaves as before.

## Changes

- `CHANGELOG.md`: the existing line about slow C# lines, added by #819, is corrected. No line is added.
- `requirements/tiers/log.md` and the known issue of the code highlighting requirement (`SwRS-MDOKFSTUDIO-GFM-007`) name the same limit and the same figure. The requirement's statement and scenarios do not change.
- `src/core/render/highlight.ts`: the end of one comment changes; no code.

## Impacts

No visual change: only text and a code comment change.

**Release step:** `just changelog-refs` finds a line's commit with `git blame`, so it will give the corrected changelog line the commit and pull request of this correction. Whoever prepares the release checks it by hand (step 5 of `.agents/guidelines/release-process.guidelines.md`) and refers to commit `98d52a9f` and #819, which made the fix.

## Autonomous decisions

- A C# line with a very long name in a non-Latin script is accepted as a limit, with no further speed work: the published grammar of Shiki takes the same time, so it is not a regression.

## Blast radius

- **1**: local and isolated; a plain `git revert` restores the previous texts.

Grade: 1

## Test plan

- [x] New or changed tests: none, no behaviour changes
- [x] Requirements (before the restack): known issue of `SwRS-MDOKFSTUDIO-GFM-007` updated, `just requirements-update` leaves nothing more to commit (at c0fa161)
- [x] Changelog: the existing line under `## Unreleased` is corrected
- [x] Local gates, before the restack: `just check` passes at c0fa161
- [x] Review: approved, committed as c0fa161; the restack approved and verified at b9cc989
- [x] CI green: at b9cc989

🤖 Generated with [Claude Code](https://claude.com/claude-code)
