## Summary

A Markdown document written to be hostile could freeze the Studio, or run it out of memory, while it read review comment threads or an SVG picture. The Studio now does almost all of that work only once (see Known gaps), and every document, hostile or not, gives the same result as before.

## Deliverables

```mermaid
flowchart LR
  A["SVG style values"] --> S["sanitizer: cut a final !important without backtracking"]
  B["Thread bodies and lines"] --> T["one walk back from the end for trailing spaces and line breaks"]
  C["Overlapping thread comments"] --> R["shared text read once, closing lines looked up once"]
  R --> K["callers look at each line or outer comment once, the cached copy shares strings"]
```

"Overlapping comments" are several comment openings before one `-->`: each opening gives an entry that runs to the same end. A thread is stored in the Markdown file either inline (a `<!-- THREAD` comment) or as a thread block (a `<!-- COMMENT:…:thread` comment).

Time to render the preview and read the comment list, one machine, base `b25bc32` and head `2435df0` (measured before the restack; this change's code and tests are identical since). For the seven hostile documents, the results of both were identical wherever the base finished.

| Document | Size | Base | Head |
| --- | --- | --- | --- |
| 3,000 openings, one `-->` | 63 kB | 509 ms | 38 ms |
| 3,000 openings, each with `<target>` | 90 kB | 7,559 ms | 71 ms |
| 3,000 openings, each with a `<comment>` line | 255 kB | 13,791 ms | 60 ms |
| 40,000 openings, one `-->` | 840 kB | out of memory | 217 ms |
| SVG style with a very long run of spaces | 200 kB | 27,934 ms | 14 ms |
| Inline thread message with very long runs of blank lines | 150 kB | 18,428 ms | 118 ms |
| Thread block line with a very long run of spaces | 200 kB | 25,502 ms | 10 ms |
| Ordinary document with 300 threads, comment list | 198 kB | 1,720 ms | 1,714 ms |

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
- One of the new time tests (many `<target>` lines) takes the base 4.2 to 5 times its limit, a little under the 5 times aimed for; it still fails on the base.

<details>
<summary>Details</summary>

## Changes

- Trailing spaces, tabs and line breaks are removed by walking back from the end of the string, not by a regular expression (`trimEnds.ts`).
- The SVG sanitizer removes `!important` without the backtracking expression.
- Thread blocks that end at the same `-->` share one reading of the text; the `-->`, `</comment>` and `</target>` searches are not restarted (`inFileThreads.ts`, `inFileBlockRead.ts`).
- The code that goes over the comment list (blank lines, find and replace, repair, move, placement, marker lines, thread-only updates, the source read) no longer repeats work for overlapping entries (`overlappingComments.ts`).
- The cached thread read shares strings (`inFileSource.ts`).

## Human decisions

- The change must have no visible impact for users.
- On overlapping comments, remove all the repeated work that can go with identical output, callers included, and claim only the measured times.

## Impacts

No visual change: the output is identical for valid and malformed input.

## Test plan

- [x] New or changed tests: hostile inputs with a time limit (each over its limit on the base), and seeded comparisons with the former scans
- [x] Requirements: SwRS updated, markers in code and tests, `just requirements-update`
- [x] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`
- [x] Local checks at `bcf0d06` (same tree as `35c5321`): `just check` passed. Earlier, at `2435df0`: compile, targeted tests (916 passed, 0 failed, 1 todo) and the requirements log check passed. Before the rebase onto #781: `npm audit` passed, `just check` without the unit and release-test steps passed, and unit tests had 8,067 passed and 4 failed because the web bundle was not built (those pages' tests pass once it is). `just preflight` does not finish on this Windows machine: a unit test waits forever when the web bundle is missing, and release tests fail on a local Node shim; CI runs its stages.
- [x] Review: the code was approved, and the restack with a changelog conflict was approved at `35c5321`
- [x] Verified at `35c5321`
- [x] CI green at `35c5321`

</details>

## Internal references

CR-665 read-hostile-comment-threads-and-svg-styles

🤖 Generated with [Claude Code](https://claude.com/claude-code)
