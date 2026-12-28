# CR-709 rebase onto origin/main (from 8b1b9ce0)

- Rebase: done, 8 commits, head be19068f, no merge commit (`just check-no-merge-commits` passed), clean, not pushed.
- Fast gate: `just check` -> passed, exit 0 (work/gates/cr-resolve-check-2.txt). `just dev` and `just requirements-update`: exit 0.
- Also run: rawCopyChrome, blockEditor, localPaths and percentCommentLine InChromium tests, 36 of 36 pass.
- Recount of the editing scope: 141 SwRS, 745 scenarios, 0 without a tests marker.
- Not run: visual captures, real VS Code tests.
- open: none
- To look at (main's behaviour, not changed): see "Seen on main" below.

## Conflicted hunks

- package.json (test:breakout), test/build/test_workflows.py: union of the two lists (blockEditorInChromium, rawCopyChromeInChromium added to main's).
- scripts/marker-baseline.json: the CR's lower count for blockMove.test.ts; no commentAnchors entry (main removed it).
- test/core/protocol/pageToHost.test.ts: main's FM-036 markers on the save test; EDIT-042#S4/S5 stay where the CR moved them.
- test/page/fmtableReqFrontmatter.requirements.test.ts: both sides' tests.
- test/page/fmtableReqTable.requirements.test.ts: the CR's added marker lines.
- test/page/modules/inlineThread.test.ts, labelRename.test.ts, test/session/renderReq.labelRename.requirements.test.ts: both sides' markers and tests.
- test/page/modules/editActions.test.ts: main's markers (REVIEW-028, EDIT-123#S3); dropped EDIT-130#S4/S5 here, about checkbox and option, marked elsewhere.
- test/page/modules/editPalette.test.ts: TABLE-022 markers deduplicated.
- test/page/runtimeSaveEnds.test.ts: the CR's EDIT-053#S3 replaces #S1; duplicates removed as main did.
- test/page/runtimeRawCopy.test.ts: main's two titles and behaviour. The CR's chrome test is rewritten to it (CR-719: the page now takes these copies and puts the shown text, no longer leaves them to the browser); it keeps "the current side is taken".
- requirements/tiers/log.md: the CR-709 entry put first under 2026-12-28, apart from main's.
- EDIT-003, 059, 060: tested_in_files and verification notes of both sides. EDIT-055: main's note plus the CR's chrome and old-side case.

## Changes added to the last commit for main's new work

- test/page/runtimePaletteActions.test.ts reached 1501 lines: the card and grid form tests moved unchanged, with markers, to test/page/runtimeDirectiveForms.test.ts; EDIT-125 and EDIT-126 name the new file.
- EDIT-003 S3 (new on main): the test now also presses the Cmd keys on macOS and Ctrl+Shift+Z.
- EDIT-069 S3 (reworded on main): new page test, a reversed selection holds the shown text; EDIT-069 names runtimeRawCopy.test.ts.

## Seen on main

- A selection wholly inside the current side of a side-by-side card gets the shown text, not Markdown: pointInPageBlock moves it into the hidden original, which isPageChrome treats as chrome. Seen in the unit test's fake page and by reading src/page/features/rawCopy.ts; not tried in a browser. Before CR-719 the same path put an empty text. No scenario states this case.
