## Summary

Editing a label of a Mermaid diagram was hidden behind a double-click that nothing announced, and it opened a form field laid over the box. The tooltip of a picked element now offers **Edit** with the hint "Double-click to edit", and while typing, the text sits in the place of the label and looks like it.

## Deliverables

| Picked element | Tooltip |
| --- | --- |
| a double-click at that point would open the field | **Comment**, **Edit**, "Double-click to edit" |
| any other element that can be commented | **Comment** alone, as before |

The field takes the label's font, colours, place and background, is centred on it, and widens and then wraps as the text grows. Keys, refusals and the text written to the source are unchanged. Before and after screenshots are under Impacts.

## Changes

- One function decides whether an element can be edited, for both the double-click and the **Edit** button.
- The field is a `<textarea>` that behaves as the one-line input did: no line break can be typed.
- New page modules for the tooltip, the field and the look of the drawn label.
- The tooltip keeps clear of the floating preview toolbar, and the open field is painted over it.
- Requirements, user guide and changelog updated.

## Impacts

The same diamond, before and after, clicked (tooltip) and double-clicked (edit mode), light and dark:

| | Before (7f70039, same page and style code as 09acf15) | After (8954367) |
| --- | --- | --- |
| tooltip, light | ![before tooltip light](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/af95f545f0064a463a3c3c52196b50081b92a7bd/before-tooltip-light.png) | ![after tooltip light](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/af95f545f0064a463a3c3c52196b50081b92a7bd/after-tooltip-light.png) |
| tooltip, dark | ![before tooltip dark](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/af95f545f0064a463a3c3c52196b50081b92a7bd/before-tooltip-dark.png) | ![after tooltip dark](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/af95f545f0064a463a3c3c52196b50081b92a7bd/after-tooltip-dark.png) |
| edit, light | ![before edit light](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/af95f545f0064a463a3c3c52196b50081b92a7bd/before-edit-light.png) | ![after edit light](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/af95f545f0064a463a3c3c52196b50081b92a7bd/after-edit-light.png) |
| edit, dark | ![before edit dark](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/af95f545f0064a463a3c3c52196b50081b92a7bd/before-edit-dark.png) | ![after edit dark](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/af95f545f0064a463a3c3c52196b50081b92a7bd/after-edit-dark.png) |

## Blast radius

Grade: 1. The change stays in the preview page (no host, protocol or source-writing change); a `git revert` restores the previous behaviour.

## Test plan

- [x] New or changed tests (Chromium page tests, visual scenarios, real VS Code input test), at 8954367
- [x] Requirements: SwRS updated, markers in code and tests, `just requirements-update`, at 8954367
- [x] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`, at 8954367
- [x] Local gates: `just check` passed at 8954367
- [x] Review: approved at 8954367
- [x] CI green at 8954367, including the heavy run with real VS Code

## Known gaps

- The wrapping width follows Mermaid's default, not an author's own `wrappingWidth`.
- The animated clip in the user guide still shows the old field.
- In a window too small for any clear spot, the tooltip stays under the floating toolbar.

## Autonomous decisions

- A pasted line break acts as it did in the former input: trailing ones are removed, others become a space.
- The tooltip goes below the element when there is no room above.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
