## Summary

A review thread that sits in a heading (`### D01. <!-- COMMENT:…:start -->…`) or after a bold lead
(`**Rejected.** A <!-- COMMENT:…:start -->…`) was reported as not highlighted in the preview. Rendering
both sources through the real pipeline and the page in Chromium shows the highlight placed and painted
exactly on the words between the markers, in every block type tried. This PR could not reproduce the
report, so it changes no behaviour: it pins the general rule (every anchored range is highlighted, in any
block, and pressing it opens the thread) with one test per block type and writes the rule in the
requirement.

## Deliverables

What the reader gets: tests and a requirement table that fail if a block type stops being highlighted.

| Block holding the markers | Highlighted words | Pressing the mark |
| --- | --- | --- |
| heading, heading that starts with `D01.` | exactly the words between the markers | opens the thread |
| paragraph that opens with bold text | same | same |
| list item (also after a bold lead) | same | same |
| table cell (also after a bold lead) | same | same |
| quote (also after a bold lead) | same | same |
| definition term, note line, link text, link in a heading | same | same |

## Changes

- `test/page/commentHighlightBlocksInChromium.test.ts` (new, 9 tests): one test per block type above, the
  two sources of the report verbatim (front matter, thread bodies, LF and CRLF), and the colour drawn in
  the Dark, White and Cream modes. Each asserts the exact highlighted words, no badge, no orphan entry, a
  painted background, and that pressing the mark opens the popover.
- `test/core/render/commentMarkers.test.ts`: the HTML of the two sources without the hidden marker
  elements equals the HTML of the same sources without markers, heading ID included.
- SwRS-MDOKFSTUDIO-REVIEW-227, first scenario: the block-type table and verification notes.

## Impacts

No behaviour change in `src/`. The preview of the two sources of the report, with the highlights drawn
on `D01. One daemon per user, thin clients around it` and on `self-contained CLI` (Cream, then Dark):

![Cream mode: both ranges highlighted](https://github.com/user-attachments/assets/70c48140-ea4e-49cb-83ff-90a0544650b4)

![Dark mode: both ranges highlighted](https://github.com/user-attachments/assets/e3f1dcef-667a-4060-922b-a90600d36748)

These are captures of the unchanged code: before and after look the same.

## Blast radius

Grade: 1. Tests and a requirement only; a plain `git revert` restores the previous state.

## Test plan

- [x] New or changed tests (nothing fails on the previous code, since no case reproduces the report; they can fail): emptying the
      phrasing-parent set in `convertThreadMarkers` makes 9 of the 36 tests of the two files fail. They pass
      on the unchanged code, which is the point of this PR.
- [x] Requirements: SwRS-MDOKFSTUDIO-REVIEW-227 (S1) updated, `@tests_req` markers in the new tests, no source file changed so no `@implements_req` moves, `just requirements-update`
- [x] Changelog: No user-facing change
- [x] Local gates: `just check` passes at 458cdc39 (unit, contracts, security, requirements lint included); the 2 changed test files and the neighbouring `commentInContainerInChromium` test: 53 tests, 0 skipped.
- [x] Review: approved at 970f3d09, committed as 458cdc39; verification passed at 458cdc39
- [x] CI green: `gh pr checks 649` at 458cdc39: static, static-windows, security, viewer-graph, visual (4 jobs) pass; the real-window jobs run on `main` only

## Known gaps

- The report is not reproduced. Still possible, not testable here: the Comments toolbar button was off
  in the reporter's window (it hides every highlight), a different Studio build, or the live flow in a real
  VS Code window.
- Emptying only the `heading` entry of the phrasing-parent set fails the render test of the marker-free HTML,
  but none of the Chromium heading tests; the render test is the guard for headings.
- In "Current theme" mode, a theme whose find-match colour is transparent hides every highlight, with no
  fallback to a visible colour. Not changed here.

## Autonomous decisions

- The change was reduced to tests and the requirement because no failing case exists.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

