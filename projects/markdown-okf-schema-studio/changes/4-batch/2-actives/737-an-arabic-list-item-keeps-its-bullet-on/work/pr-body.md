## Summary

In a list mixing Arabic or Hebrew and English items, a right-to-left item had its text on the right but its bullet or number on the left, far from the text; its checkbox or radio control touched the text, outside the right edge of the column. Each item now follows the direction of its own text: the bullet, number, checkbox or radio control of a right-to-left item is on the right, beside the text, in the preview and in an exported HTML file.

## Deliverables

| Item | Before | After |
| --- | --- | --- |
| Arabic or Hebrew item, bulleted or numbered, nested or in a quote | Marker on the left, text on the right | Marker on the right, inside the column |
| Right-to-left task or radio choice | Box touching the text, outside the right edge of the column | Box inside the column, with a gap before the text |
| Right-to-left entry of a `[TOC]` | Marker on the left | Marker on the right |
| English item | Correct | Same place |
| Code block, table, formula, note or picture inside a right-to-left item | Left to right, except when a block of the item, such as a code comment, gave the whole item its right-to-left direction: then code punctuation moved and table columns were swapped | Left to right |
| Code or formula inside right-to-left text, in a list or not | Punctuation painted on the wrong side | Reads left to right |
| English item nested in an Arabic one | Correct | Starts at the same place, with less room on the right, so a long line wraps sooner |

## Changes

- The sanitizer no longer gives its own direction to the first paragraph or heading of a list item, so the item takes its direction from that text. A direction written by the author is kept.
- The preview style sheet indents an item whose direction differs from the direction of its list on its own starting side. The lists of the properties table are not concerned.
- The other blocks of such an item (code, tables, notes, pictures) keep reading left to right; a nested list follows the item.
- Code and formulas always read left to right, also in right-to-left paragraphs, quotes and table cells.
- The space after a checkbox or radio control is on the side of the text.
- The message shown when a box change is refused no longer turns a right-to-left item to left-to-right while it is shown.

## Impacts

Right-to-left list items change place; left-to-right items do not move. Files exported before must be exported again. The first lines of a page flow around the toolbar, so a right-to-left item there ends a little before the others, as a right-to-left paragraph already does.

Lists at 900 px:

| Before (2308f56) | After (a847d01) |
| --- | --- |
| ![before, lists at 900 px](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/0b9e38b245bb1ce67a7b9e778e944961c0c291d4/before-lists-900.png) | ![after, lists at 900 px](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/0b9e38b245bb1ce67a7b9e778e944961c0c291d4/after-lists-900.png) |

Lists at 460 px (nothing scrolls sideways):

| Before (2308f56) | After (a847d01) |
| --- | --- |
| ![before, lists at 460 px](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/0b9e38b245bb1ce67a7b9e778e944961c0c291d4/before-lists-460.png) | ![after, lists at 460 px](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/0b9e38b245bb1ce67a7b9e778e944961c0c291d4/after-lists-460.png) |

Code, table and formula in a right-to-left item, at 900 px:

| Before (2308f56) | After (a847d01) |
| --- | --- |
| ![before, other blocks of an item](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/0b9e38b245bb1ce67a7b9e778e944961c0c291d4/before-blocks-900.png) | ![after, other blocks of an item](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/0b9e38b245bb1ce67a7b9e778e944961c0c291d4/after-blocks-900.png) |

## Blast radius

- **2**: the sanitizer and the preview style sheet are used by every rendered page; a plain revert restores the previous behaviour.

Grade: 2

## Test plan

- [x] New or changed tests (at a847d01; they fail on the code of 2308f56): the item direction, the other blocks of an item, inline code and formulas, the table of contents and aligned figures
- [x] Requirements: software requirements updated, markers in code and tests, `just requirements-update`
- [x] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`
- [x] Local gates: `just check` passed at a847d01
- [x] Review: independent review approved at c4aaacb, committed as a847d01
- [x] CI green at a847d01

## Autonomous decisions

- An English item nested in an Arabic one keeps its place but has less room on the right.
- An Arabic item nested in an English one ends where a top-level Arabic item ends; only the shape of its bullet shows the level.
- Radio choice lists and the `[TOC]` follow the same rule as other lists.

## Known gaps

- Block quotes are not changed: a right-to-left quote keeps its bar on the left.
- The requirement text says a picture in a right-to-left item stays on the left; a picture aligned right or centred by its author keeps that alignment.
- An item that starts with something other than a paragraph or a heading (a quote, a code block, a table) keeps its bullet where it was.
- The handles that move list items in edit mode stay on the left of the list.

## Internal references

CR-737. Stacked on the pull request of CR-735.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
