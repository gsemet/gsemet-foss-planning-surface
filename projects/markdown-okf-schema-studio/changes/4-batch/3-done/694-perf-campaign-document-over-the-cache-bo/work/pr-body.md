## Summary

The preview keeps rendered chunks in a cache so that a keystroke only renders what changed. With the former fixed bound of 256 entries, a keystroke in a document of about 400 chunks rendered the whole document. The performance campaign could not see that slowdown come back: its largest documents have 160 chunks.

## Deliverables

`just perf-campaign`, with no argument, now also times a keystroke on a generated document of about 400 render chunks, named `chunks`.

| Default run | Journeys | Launches |
| --- | --- | --- |
| `2m` (unchanged, carries the indicators) | `open`, `comment`, `type`, `live`, `thread` | 3 |
| `chunks` (new, always last) | `live` | 3 |

The new figure is a detailed figure, not a performance indicator, and it never fails the campaign.

Keystroke in the source editor up to the change shown in the preview, measured in a real VS Code window on a Windows 11 machine (AMD Ryzen 7 7800X3D):

| Document | Product code | median (ms) | p95 (ms) | samples | launches |
| --- | --- | ---: | ---: | ---: | ---: |
| `chunks` | before the cache fix (87315de) | 839.3 | 861.1 | 8 | 1 |
| `chunks` | with the fix (defc8a0) | 131.2 | 159 | 24 | 3 |
| `2m` | with the fix (defc8a0) | 264.2 | 440.8 | 24 | 3 |

So the campaign sees the slowdown. The older code was checked out apart, with the new campaign files on top, for this measure only.

Time of the two commands, with no argument, on defc8a0 (compilation and waits included), within the 45 minute limit:

| Command | Start | End |
| --- | --- | --- |
| `just perf-campaign` | 05:35:33 | 06:02:07 |
| `just perf-kpi` | 06:02:07 | 06:06:27 |
| Total | | 30 min 54 s |

All six launches of the campaign finished, none was cut or left out, and every performance indicator has samples.

## Changes

- `test/probe/perfComplexDocument.ts`: the `chunks` document (about 2 MB, 400 chunks, no diagram, include, image or comment thread).
- `test/integration/perfCampaign.ts`: the default run ends with the `chunks` launches. The time budget is unchanged.
- `src/core/render/incrementalRender.ts`: the cache bound is exported so that a test can compare the document with it. No behaviour change.
- `CONTRIBUTING.md`, `docs/how-we-test.md`, `justfile` comment.

Existing assertions changed, all in `test/build/perfCampaign.test.ts` and all because the default run has three more launches:

- "with no argument ...": the title, the launch names (`chunks-1` to `chunks-3` added), and the journeys, now asserted as the default journeys for the three `2m` launches and `live` for the three `chunks` launches.
- "the page-open journey still runs first ...": "open first" is asserted on the three `2m` launches only, since `chunks` has no `open` journey.
- "long waits and slow launches ...": `chunks-1` now starts in the time left and is cut by the budget, so the launch names, the launches not run, the waits, the time left, the totals and the summary line changed.
- "--budget-minutes sets ...": the 10 minute run also launches `chunks-1`.
- "a launch that begins at 25 % of load ...": the three per-launch lists have six entries.

## Impacts

No visual change and nothing changes for users of the extension. The default campaign takes longer.

## Blast radius

Test tooling only; a plain `git revert` restores the previous run.

Grade: 1

## Known gaps

- The machine was not idle for the timed runs: CPU load samples taken once a minute ranged from 13 % to 90 %, the campaign's own work included. Three of the six launches (one of `2m`, two of `chunks`) and the launch on the older code are marked noisy, as are the indicators of `2m`. Read the absolute figures as upper values; the gap between the older code and the fix on `chunks` is about six times.
- The figure on the older code comes from one launch.
- With `--profile` and no document or journey, the `chunks` launches run before the `2m` profile launch, so a short budget can drop that profile rather than `chunks`.

## Human decisions

- The timed runs were made at night, with the screen unlocked and no other change prepared alongside this one running tests.

## Test plan

- [x] New or changed tests (they fail on the previous code): against the previous campaign runner, 6 of the campaign tests fail; all pass with the change
- [x] Requirements: No behaviour change
- [x] Changelog: one "Test-only:" line under `## Unreleased` in `CHANGELOG.md`
- [x] Local gates: `just check` passed at defc8a0
- [x] Review: approved at defc8a0
- [x] CI green: every job a pull request runs passed at defc8a0

## Internal references

CR-694; follows CR-687 (cache bound).

🤖 Generated with [Claude Code](https://claude.com/claude-code)
