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
- SwRS-MDOKFSTUDIO-REVIEW-227, scenario S1: the block-type table and verification notes.

## Impacts

No visual change. No behaviour changes in `src/`.

## Blast radius

Grade: 1. Tests and a requirement only; a plain `git revert` restores the previous state.

## Test plan

- [x] New or changed tests (they fail on the previous code): proved only that they can fail: emptying the
      phrasing-parent set in `convertThreadMarkers` makes 7 of the 36 tests of the two files fail. They pass
      on the unchanged code, which is the point of this PR.
- [x] Requirements: SwRS-MDOKFSTUDIO-REVIEW-227 (S1) updated, `@tests_req` markers in the new tests, no source file changed so no `@implements_req` moves, `just requirements-update`
- [x] Changelog: No user-facing change
- [x] Local gates: `just check` passes at 458cdc39 (unit, contracts, security, requirements lint included); the 3 touched test files: 53 tests, 0 skipped.
- [ ] Review
- [ ] CI green

## Known gaps

- The report is not reproduced. Still possible, not testable here: the Comments toolbar button was off
  in the reporter's window (it hides every highlight), a different Studio build, or the live flow in a real
  VS Code window.
- In "Current theme" mode, a theme whose find-match colour is transparent hides every highlight, with no
  fallback to a visible colour. Not changed here.

## Autonomous decisions

- The change was reduced to tests and the requirement because no failing case exists.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
