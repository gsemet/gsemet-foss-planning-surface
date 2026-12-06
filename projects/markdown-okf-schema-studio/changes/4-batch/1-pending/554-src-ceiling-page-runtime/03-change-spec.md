# Split pageRuntime.ts by responsibility, under the line ceiling

## Goal

`src/page/features/pageRuntime.ts` is 800 lines, exactly the `src/` limit of the file-size ratchet
(`scripts/check-file-sizes.mjs`, `LIMITS = { src: 800, test: 1500 }`, constitution section 2). The
next change that adds one line to it fails `just check-limits` and costs a round. This change splits
the file by responsibility so that every part has room to grow. It changes no behaviour: the page
runs the same code before and after.

## Sources

- `intake/request.md`: the owner-approved plan of 2026-12-06 (wave 3, debt). The CR folder has no
  `01-intent.md` or `02-answers.md`; the decisions below come from the request alone (see
  "Questions for the Chief of Staff").

## What the file holds today

`pageRuntime.ts` is the type contract between the feature modules of the page runtime
(`src/page/runtime.ts` builds the `PageRuntime` object). It holds types only, plus one runtime
value, `MAPPINGS_SELECTOR` (l.800). It carries no `@implements_req` or `@tests_req` marker. It is
imported by 54 files: the feature modules of `src/page/features/`, `src/page/runtime.ts`, and the
tests `test/page/runtimeLineMarker.test.ts`, `test/session/alertBlockEditOpen.test.ts`,
`test/session/boxBlockSourceLines.test.ts` and `test/session/listItemEditOpen.test.ts`.

Its content falls into three groups:

1. The edit state (l.72-308): `CaretPosition`, `CaretPoint`, `EditAnchor`, `TextControl`,
   `ControlTextEdit`, `BlockEdit`, `FrontmatterControl`, `FrontmatterEdit`,
   `PendingBlockNavigation`, `PendingMoveSelection`, `PendingFrontmatterEdit`, `SelectionAnchor`,
   `PendingBlockSelection` (about 235 lines).
2. The feature APIs (l.409-756): `MappedBlocks`, `ScrollCore`, `PinFields`, `PanelStateSnapshot`,
   `TextControls`, `BlockEditor`, `BlockSourceEditor`, `EditorChrome`, `TableCellEditor`,
   `FrontmatterEditor`, `BlockSelectionView`, `BlankLines`, `InsertMove`, `InsertPoints`,
   `FileDrop`, `BlockMoves`, `TableRowMove`, `ListItemMove`, `EditMode`, `ContentPatch`,
   `PageInput`, plus `LayoutEntry` (l.88-98, used by `ScrollCore`) (about 350 lines).
3. The runtime core: the header comment, `PaletteMode`, `RuntimeSavedState`, `PageRuntimeState`,
   `PageTools`, `PageParts`, `PageRuntime` and `MAPPINGS_SELECTOR`.

## What changes

### `src/page/features/` (the only source area touched)

- New file `src/page/features/pageRuntimeEdits.ts`: group 1, moved as is (doc comments included),
  with the type imports it needs (`MarkdownTableModel`, `EditPalette`, `SlashMenu`, `LinkPanel`,
  `FigurePanel`, `CodeBlockPanel`, `TextEdit`). A short header comment says it holds the state of
  the open editors and the pending edits of the page runtime contract, and points to
  `pageRuntime.ts`.
- New file `src/page/features/pageRuntimeFeatures.ts`: group 2, moved as is, with the type imports
  it needs (the `hostToPage` protocol messages, `PreviewEditCommandName`, and the edit-state types
  from `./pageRuntimeEdits`). A short header comment says it holds the API of each feature, and
  points to `pageRuntime.ts`.
- `src/page/features/pageRuntime.ts` keeps group 3 and its header comment (updated in one sentence
  to name the two new files). It re-exports every moved type with `export type { ... } from
  "./pageRuntimeEdits"` and `export type { ... } from "./pageRuntimeFeatures"`, so no importer
  changes: the 54 importers, `src/page/runtime.ts` and the four tests keep their import lines as
  they are. `MAPPINGS_SELECTOR` stays in `pageRuntime.ts`.
