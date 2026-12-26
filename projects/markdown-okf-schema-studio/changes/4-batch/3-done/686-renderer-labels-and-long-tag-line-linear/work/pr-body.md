## Summary

A document with thousands of `(label)=` lines, or with one very long line of tags that are never closed, kept the preview waiting for seconds after each keystroke in two steps of the renderer. The time of both steps now grows in proportion to the text. The rendered HTML is the same, byte for byte.

## Deliverables

Each step timed alone, on one machine (AMD Ryzen 7 7800X3D, Windows, Node 24.22.2, median of 3 runs). These figures are a report; no test depends on them.

| Input | Before | After |
| --- | --- | --- |
| Anchor icon ids, 2,000 labels (1.1 MB of HTML) | 599 ms | 2.3 ms |
| Anchor icon ids, 4,000 labels (2.2 MB of HTML) | 2,123 ms | 7.4 ms |
| Anchor icon ids, 8,000 labels (4.4 MB of HTML) | 7,912 ms | 7.2 ms |
| Tags of a line, one line of `<a `, 50 KB | 243 ms | 0.2 ms |
| Tags of a line, one line of `<a `, 100 KB | 1,041 ms | 0.6 ms |
| Tags of a line, one line of `<a `, 200 KB | 5,502 ms | 0.9 ms |

## Changes

- `resolveAnchorIds` reads the ids of the page once into a set, instead of searching the whole page for each label.
- `splitIntoRenderChunks` reads the tags of a line only up to its last `>`, since no tag can end after it. The tag expression and the places where a document is cut do not change.
- Cost tests with no clock count the characters each scan reads at two sizes; seeded comparisons check both scans against the previous code.
- Two requirements each get one new scenario.

## Impacts

No visual change: the HTML is identical. At `f819ef2`, 1,786 documents rendered before and after (1,141 tracked Markdown files and 645 generated ones) gave no difference in HTML, chunks or diagnostics.

## Blast radius

Two functions of the renderer, used for every page; a plain `git revert` restores the previous behaviour.

Grade: 1

## Autonomous decisions

- The new requirement scenario for the anchor icons was to say that no id is duplicated. It says that an icon does not repeat an id that a heading or figure already carries, and a known issue records repeated labels: the rendered HTML had to stay the same.

## Known gaps

- Other very long lines can still be slow: the citation and role scans of the upstream `markdown-it-myst` on one long line are not changed.
- The work on the footnotes at the end of a page is not changed.
- Thousands of unclosed tags still overflow the stack.
- A label written on two paragraphs, or on two headings, still repeats its id in the page, as before. It is now recorded as a known issue of the requirement.
- Neighbouring scans of the same kind were found and not fixed:

  | Place | Input | Measured |
  | --- | --- | --- |
  | `FOOTNOTE_SYNTAX` in `incrementalRender.ts` | `[^` repeated | expression alone: 50 KB 2.4 s, 100 KB 10.1 s |
  | `DIRECTIVE_NAME_OR_LABEL` in the same file | `:name: a`, many spaces, `b` | expression alone: 50 KB 3.1 s, 100 KB 12.9 s |
  | `BRACKET_TEXT` in the same file | `[` repeated | expression alone: 50 KB 4.1 s, 100 KB 20.5 s |
  | `normalizeAnchors` in `mystInlineTransforms.ts` | consecutive labels with no block between them | each label walks over the labels after it; 8,000 labels took 458 ms |

- The gain per keystroke in a real VS Code window was not measured; only the two functions were timed.

## Test plan

- [x] New or changed tests: one cost test per step, with no clock. Characters read per character, at two sizes: labels 101 then 201 before, 2 then 2 after; tags 109 then 209 before, 8 then 8 after (before at `0a076aa`, after at `f819ef2`). Both fail on the previous code. Two seeded comparisons with the previous code (20,000 texts; 600 documents) give the same results.
- [x] Requirements: SwRS updated, markers in code and tests, `just requirements-update`
- [x] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`
- [x] Local gates: `just check` passed at `f819ef2`, before the restack
- [x] Review: approved at `f819ef2`, and the restack at `5d28578`; the restack approved at `dd299b5`
- [x] Verified at `dd299b5`
- [x] CI green at `dd299b5`

## Internal references

CR-686 linear-scans.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
