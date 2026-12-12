## Summary

With edit mode on, a live update of a large document (a block committed, a keystroke in the source editor) makes the page recompute the style of thousands of elements that did not change. Two causes: the style rules that show a block's actions bar from the hover of the block before it (a sibling combinator, which makes Chromium re-check the bars of the whole page), and the row and column handles of every table, which each content patch removed and built again. This change restyles only what an update changed, as edit mode off already does. Nothing looks or behaves differently.

## Deliverables

- The bar of the hovered block is shown by an attribute the page sets on it, `data-sphinx-insert-hover`, instead of `[data-sphinx-source-file]:hover + .sphinx-preview-insert-point`. At most one bar carries it; it is set from the pointer, again after a content patch, a render or a rebuild of the bars, after a scroll, and when edit mode turns on; it is removed when the pointer leaves or edit mode turns off.
- A content patch keeps the handles of a table that is the same element with the same rows and header cells, and writes a handle's position or a table attribute only when its value changed.

```mermaid
flowchart LR
  P[pointer events] --> H[insertHover]
  R[patch / render / bars rebuilt / scroll / edit mode on] --> H
  H -->|sets data-sphinx-insert-hover on one bar| S[editModeStyles rules]
  C[content patch] --> T[tableRowMove refresh]
  T -->|same table, rows, header cells| K[keep handles, write only changes]
  T -->|new or changed table| N[new handles]
```

Elements restyled by a content patch of one paragraph of the generated review document (3,973 elements) in Chromium, edit mode on: 1,840 on the base, 359 at the head (3 with edit mode off). 285 of 285 handles and 112 of 115 bars are kept by the patch at the head, 0 handles before.

## Changes

- `src/page/features/insertHover.ts` (new): the hover mark, one hit test per frame, wired from the pointer tracking of edit mode, `insertPoints.ts` and the runtime.
- `src/core/preview/styles/editModeStyles.ts`: the three sibling-hover rules select the mark with the same declarations.
- `src/page/features/tableRowMove.ts`: per-table records, handles kept, writes only on change.
- New requirements SwRS-MDOKFSTUDIO-BLOCK-290 and SwRS-MDOKFSTUDIO-TABLE-127; verification notes of BLOCK-087 and BLOCK-109; the third known issue of REVIEW-223 carries the new figures.
- Tests: `test/page/insertHoverInChromium.test.ts` (added to `test:breakout`), `test/page/runtimeTableHandlesKept.test.ts`, a no-sibling-hover assertion in `blockReq.requirements.test.ts`, the third assertion of T28 now matches the new selector, and a "with edit mode on" case in `commentRestyle.test.ts`.
- `test/page/threadChangeHelpers.ts` ignores the hover mark when comparing contents (it is no content).

## Impacts

No visual change: same bar, same handles, same gestures; only fewer elements restyled. The "Insert hover mark" term is added to the glossary.

## Blast radius

Grade: 2. Shared page runtime and stylesheet (VS Code webview and web host); a revert restores the previous rules and the rebuild of the handles, but the bar hover and the table handles should be checked together.

## Test plan

- [x] New or changed tests (they fail on the previous code): `test/page/insertHoverInChromium.test.ts` (SwRS-MDOKFSTUDIO-BLOCK-290), `test/page/runtimeTableHandlesKept.test.ts` (SwRS-MDOKFSTUDIO-TABLE-127), `test/core/preview/blockReq.requirements.test.ts` (BLOCK-290, BLOCK-087, BLOCK-109), `test/core/preview/previewStylesGutter.test.ts`, `test/page/commentRestyle.test.ts`
- [x] Requirements: SwRS updated or added, markers in code and tests, `just requirements-update`
- [x] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`
- [x] Local gates: `just check` (17 steps pass); the Chromium page tests pass (1,628 of 1,628 over the page test files at the head)
- [x] Review: approved at 834162f (r2, r3)
- [x] CI green at f117d09 (visual jobs, static, security, embed; heavy run green after a rerun of one flaky job)

## Autonomous decisions

- The measured case is a content patch of one paragraph, not a comment save: a comment save no longer patches content on this base (24 elements before, 21 after), so it cannot show the cause; the "with edit mode on" case of the existing comment-restyle test covers both.
- The page-state comparison of the thread-change tests ignores the hover mark, because the mark follows the pointer and is not content.

## Known gaps

- **UNVERIFIED:** the figures of `just perf-campaign --document 500k,2m --journey type,live` (before and after) are not in this PR: the command needs a real VS Code window on an idle, unlocked machine.
- With a width-mode layout pass on a pushed table, the push of `data-okf-row-shift` is still removed, read and set on a content patch.
- The visual scenarios (no screenshot change) and the real-input integration scenarios of the bar and the table handles, and the web host's Chromium tests, are left to the PR's CI.
- The list item handles and the `:has(+ ...)` rules of the table edit styles are not changed; the limit of REVIEW-223 is still not asserted with edit mode on.

<details>
<summary>Details</summary>

## Internal references

CR-604, batch-14.

</details>