- No type is renamed, no member is added, removed or reordered, no doc comment is reworded except
  the two new headers and the one sentence of the `pageRuntime.ts` header.
- Each of the three files ends well under the ceiling: about 260 lines for `pageRuntime.ts`, about
  260 for `pageRuntimeEdits.ts`, about 380 for `pageRuntimeFeatures.ts`.

### Checks the split must keep green, unchanged

- `just check-limits` (`scripts/check-file-sizes.mjs`): `scripts/file-size-baseline.json` stays
  `"files": {}`; no entry is added.
- `just check-boundaries` (`.dependency-cruiser.cjs`): the new files are in `src/page/` and import
  only what `pageRuntime.ts` imports today; no exception is added.
- `just check-exports` (`scripts/check-unused-exports.mjs`): only types move; the one runtime
  export, `MAPPINGS_SELECTOR`, stays where it is; `scripts/unused-exports-allowlist.json` is not
  touched.
- The marker companion check (`scripts/check-marker-companions.mjs`) and the requirements checks:
  no marker exists in the file, so none moves.

### Requirements

No SwRS or StRS changes: the change has no behaviour. No `@implements_req` or `@tests_req` marker
moves (the file has none). The old entry of `requirements/tiers/log.md` (l.1242) that names
`src/page/features/pageRuntime.ts` for `PendingBlockNavigation` stays as it is: it is a dated log
entry, not a live pointer. Per AGENTS.md, a log entry is for substantive changes; this refactor
adds none. `just requirements-update` is run and must leave no diff.

### Docs and skill

No doc, glossary or writing-skill change: no rendered syntax and no UI term changes. CONTRIBUTING.md
and `docs/` do not name the file.

## Out of scope

- Any change of behaviour, naming or member order in the contract.
- Retargeting the importers to the new files (they keep importing from `pageRuntime.ts`).
- Splitting any other file near the ceiling: `blockEdits.ts` and the styles are their own CRs
  (`src-ceiling-block-edits`, `src-ceiling-styles`); `editorChrome.ts` (713 lines) and the others
  under 800 are not touched.
- The backlog CR `split-commentthreads-module`, which the request says this CR replaces: its
  removal from the backlog is the Chief of Staff's, not this change's (it was not found in
  `changes/` at spec time).
- A release note: an internal refactor with no user-visible effect.

## Evidence

1. `wc -l` (or `just check-limits` output) on the head under test: `pageRuntime.ts`,
   `pageRuntimeEdits.ts` and `pageRuntimeFeatures.ts` each at most 400 lines.
2. `git diff --stat origin/main...HEAD` lists only the three files of `src/page/features/` (no
   importer, test, baseline or allow-list file).
3. No behaviour change, proven on the shipped bundle: `just compile` on `origin/main` and on the
   head under test, then compare `out/bundle/preview.js` of both builds (SHA-256). The type-only
   move is erased by esbuild, so the hashes must be equal; the driver reports both hashes. If they
   differ, the diff is explained before the CR goes on.
4. Every moved type is still exported from `pageRuntime.ts`: `just check-types` passes with no
   importer edited (evidence 2 shows none was).
5. `just check` passes (types, boundaries, limits, unused exports, marker companions, unit and
   contract tests); `just requirements-update` leaves no diff.
6. `just preflight` passes (the completion gate; on Windows the static and security stages, CI
   runs the others).

## Questions for the Chief of Staff

1. Re-export or retarget: the spec keeps every importer unchanged by re-exporting the moved types
   from `pageRuntime.ts`. The other way is to point each importer at the file that now defines the
   type (about 40 import lines, a wider diff, but no re-export hub). Keep the re-export?
2. The split shape: three files (runtime core, edit state, feature APIs) named
   `pageRuntimeEdits.ts` and `pageRuntimeFeatures.ts`. Is that the split the owner's "by
   responsibility" means, or does the owner want another cut (for example one file per feature
   API group)?
3. The request asks to "move SwRS markers with the code"; the file has none. Confirm nothing more
   is expected on requirements (no log entry).
