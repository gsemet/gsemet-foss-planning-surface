## Summary

The preview keeps rendered chunks in a cache so that a keystroke only renders what changed. With the former fixed bound of 256 entries, a keystroke in a document of about 400 chunks rendered the whole document. The performance campaign could not see that slowdown come back: its largest documents have 160 chunks.

## Deliverables

`just perf-campaign`, with no argument, now also times a keystroke on a generated document of about 400 render chunks, named `chunks`.

| Default run | Journeys | Launches |
| --- | --- | --- |
| `2m` (unchanged, carries the indicators) | `open`, `comment`, `type`, `live`, `thread` | 3 |
| `chunks` (new, always last) | `live` | 3 |

The new figure is a detailed figure, not a performance indicator, and it never fails the campaign.

## Changes

- `test/probe/perfComplexDocument.ts`: the `chunks` document (about 2 MB, 400 chunks, no diagram, include, image or comment thread).
- `test/integration/perfCampaign.ts`: the default run ends with the `chunks` launches. The budget is unchanged.
- `src/core/render/incrementalRender.ts`: the cache bound is exported so that a test can compare the document with it. No behaviour change.
- `CONTRIBUTING.md`, `docs/how-we-test.md`, `justfile` comment.

## Impacts

No visual change and nothing changes for users of the extension. The default campaign takes longer.

## Blast radius

Test tooling only; a plain `git revert` restores the previous run.

Grade: 1

## Test plan

- [ ] New or changed tests (they fail on the previous code)
- [x] Requirements: No behaviour change
- [ ] Changelog: one "Test-only:" line under `## Unreleased` in `CHANGELOG.md`
- [ ] Local gates:
- [ ] Review
- [ ] CI green
