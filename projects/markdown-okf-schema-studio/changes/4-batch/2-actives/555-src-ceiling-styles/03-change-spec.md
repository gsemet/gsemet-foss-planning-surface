# Split the three style sheets at the 800-line ceiling, output unchanged

## Goal

Three style modules of the preview sit at, or 3 lines under, the 800-line limit of `src/` that
`scripts/check-file-sizes.mjs` enforces (`LIMITS = { src: 800, test: 1500 }`, line 23; the baseline
`scripts/file-size-baseline.json` is empty, so no file may go over). The next change to any of them
fails `just check-limits` and costs a round. Each is split by responsibility into modules of the
same folder, so each part has room to grow, and the stylesheet the webview receives stays exactly
the same, byte for byte: no rule, selector, value or cascade position changes.

Owner-approved plan of 2026-12-06 (wave 3, debt), budget 2 rounds (`intake/request.md`).

Written against `main` 8d44f0bf (version 1.15.1). Line numbers are of that commit and only a hint;
the Coder finds each place by its constant name or CSS comment.

Correction to `intake/request.md`: the three files are not under `src/page/` but under
`src/core/preview/styles/`:

| File | Lines | Exported constant |
| --- | --- | --- |
| `src/core/preview/styles/editModeStyles.ts` | 800 | `EDIT_MODE_CSS` (an array of 17 named parts, `.join("")`) |
| `src/core/preview/styles/editPaletteStyles.ts` | 800 | `EDIT_PALETTE_CSS` (one template literal) |
| `src/core/preview/styles/commentStyles.ts` | 797 | `COMMENT_CSS` (6 named parts joined with `+`) |

`src/core/preview/previewStyles.ts` joins them into `PREVIEW_THEME_CSS` in cascade order:
`PAGE_CHROME_CSS + EDIT_MODE_CSS + EDIT_PALETTE_CSS + FRONTMATTER_EDITOR_CSS + CONTENT_LAYOUT_CSS +
COMMENT_CSS + ...`.

## Design in one line

Each of the three files stays the module that exports its constant, with the same name, from the
same path, and joins its parts in today's order; the parts that move go to new sibling modules in
`src/core/preview/styles/` and are imported back. So `previewStyles.ts` and every test that imports
`EDIT_MODE_CSS`, `EDIT_PALETTE_CSS` or `COMMENT_CSS` do not change, and the string each constant
holds is identical.

## What changes

### `editModeStyles.ts`: the table editing rules move out

- New `src/core/preview/styles/tableEditStyles.ts`, exporting `TABLE_EDIT_CSS`: the five table parts
  that follow `BLOCK_EDITOR_CSS` today, moved whole with their JSDoc and markers, joined in today's
  order with `.join("")` (or `+`, the same string):
  `CELL_EDITOR_CSS` (TABLE-006), `TABLE_MENU_CSS` (TABLE-048), `TABLE_MENU_STUCK_CSS` (TABLE-064),
  `TABLE_MENU_BUTTONS_CSS` (TABLE-048), `TABLE_HANDLES_CSS` (no marker today). About 300 lines.
- `editModeStyles.ts` imports `TABLE_EDIT_CSS` and puts it in the `EDIT_MODE_CSS` array where the
  five parts were: after `BLOCK_EDITOR_CSS`, before `LIST_ITEM_HANDLES_CSS`. About 515 lines left.
  Its closing JSDoc ("the block and table cell editors and the table menu") says the table rules
  come from `tableEditStyles.ts`.
- The name `tableEditStyles` keeps it apart from the existing `tableStyles.ts` (rendered tables,
  83 lines), which does not change.

### `editPaletteStyles.ts`: the pickers and the panels move out

The single template literal is cut at its CSS section comments into named parts. A cut falls only
between two rules (at a blank line before a section comment), so concatenating the parts gives back
the same string: the leading newline after today's opening backtick stays in the first part, and
each part keeps its trailing blank line.

- New `src/core/preview/styles/palettePickerStyles.ts`, exporting `PALETTE_PICKER_CSS`: from
  `/* Type picker (the caret on an alert or admonition type)` (line 225) up to the
  `/* Table cell bar:` comment (line 464): the type picker, the size grid of the Table button, the
  emoji picker, the reference and citation lists and the colour picker. About 250 lines.
- New `src/core/preview/styles/palettePanelStyles.ts`, exporting `PALETTE_PANEL_CSS`: the link
  panel and the figure form, from the first rule that targets `.sphinx-preview-link-panel`
  (`.sphinx-preview-table-menu > .sphinx-preview-link-panel`, line 615, just before the
  `/* Link panel:` comment) to the end of the literal. About 190 lines.
