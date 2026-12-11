## Summary

In a code block, a long line ran into the right border: it was cut at the border when the block was at the start of its scroll, and its last character touched the border at the end of the scroll. A code block now keeps a 1em margin on the right, like the one on the left, at every scroll position and in every width mode.

## Deliverables

Every code block keeps the margin: dark or light, numbered or not, diff, emphasized lines, with a file name or a caption, nested in a list or an admonition. Long lines still scroll; nothing wraps.

The block stays the box that scrolls, so its horizontal scrollbar stays on its bottom border:

```mermaid
flowchart LR
  pre["pre: scroll box, a two-column grid"] --> code["code: spans both columns"]
  pre --> pad["right padding: part of the scrollable width"]
  pre --> cover["pre::after: 1em sticky cover in the block's own background"]
```

- A line that fitted the block but ended within the right 1em now scrolls, with a horizontal scrollbar. In Auto width, a top-level block widens by 1em instead, while there is room.
- A find match or a navigated range in a code block is scrolled far enough to the side that the margin does not hide it.

## Autonomous decisions

- A light diff block gets the right margin only; it has no left inset, which is unchanged and out of scope.
- The horizontal scrollbar stays on the bottom border of the block, so the block stays the scroll box.
- In a block that is not a diff, a line highlight spans the whole long line, because the line is now part of the scrollable width.
- A find match or navigated range in a code block is revealed with a margin of at least one font size, so the right margin cannot hide it.
- A file name stays on one line in a block that scrolls: letting it wrap made a block in a table cell or a flex item wider than before.

## Changes

- `src/core/preview/styles/codeBlockStyles.ts`: the margin, for plain and diff blocks, with forced-colour rules.
- `src/core/preview/styles/contentBlockStyles.ts`, `src/core/directives/admonition.ts`, `tableStyles.ts`, `htmlBlockStyles.ts`, `incomingChangeStyles.ts`: colour variables so that the cover matches the background behind it.
- `src/page/modules/revealInline.ts`: the reveal margin in a code block is at least one font size.
- Tests: a new real-browser test, `test/page/codeBlockRightMargin.test.ts`, plus new cases in the stylesheet, Auto width and find tests, and one visual scenario.
- Existing tests change only as follows: the Auto width test gains assertions; the find test's fake computed style also returns a font size, which the reveal now reads; the code block comfort fixture has one more block, so its counts go up by one and the scenario total goes from 562 to 563; the `test:breakout` script lists one more file; the pinned length and digest of the comment stylesheet change with two new colour lines, and the secret scan allowance for that digest follows.

## Impacts

- In a block that is not a diff, a line highlight now covers the whole long line, not only the visible width.
- A file name longer than a block that scrolls now stays on one line and scrolls with the code.
- The HTML export shares the same stylesheet.
- Before and after screenshots follow.

## Blast radius

Grade: 2. The styles apply to every code block of the preview and of the HTML export; a plain `git revert` restores the previous behaviour.

## Known gaps

- A real VS Code window was not checked by hand.
- The HTML export was not checked by itself.
- A file name wider than a block that scrolls no longer wraps: it stays on one line and scrolls with the code.
- With a translucent code colour and two nested tinted boxes around a block, only the innermost tint shows in the margin.
- During the highlight animation of an updated block, the 1em strip on the right is not tinted.
- On a tinted diff line, the strip can differ from the line by one colour level.

## Test plan

- [x] New or changed tests (they fail on the previous code)
- [x] Requirements: SwRS updated, markers in code and tests, `just requirements-update`
- [x] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`
- [x] Local gates: `just preflight` passed at `a506e39` (on Windows it runs the static and security stages; CI runs the visual and real VS Code stages)
- [x] Review: approved, committed as `a506e39`
- [ ] CI green

## Internal references

CR-608 code-block-right-margin

🤖 Generated with [Claude Code](https://claude.com/claude-code)
