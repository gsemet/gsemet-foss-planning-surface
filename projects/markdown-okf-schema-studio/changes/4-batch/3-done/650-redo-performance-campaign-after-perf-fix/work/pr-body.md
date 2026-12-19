## Summary

Release 1.18.0 follows two performance fixes: a comment action no longer scrolls the preview, and
saving a comment on a large threaded document no longer reloads the page. This pull request adds the
measure of the release itself: the performance campaign of the 2026-12-11 and 2026-12-19 studies,
replayed on `main` at `fd0a341`, with each figure compared to both earlier reports.

## Deliverables

`docs/performance/2026-12-20-performance-analysis.md`, the only file of the diff. The campaign ran on
2026-12-19; the file carries the date 2026-12-20 as the owner asked. It follows the shape of the
2026-12-19 report: machine and versions, conclusion, method with the load before every launch, the
CI KPIs, the documents, the measures with a better, same or worse word against each earlier report
(same = within 10 % of the median), resources and the work session, the findings of the two earlier
reports re-checked, and new findings.

| Figure | 2026-12-19 | Now |
|---|---|---|
| Save to highlight, 2 MB with 400 threads | 2950 ms | 1739.5 ms |
| Comment button to compose box, 2 MB | 487 ms | 227.2 ms |
| Full page reloads on a comment Save, 2 MB mix | 2 or 3 per launch | 0 in every launch |
| `thread` journey (Reply, Resolve, Reopen, Delete) | failed in 6 of 6 launches | measured in 15 of 15 |
| CI KPIs: comment selection / creation | 9.5 / 108.4 ms | 9.55 / 112.9 ms (maximums 40 / 1170 ms) |

What the report also says, with its figures: nothing is over a CI maximum; on 2 MB the first comment
action takes about 2 s on the documents with 400 threads, and Save, the compose box, edit-mode toggle
and block open are still over their limit; on 500 kB the block commit, block open and source-editor
keystroke are 20 to 37 % slower than on 2026-12-19 (the source-editor keystroke is now over its
limit by 8.5 ms), from one run on a machine whose load was 20 to 36 % at launch. No CPU profile was
taken: the pass was stopped on the owner's word.

## Changes

- Adds `docs/performance/2026-12-20-performance-analysis.md`. No change under `src/`, `test/`,
  `requirements/`, `scripts/`, the `justfile`, `package.json`, `CONTRIBUTING.md` or the changelog.

## Impacts

No visual change and no behaviour change: a document. The 1.18.0 release notes quote this report's
medians in a later step.

## Blast radius

Grade: **1**. A new Markdown file; a plain `git revert` removes it.

## Autonomous decisions

- The runner's 30-minute wait for a load under 20 % was kept for the main campaign, so it took 4 h 22
  min; 11 of its 16 launches began at 20 to 36 % load and are named in the report, none discarded.
- The CPU profile pass was started with the same wait, stopped once because the waits alone would have
  taken hours, restarted with a 2-minute wait, and stopped for good on the owner's word.

## Known gaps

- One run, not verified by a second run; differences of 10 to 20 % can be noise.
- No CPU profile, so the report names no cause for the figures that got worse.
- The `references` document, the PlantUML JAR engine and Linux or macOS beyond the two CI KPIs are
  not measured.

<details>
<summary>Details</summary>

## Test plan

- [ ] New or changed tests: No behaviour change (a document).
- [ ] Requirements: No behaviour change.
- [ ] Changelog: No user-facing change.
- [x] Local gates at `c36fc2c`: `just check`: every step passed (format, compile, boundaries, limits, settings, requirements lint, release tests, contracts, security) except the unit step, whose run lists no failure but does not exit on this machine (stalled after its last test, twice). The change touches no code or test.
- [x] Review: approved, committed as `c36fc2c`
- [ ] Verified at `<sha7>`
- [ ] CI green at `<sha7>`

</details>

## Internal references

CR-650, batch-15, after CR-648 and CR-649. Measured commit `fd0a341a061e8c9736ff076c5319597393bdf3df`.