- `editPaletteStyles.ts` keeps, as named constants in the same order: the pill bar with its
  placement, sticking and popover menus (lines 10 to 224, `PALETTE_BAR_CSS` for example), the table
  cell bar (lines 464 to 499) and the `/` command menu (line 500 up to the link panel rules), and
  exports `EDIT_PALETTE_CSS` as bar + pickers + cell bar + slash menu + panels, today's order.
  About 380 lines left. Its file JSDoc lists where each part lives.
- The two markers on top of the file today (`PALETTE-252`, `PALETTE-021`) move to the part that
  carries each behaviour (see "Requirement markers").

### `commentStyles.ts`: the incoming-change marks and the review popover move out

- New `src/core/preview/styles/incomingChangeStyles.ts`, exporting `COMMENT_INCOMING_CHANGE_CSS`
  (today's constant, lines 207 to 396, moved whole with its three markers REVIEW-220, REVIEW-221,
  REVIEW-222). About 200 lines. The glossary term is "Incoming-change mark".
- New `src/core/preview/styles/reviewCommentStyles.ts`, exporting `COMMENT_REVIEW_POPOVER_CSS`
  (REVIEW-002, lines 398 to 658) and `COMMENT_ORPHAN_BOX_CSS` (REVIEW-028, lines 660 to 712), moved
  whole. The `DEFAULT_PREVIEW_CONTENT_WIDTH` import moves with the orphan box, its only user
  (line 670). About 330 lines.
- `commentStyles.ts` keeps `COMMENT_CHIP_CSS` (REVIEW-143), `COMMENT_HIDDEN_MARKS_CSS` (REVIEW-152)
  and `COMMENT_IMAGE_CSS`, imports the three moved constants and exports `COMMENT_CSS` with the
  same six parts in the same order. About 290 lines. Its import of `previewConfiguration` goes away.

### What stays

- `src/core/preview/previewStyles.ts`, `PREVIEW_THEME_CSS` and its order.
- The two companion marker files keep their host: `editModeStyles.markers.ts` names
  `[data-sphinx-preview-editing="true"]` (in `EDIT_HOVER_OUTLINE_CSS`, which stays in
  `editModeStyles.ts`), and `commentStyles.markers.ts` names `#sphinx-myst-preview-content img {`
  (in `COMMENT_IMAGE_CSS`, which stays in `commentStyles.ts`). Both names stay in the host's folder,
  which `just check-markers` requires.
- All new modules are in `src/core/preview/styles/` (layer `core`): no new import across layers, no
  dependency-cruiser exception. Each new export is imported by its parent module, so
  `check:exports` (knip) finds no unused export; no part constant is exported only for tests.
- Every test file: none imports a moved constant by its old path (they import `EDIT_MODE_CSS`,
  `COMMENT_CSS` or `PREVIEW_THEME_CSS`), so no test changes.

## Requirement markers

Constitution, section 1: the markers move with the code, in the same commit. Each `@implements_req`
stays directly above the constant that produces the behaviour; no block names more than 3 IDs.

| SwRS | Today | After |
| --- | --- | --- |
| TABLE-006 | `editModeStyles.ts`, `CELL_EDITOR_CSS` | `tableEditStyles.ts`, same constant |
| TABLE-048 (twice) | `editModeStyles.ts`, `TABLE_MENU_CSS`, `TABLE_MENU_BUTTONS_CSS` | `tableEditStyles.ts`, same constants |
| TABLE-064 | `editModeStyles.ts`, `TABLE_MENU_STUCK_CSS` | `tableEditStyles.ts`, same constant |
| PALETTE-021 | `editPaletteStyles.ts`, file top, on `EDIT_PALETTE_CSS` | `editPaletteStyles.ts`, on the pill bar part (the sticking and the `max-height: 520px` media queries are there) |
| PALETTE-252 | `editPaletteStyles.ts`, file top, on `EDIT_PALETTE_CSS` | `editPaletteStyles.ts`, on the slash menu part (its `forced-colors` rule, line 596, is there) |
| REVIEW-220, 221, 222 | `commentStyles.ts`, `COMMENT_INCOMING_CHANGE_CSS` | `incomingChangeStyles.ts`, same constant |
| REVIEW-002 | `commentStyles.ts`, `COMMENT_REVIEW_POPOVER_CSS` | `reviewCommentStyles.ts`, same constant |
| REVIEW-028 | `commentStyles.ts`, `COMMENT_ORPHAN_BOX_CSS` | `reviewCommentStyles.ts`, same constant |

