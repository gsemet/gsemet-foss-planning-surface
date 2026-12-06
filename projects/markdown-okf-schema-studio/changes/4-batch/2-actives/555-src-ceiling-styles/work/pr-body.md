## Summary

Three style modules of the preview sat at, or 3 lines under, the 800-line limit of `src/`
(`editModeStyles.ts` 800, `editPaletteStyles.ts` 800, `commentStyles.ts` 797). The next change to any
of them would fail `just check-limits`. Each is now split by responsibility into sibling modules of
the same folder, so each part has room to grow. The stylesheet the webview receives is unchanged,
byte for byte.

## Deliverables

Each of the three files still exports the same constant from the same path and joins its parts in
today's order; the parts that moved live in new sibling modules.

```mermaid
flowchart LR
  PS[previewStyles.ts] --> EM[editModeStyles.ts]
  PS --> EP[editPaletteStyles.ts]
  PS --> CS[commentStyles.ts]
  EM --> TE[tableEditStyles.ts]
  EP --> PP[palettePickerStyles.ts]
  EP --> PL[palettePanelStyles.ts]
  CS --> IC[incomingChangeStyles.ts]
  CS --> RC[reviewCommentStyles.ts]
```

| File | Lines before | Lines after |
| --- | --- | --- |
| `editModeStyles.ts` | 800 | 511 |
| `editPaletteStyles.ts` | 800 | 395 |
| `commentStyles.ts` | 797 | 293 |
| `tableEditStyles.ts` (new) | - | 303 |
| `palettePickerStyles.ts` (new) | - | 247 |
| `palettePanelStyles.ts` (new) | - | 193 |
| `incomingChangeStyles.ts` (new) | - | 190 |
| `reviewCommentStyles.ts` (new) | - | 317 |

## Changes

- Table editing rules (cell editor, table menu, handles) move out of `editModeStyles.ts` into `tableEditStyles.ts`.
- The pickers and the link and figure panels move out of `editPaletteStyles.ts` into `palettePickerStyles.ts` and `palettePanelStyles.ts`; the pill bar, the table cell bar and the slash menu stay as named parts.
- The incoming-change marks and the review popover with its orphan box move out of `commentStyles.ts` into `incomingChangeStyles.ts` and `reviewCommentStyles.ts`.
- The requirement markers move with the code; the two requirement files that name a moved rule are corrected, `implemented_in_files` is regenerated and a dated entry is added to `requirements/tiers/log.md`. No requirement changes.

## Impacts

No visual change: the compiled stylesheet is identical before and after (SHA-256 and length below).

## Blast radius

Grade: 1. Pure code move, output proven identical; a plain `git revert` restores the previous layout.

## Test plan

- [x] New or changed tests: none, there is no behaviour change; the existing style tests run unchanged
- [x] Requirements: markers moved with the code, `just requirements-update` run, no behaviour change
- [x] Changelog: No user-facing change
- [x] Local gates: `just compile`, `just requirements-update`, `just requirements-lint`, `just check` pass.
      `just check-limits` passes (all eight files well under 800). Same output: SHA-256 and length of the four compiled constants (`node` script printing `createHash('sha256')` and length of each export of `out/src/core/preview/previewStyles.js` and `out/src/core/preview/styles/*.js`), at base `439ecb28` and at head `7b5f1c8b`, identical:
      `PREVIEW_THEME_CSS` 217158 `f82c71fb2f7fc8248a5584dcdefcd28aaa80992b2b6353b4508203459d6ac788`;
      `EDIT_MODE_CSS` 21438 `8c0033986edd88bd2c4b0fd4bfdeb1d40349cebeda25f0dcffc6708fcff5f2c6`;
      `EDIT_PALETTE_CSS` 21902 `440638a4399685fe462e5d595598cb67f7460930c28c4287b42cdb13ca2f77a0`;
      `COMMENT_CSS` 25817 `9b22f4985333e615d25b0c69075c6473edea8a7c918b4ce7d823103f1a0f7d88`
- [x] Review: approved at `439ecb28`, committed as `7b5f1c8b`
- [x] CI green: `gh pr checks 619` at `7b5f1c8`, static, static-windows, security, viewer-graph and visual 1-4 pass
