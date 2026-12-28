## Summary

The requirements site showed no whole-path test for the three GitHub Flavored Markdown use cases: of their five paths, four had nothing under "Tested by" and none had anything under "Accepted by". Each path now has a walk in both columns. The GFM requirement scenarios that no test marked now have one, and markers that named the wrong scenario are moved.

No file under `src/` changes.

## Deliverables

| Path | Tested by (the Studio's host over files in memory, in Chromium) | Accepted by (real VS Code) |
| --- | --- | --- |
| Read highlighted code | `test/walks/gfm.test.ts` | `code-blocks.acceptance.ts` |
| Review a diff | `test/walks/gfm.test.ts` | `code-blocks.acceptance.ts` |
| Copy a code sample | `test/walks/trust.test.ts` | `trust-security.acceptance.ts` |
| Paste a link and a table | `test/walks/gfm.test.ts` | `gfm.acceptance.ts` |
| Alerts and raw HTML tables | `test/walks/gfm.test.ts` | `gfm.acceptance.ts` |

Both columns read the result through the same assertions (`test/shared/gfmReading.ts`): text, position, size and computed style.

## Changes

- Five walks and their acceptance tests. The two existing trust tests that copy a code block also check the button's place and label, the exact clipboard text and the keyboard way.
- The acceptance matrix of CI gains `code-blocks` and `gfm`, with the same time limits as the other shards.
- Scenarios without a test are marked, completed or written, among them `test/page/gfmLayoutInChromium.test.ts` (run by `test:breakout`) and `test/core/render/rawHtmlTables.test.ts`.
- Markers that named the wrong scenario are moved. The visual GFM gallery no longer counts as a use case test; its assertions carry the scenarios they check.
- Requirement rows and notes are corrected where they disagreed with the product or credited a test with something it did not check.

## Impacts

No visual change: tests, CI and requirement files only.

## Blast radius

- **1**: local and isolated; a plain `git revert` restores the previous behaviour.

Grade: 1. Tests, one CI matrix and requirement files.

## Autonomous decisions

- The diff panel has a 1 px border and rounded corners with the dark code background (the default), and square corners with no border without it. The product is kept and the requirement rows now say so.
- In forced colours the diff's added lines use the system `Highlight` colours and removed lines `Mark`; the requirement row said the opposite. The product is kept and the row corrected.

## Test plan

- [ ] New or changed tests: each new walk was seen to fail with its path broken in `src/` (breaks not committed): code lines not highlighted, diff additions not classified, bare addresses not linked, the note alert renamed, table spans forced to 1, the copied text altered.
- [ ] Requirements: SwRS rows corrected, markers added and moved, `just requirements-update`, dated log entry.
- [ ] Changelog: No user-facing change
- [ ] Local gates: `just check`
- [ ] Review
- [ ] CI green
