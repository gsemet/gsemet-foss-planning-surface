## Summary

A Markdown document written to be hostile could freeze the Studio while it read review comment threads or an SVG picture. The Studio no longer repeats that work, and every document, hostile or not, is meant to give exactly the result it gave before.

## Deliverables

```mermaid
flowchart LR
  A["SVG style values"] --> S["sanitizer: cut a final !important without backtracking"]
  B["Thread bodies and lines"] --> T["one walk back from the end for trailing spaces and line breaks"]
  C["Overlapping thread comments"] --> R["shared text read once, closing lines looked up once"]
  R --> K["callers look at each line or outer comment once"]
```

"Overlapping comments" are several comment openings before one `-->`: each opening gives an entry that runs to the same end.

## Changes

- Trailing spaces, tabs and line breaks are removed by walking back from the end of the string, not by a regular expression (`trimEnds.ts`).
- The SVG sanitizer removes `!important` without the backtracking expression.
- Thread blocks that end at the same `-->` share one reading of the text; the `-->`, `</comment>` and `</target>` searches are not restarted (`inFileThreads.ts`, `inFileBlockRead.ts`).
- The code that goes over the comment list (blank lines, find and replace, repair, move, placement) no longer repeats work for overlapping entries (`overlappingComments.ts`).

## Impacts

No visual change: the output of each function is meant to stay identical for valid and malformed input.

## Blast radius

- **2**: shared comment-reading code used by the preview, edits and repair; a plain revert restores the previous behaviour.

Grade: 2

## Autonomous decisions

- The block reading moved to its own file, `inFileBlockRead.ts`.

## Known gaps

- One finding of the security report, the repeated reading of overlapping comments, is not fully closed: dropping those comments from the list, or correcting their line numbers, would change the threads or blank lines shown.
- A crafted file where many overlapping blocks each read a large image target can still be slow: that text is joined and read once per target line, up to 1,000 times, as before.
- Each of up to 1,000 overlapping threads can still list up to 200 messages, and that list is still copied and sent to the preview.

## Test plan

- [ ] New or changed tests (they fail on the previous code)
- [ ] Requirements: SwRS updated, markers in code and tests, `just requirements-update`
- [x] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`
- [ ] Local gates:
- [ ] Review
- [ ] CI green

## Internal references

CR-665 read-hostile-comment-threads-and-svg-styles

🤖 Generated with [Claude Code](https://claude.com/claude-code)
