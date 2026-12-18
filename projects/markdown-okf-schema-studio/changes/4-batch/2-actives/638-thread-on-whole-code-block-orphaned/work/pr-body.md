## Summary

A comment thread that surrounds a whole fenced code block (two markers on their own lines around the block, no `<target>`) was listed in "Orphaned comments" with "no quoted text", and the block showed nothing, so a reviewer could not see what the comment was about. The preview now highlights the whole block and shows the comment badge on the line below it, the way diagrams show it. A thread on one or more lines of code (a `<target kind="code">`) still highlights exactly its passage.

The same change fixes the flaky test "a preference the reader sets is still set after the application's page reloads" (`hostBridgeInChromium`).

## Deliverables

| The document holds | Before | After |
| --- | --- | --- |
| Markers around one code block, no `<target>` (CFM example 20) | Listed in "Orphaned comments"; the block shows nothing | The block's frame is outlined, the badge stands below it, a click or Enter/Space opens the popover |
| The same thread, resolved | Orphaned | Resolved (dimmed) outline and badge |
| Markers around text and code blocks | Only the text is highlighted | The text and every code block between the markers are highlighted |
| A second thread on the same block | Orphaned | Its own badge beside the block; the first thread keeps the outline |
| A code target whose block is gone | Orphaned | Badge beside the block, "Target not found" in the popover |
| A `<target kind="code">` on lines | Exactly those characters | Unchanged |
| Comments hidden, or HTML export | n/a | No outline, no badge, no comment attribute: plain code |

The outline moves no edge of the code block or of its text. Selecting text by dragging in the highlighted block neither opens nor closes the popover, and "Set target" stays offered on the thread.

CFM 0.1 example 20 now states the highlighted block, and "What a thread can be attached to" states the difference between a thread on a whole block and a thread on a passage. The site capture of that example requires the highlight on the code block itself, so the gap cannot come back unseen (the `display: orphaned` deviation field is gone).

## Changes

- Cause: the renderer writes `data-line` on the `code` inside the `pre`; the planner refused that element because its parent is under a skipped ancestor, so the thread fell to "orphan". The old unit test used a bare `pre` and hid it.
- The planner takes the `pre` of each code block between the markers as part of the thread's place; the first thread in file order owns a block, a later one gets a badge. The placement code frames the `pre` like a picture and restores its own copy-button tab stop when the thread goes. The click that ends a drag selection no longer toggles the popover.
- Styles: outline-based highlight (open, resolved, focus ring), hidden with comments off; the content signature of a width measure and the HTML export treat a highlighted `pre` like a highlighted picture.
- `hostBridgeInChromium`: the test waited for any stored key of the Studio prefix, which the view preferences write at start, about 84 ms before the theme key; the page could reload before the theme was stored (20 failures in 30 runs of the test alone on the base). It now waits for the theme key with its value. No retry, skip or longer timeout, and the assertion is unchanged.
- Requirements, user documentation and changelog follow the behaviour.

## Impacts

User-visible: a thread on a whole code block is seen on the block. Screenshots are the real preview page rendered in Chromium (light theme), before at `56fb156` and after at `7cdbc1a`.

CFM example 20 before (orphaned), after, and after with the popover open:

![before: orphaned](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/133b721ae0e0eff05c09b859a6fecf0cf744d71d/before-e20-white.png)
![after: block outlined, badge below](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/133b721ae0e0eff05c09b859a6fecf0cf744d71d/after-e20-white.png)
![after: popover open](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/133b721ae0e0eff05c09b859a6fecf0cf744d71d/after-e20-white-popover.png)

Dark theme, a resolved thread, and the block inside surrounding content:

![after, dark](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/133b721ae0e0eff05c09b859a6fecf0cf744d71d/after-e20-dark.png)
![resolved](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/133b721ae0e0eff05c09b859a6fecf0cf744d71d/after-block-resolved-white.png)
![in context](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/133b721ae0e0eff05c09b859a6fecf0cf744d71d/after-block-in-context-white.png)

A thread on lines of code (CFM example 21), before and after, unchanged:

![before](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/133b721ae0e0eff05c09b859a6fecf0cf744d71d/before-e21-white-popover.png)
![after](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/133b721ae0e0eff05c09b859a6fecf0cf744d71d/after-e21-white-popover.png)

## Blast radius

Grade: 2. The planner, placement and click handling of comment threads are shared code; a revert restores the previous behaviour, and the real-render tests cover each case.

## Autonomous decisions

- `literalinclude` alone between the markers is already a text highlight on the built-in render (not orphaned): kept as is, with a regression test.
- A `$$` math block alone is still highlighted as text and a diagram still shows the badge: unchanged.

## Known gaps

- **UNVERIFIED:** the screenshots come from the Chromium render of the preview page, not from a real VS Code window.
- **UNVERIFIED:** a `literalinclude` between the markers under the Sphinx engine was not tested.
- A document whose threads surround text only still pays the code-block search on the children skipped during the page walk; no figure was measured.

<details>
<summary>Details</summary>

## Human decisions

- The whole block is highlighted and shows the existing badge; a thread on lines keeps its passage highlight; the CFM page states the difference.
- Text plus code blocks between the markers: both are highlighted.
- A second thread on a block, a code target whose block is gone: badge, no orphan.
- The flaky test is fixed with a proof of its cause first.

## Test plan

- [ ] New or changed tests (they fail on the previous code): real-render Chromium cases in `commentHighlightBlocksInChromium`, the planner unit tests, the export test, the CFM display capture
- [ ] Requirements: SwRS-MDOKFSTUDIO-REVIEW-047 (S3, S7), -060 (S3), -010 (S8), -027 (S7) updated, markers in code and tests, `just requirements-update`
- [ ] Changelog: one line under `## Unreleased`
- [x] Local gates at `5d94de1`: `just check` pass (before the first push)
- [x] Evidence: before at `56fb156`, after at `7cdbc1a`
- [x] Review: approved at `5d94de1` (conflict move), `3968e8c` (rounds); the later commits changed a baseline hash and one changelog line only
- [x] Verified at `7cdbc1a`; the next commit changes one changelog line
- [ ] CI green at `64e322e`

</details>

## Internal references

CR-638, batch-15.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