All the other markers of the three files (BLOCK-014, 017, 033, 087, 109, 140, 254, 260, 262, 265,
266, 269, REVIEW-143, REVIEW-152, and the companions' DIAG-001 and CORE-008) stay where they are.
None of these requirements is `approved` (all are `req_lifecycle: proposed`, BLOCK-029 is
`superseded`), so no owner agreement is needed.

Requirements bundle:

- `just requirements-update` regenerates `implemented_in_files` (never hand-edited); its output is
  committed.
- Prose that names a file for a rule that moves is corrected to the new file, nothing else in those
  requirements changes:
  - `table-editing/SwRS-MDOKFSTUDIO-TABLE-006.md`, Method line: the textarea rule with
    `contain: inline-size` is now in `src/core/preview/styles/tableEditStyles.ts`.
  - `table-editing/SwRS-MDOKFSTUDIO-TABLE-048.md`, Criteria: the first-button selectors of the
    column and table groups are now in `tableEditStyles.ts`; the cell group wrapper stays in
    `editPaletteStyles.ts` (unchanged).
  - The other prose mentions (BLOCK-029, BLOCK-033, BLOCK-140, PALETTE-021) name rules that stay in
    their file and do not change.
- One dated entry in `requirements/tiers/log.md`: the split, the files, and that the markers above
  moved with no requirement change.
- Before the PR opens, the check as CI runs it (`okfreq validate --check-links --project-root .`,
  coverage), per `requirements/guidelines/project.guidelines.md` "During a change".

## Out of scope

- Any change to a rule, a selector, a value, the order of `PREVIEW_THEME_CSS` or of a part.
- Other large style modules (`contentBlockStyles.ts` 764, `contentLayoutStyles.ts` 699, ...).
- `src/page/features/pageRuntime.ts` (CR `src-ceiling-page-runtime`) and
  `src/session/features/blockEdits.ts` (CR `src-ceiling-block-edits`): no shared source file. The
  three CRs only meet in `requirements/tiers/log.md` and the files `just requirements-update`
  regenerates; a rebase resolves them.
- The writing skill (no rendered syntax changes) and the release notes (a `refactor` commit, nothing
  the user sees: no release-notes line, per the release process).
- A new committed test: there is no behaviour to test, and a test pinning the whole stylesheet would
  break on every later style change.

## Evidence

1. Same output, read from the head under test. Before the first edit, in the CR worktree:
   `just compile`, then with node print the SHA-256 and length of `PREVIEW_THEME_CSS`,
   `EDIT_MODE_CSS`, `EDIT_PALETTE_CSS` and `COMMENT_CSS` from the compiled
   `out/src/core/preview/previewStyles.js` and `out/src/core/preview/styles/*.js`. After the split,
   `just compile` again and print the same four. The four pairs match; the PR body's Tests section
   gives the command and both sets of values with the base and head commits.
2. Sizes: `just check-limits` passes; `wc -l` of the 3 changed and 5 new files is in the PR body,
   each well under 800 (estimates above: 515, 380, 290, 300, 250, 190, 200, 330).
3. `just check` passes, which includes boundaries, unused exports, `check-markers` and every style
   test (`previewStyles.test.ts`, `commentStyles.test.ts`, `commentContrast.test.ts`,
   `blockReq.requirements.test.ts`, `linkEditModeClick.test.ts`,
   `diagReq.diagramEdit.requirements.test.ts`, `paletteReq.requirements.test.ts`, ...) with no test
   changed.
4. `just requirements-lint` and `just requirements-update` clean; the generated
   `implemented_in_files` of the moved requirements list the new files.
5. The PR changes `src/core/`, a path of `scripts/visual-scope-paths.txt`, so the `visual` and
   `visual-2` jobs run on it; they pass with no reference picture changed.
6. `just preflight` (completion gate; on Windows its static and security stages, CI runs the rest).

## Questions for the Chief of Staff

1. This CR has no `01-intent.md` and no `02-answers.md`: the specification is written from
   `intake/request.md` alone. Is the request the whole grill (the owner-approved plan), or should
   the shape below be confirmed first?
2. The cut is a proposal of this specification, not an answer: table editing out of
   `editModeStyles.ts`; pickers and link/figure panels out of `editPaletteStyles.ts` (the slash menu
   stays); incoming-change marks and the review popover with the orphan box out of
   `commentStyles.ts`; five new files. Keep it, or prefer another cut (for example the slash menu in
   its own `slashMenuStyles.ts`)?
3. Is there a headroom target per file (for example at most 600 lines), or is "split by
   responsibility, each well under 800" enough?
