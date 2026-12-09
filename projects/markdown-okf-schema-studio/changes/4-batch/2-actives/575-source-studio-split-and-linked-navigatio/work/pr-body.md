## Summary

Splitting a Studio tab with VS Code's Split Editor gave two Studio views, and opening another Markdown file moved only the active pane. A writer who wants the raw text beside the rendered page had no way to get it, and no way to keep both on the same document.

Now the split of a Studio tab puts the raw Markdown text in the left (top) group and keeps Studio in the other group. The two panes scroll together and follow the Markdown document opened in either of them (a link, the Explorer, Quick Open, Back / Forward), each keeping its role. One link governs both: the anchor button of the Studio pane.

Release-notes line: **Split into source and Studio**: splitting a Studio tab now puts the raw Markdown on the left and Studio on the right; while the anchor button is on, the two panes scroll together and follow the Markdown document you open from a link or the Explorer, and they come back after a window reload.

## Deliverables

- Split Editor (button, keybinding, Right / Down) on a Studio tab makes a source/Studio pair; Open to the Side and Open With beside make it too, because a probe of 16 real-window cases found no signal that tells them from a split (`q20-probe-result.json`, owner decision).
- The pair follows any Markdown document that becomes active in either pane, keeps each pane's role and tab kind (preview or kept), ignores non-Markdown documents, and ends when a group closes or a pane loses its role.
- The anchor button of the Studio pane links scrolling and document following, stays enabled while the pair exists, and relinks on the Studio pane's document.

## Changes

- Pure decisions in `src/core/navigation/sourceStudioPair.ts`; tab-event glue in `src/host-vscode/sourceStudioPair.ts`; the Open as Text step shared in `studioAsText.ts`; links from the Studio pane open inside it (`studioTabs.ts`).
- Anchor button enabled and pair tooltips (`anchorMode.ts`, `previewPairing.sourceStudioPair`); `scrollPreviewWithEditor` description updated.
- The pair is recorded in the workspace state and restored after a reload.
- User docs, glossary, requirements (StRS LIFE-024, SwRS LIFE-199..203, edits of TOOLBAR-120, LIFE-196 and three StRS) and tests.

## Impacts

Splitting a Studio tab changes from two Studio views to text + Studio. No other visual change.

## Blast radius

Grade: 2. New tab-event listener and one workspace-state key; revert restores the previous split.

## Test plan

- [x] New or changed tests (they fail on the previous code): the pair is not made when its event handling is disabled (coder r2/r3)
- [x] Requirements: SwRS updated or added, markers in code and tests, `just requirements-update` (LIFE-199..203)
- [x] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`
- [ ] Local gates: `just check` pass at the pushed head; real-input scenario, `source-studio-pair` integration test and reload suite pass
- [x] Review: inspector approved round 3 at 7449e85 (carried to df0c08f); verifier VERIFIED at df0c08f
- [x] CI green: heavy run 48316804200 and the pull_request run at df0c08f

## Known gaps

- Two Markdown openings less than about a second apart can leave the panes on different documents: a tab opened while the pair is still finishing a following is marked as seen and not followed (`reconcilePair`). A person opening files by hand is slower; to fix in a follow-up.
