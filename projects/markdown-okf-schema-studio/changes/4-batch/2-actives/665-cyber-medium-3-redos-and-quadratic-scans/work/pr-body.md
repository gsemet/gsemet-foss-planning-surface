## Summary

A Markdown document written to be hostile could freeze the Studio, or run it out of memory, while it read review comment threads or an SVG picture. The Studio no longer repeats that work, and every document, hostile or not, gives the same result as before.

## Deliverables

```mermaid
flowchart LR
  A["SVG style values"] --> S["sanitizer: cut a final !important without backtracking"]
  B["Thread bodies and lines"] --> T["one walk back from the end for trailing spaces and line breaks"]
  C["Overlapping thread comments"] --> R["shared text read once, closing lines looked up once"]
  R --> K["callers look at each line or outer comment once, the cached copy shares strings"]
```

"Overlapping comments" are several comment openings before one `-->`: each opening gives an entry that runs to the same end.

Time to render the preview and read the comment list, one machine, base `b25bc32e` and head `e21c1a0e`. The results of both were identical wherever the base finished.

| Document | Size | Base | Head |
| --- | --- | --- | --- |
| 3,000 openings, one `-->` | 63 kB | 538 ms | 38 ms |
| 3,000 openings, each with `<target>` | 90 kB | 6,120 ms | 71 ms |
| 3,000 openings, each with a `<comment>` line | 249 kB | 10,454 ms | 60 ms |
| 40,000 openings, one `-->` | 840 kB | out of memory | 276 ms |
| SVG style with 200,000 spaces | 200 kB | 25,729 ms | 14 ms |
| Inline thread message with 200,000 spaces | 200 kB | 27,940 ms | 9 ms |
| Thread block line with 200,000 spaces | 200 kB | 28,124 ms | 9 ms |
| Ordinary document with 200 threads (median of 7) | 42 kB | 3 ms | 3 ms |

## Blast radius

- **2**: shared comment-reading code used by the preview, edits and repair; a plain revert restores the previous behaviour.

Grade: 2

## Autonomous decisions

- The cached comment read now copies its result while sharing the text, instead of `structuredClone`, which duplicated every overlapping comment and ran out of memory.
- The block reading moved to its own file, `inFileBlockRead.ts`.

## Known gaps

- One finding of the security report, the repeated reading of overlapping comments, is not fully closed: dropping those comments from the list, or correcting their line numbers, would change the threads or blank lines shown.
- Placing a comment in such a document still compares each overlapping block's text before and after.
- A crafted file where many overlapping blocks each read a large image target can still be slow: that text is joined and read once per target line, up to 1,000 times, as before.
- Each of up to 1,000 overlapping threads can still list up to 200 messages, and that list is still copied and sent to the preview.

<details>
<summary>Details</summary>

## Changes

- Trailing spaces, tabs and line breaks are removed by walking back from the end of the string, not by a regular expression (`trimEnds.ts`).
- The SVG sanitizer removes `!important` without the backtracking expression.
- Thread blocks that end at the same `-->` share one reading of the text; the `-->`, `</comment>` and `</target>` searches are not restarted (`inFileThreads.ts`, `inFileBlockRead.ts`).
- The code that goes over the comment list (blank lines, find and replace, repair, move, placement) no longer repeats work for overlapping entries (`overlappingComments.ts`).
- The cached thread read shares strings (`inFileSource.ts`).

## Human decisions

- The change must have no visible impact for users.
- On overlapping comments, remove all the repeated work that can go with identical output, callers included, and claim only the measured times.

## Impacts

No visual change: the output is identical for valid and malformed input.

## Test plan

- [x] New or changed tests: hostile inputs with a time limit, and seeded comparisons with the former scans
- [x] Requirements: SwRS updated, markers in code and tests, `just requirements-update`
- [x] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`
- [x] Local gates at `e21c1a0e`: `just check` without the unit and release-test steps, passed; the comment test files passed. At `5e24588f`: unit tests 8,067 passed, 4 failed only because the web bundle was not built (they pass once built); `just preflight` did not finish within 30 minutes on Windows, its release tests fail on a local Node shim, and `npm audit` reports the `es-toolkit` advisory already on the base branch.
- [ ] Review
- [ ] Verified
- [ ] CI green

</details>

## Internal references

CR-665 read-hostile-comment-threads-and-svg-styles

🤖 Generated with [Claude Code](https://claude.com/claude-code)
