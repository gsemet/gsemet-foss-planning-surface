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

Screenshots are being captured at the pushed head.

## Blast radius

Grade: 1. The change stays in the preview page (no host, protocol or source-writing change); a `git revert` restores the previous behaviour.

## Test plan

- [x] New or changed tests (Chromium page tests, visual scenarios, real VS Code input test), at 3d33fd5
- [x] Requirements: SwRS updated, markers in code and tests, `just requirements-update`
- [x] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`
- [x] Local gates: `just check` passed at 3d33fd5; targeted tests and the real VS Code input test for the toolbar fix at cf2dd54
- [x] Review: approved, committed as cf2dd54
- [ ] CI green

## Known gaps

- The wrapping width follows Mermaid's default, not an author's own `wrappingWidth`.
- The animated clip in the user guide still shows the old field.
- In a window too small for any clear spot, the tooltip stays under the floating toolbar.

## Autonomous decisions

- A pasted line break acts as it did in the former input: trailing ones are removed, others become a space.
- The tooltip goes below the element when there is no room above.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
