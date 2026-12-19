## Summary

Release 1.18.0 follows a series of performance fixes, and the last full measure of Studio on very
complex documents is from 2026-12-11 (extension 1.16.0). This pull request adds the new report,
`docs/performance/2026-12-19-performance-analysis.md`: the same campaign, on the same machine and the
same generated documents, with each figure of the first report compared to its new value
(better, worse or same, within 10 %).

## Deliverables

- `docs/performance/2026-12-19-performance-analysis.md` and nothing else: no code, test or tool
  changed. It states the measured commit, the machine and versions, the load before every launch,
  the CI KPIs, every measure and variant with its old figure, the memory and work-session tables, and
  a line for each finding of the first report.

What the report says, in short:

| Figure (2 MB mix, median) | 2026-12-11 | 2026-12-19 |
|---|---|---|
| block commit to re-rendered | 5102 ms | 305 ms |
| keystroke in source editor to preview | 2983 ms | 234 ms |
| Save to highlight (comment) | 5707 ms | 2950 ms |
| block open | 1281 ms | 213 ms |
| first readable content | 2003 ms | 978 ms |
| extension host memory after opening | 505 MB | 346 MB |

Not good news, also in the report: the compose box on 2 MB went from 420 to 487 ms (over its
100 ms limit both times); saving a comment on a 2 MB document with threads still reloads the whole
page 2 or 3 times; and the thread journey (Reply, Resolve, Reopen, Delete) failed in all six
launches of the mixed documents, so it has no figure. No figure is over a CI maximum.

## Blast radius

Grade: **1**. One new documentation file; `git revert` removes it.

## Autonomous decisions

- A CPU profile was taken for the one figure that got worse beyond 10 % and over its limit (the 2 MB
  compose box), as the plan said; no other profile.
- The profile run and `just perf-kpi` came after the campaign and are not part of its tables.

## Known gaps

- **UNVERIFIED:** the confirmation that no other work ran on the machine during the campaign is not
  cited; other programs of the owner's session ran, and the load before each launch is listed.
- `just check` ran at this head except its `unit` step, which hangs locally on the host-web Chromium
  tests; CI runs it.
- The thread journey has no figure (see above); the JAR PlantUML engine, the `references` document
  and the other journeys' profiles were not run.

<details>
<summary>Details</summary>

## Changes

One Markdown file under `docs/performance/`, linking the 2026-12-11 report.

## Impacts

No visual change: documentation only. The figures can be reproduced with `just perf-campaign`.

## Test plan

- [x] No behaviour change: the diff is one Markdown file
- [x] Local gates at `382229a`: `just check` steps format, check-min-vscode, release-notes-check, check-limits, check-settings, check-exports, check-markers, embed-api-check, compile, check-browser, clip-kit-test, contracts, check-boundaries, release-tests, security and requirements-lint passed; `unit` was stopped (it hangs locally on the host-web Chromium tests)
- [x] Evidence: the campaign's own `summary.md` files, kept with the change request
- [x] Review: approved at `382229a`
- [x] Verified at `382229a`
- [x] CI green at `382229a`: static, static-windows, security, embed, viewer-graph and visual-scope; the heavy jobs are skipped on a pull request

</details>

## Internal references

CR-646, study of batch-15 (redo of CR 592's campaign).
