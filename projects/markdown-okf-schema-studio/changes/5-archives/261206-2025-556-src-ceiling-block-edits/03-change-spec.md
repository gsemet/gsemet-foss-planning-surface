# Split blockEdits.ts by responsibility, under the line ceiling

## Goal

`src/session/features/blockEdits.ts` is 796 lines, 4 under the `src/` limit of the file-size
ratchet (`scripts/check-file-sizes.mjs` l.23, `LIMITS = { src: 800, test: 1500 }`; constitution,
section 2). The next change to the block editor that adds a few lines fails `just check-limits` and
costs a round. This change splits the file by responsibility so that the block edit controller has
room to grow again. It changes no behaviour: the host runs the same code before and after, and every
`@implements_req` marker moves with the code it sits on.

## Sources

- `intake/request.md`: the owner-approved plan of 2026-12-06 (wave 3, debt): split by
  responsibility, no behaviour change, SwRS markers move with the code, budget 2 rounds.
- The CR folder has no `01-intent.md` and no `02-answers.md`: the decisions below are the request's
  four; the shape of the split is this specification's proposal (see "Questions for the Chief of
  Staff").
- Code read at `origin/main` `8d44f0bf` (version 1.15.1).

## Decisions (from `intake/request.md`)

1. The file is split by responsibility (not cut at an arbitrary line).
2. No behaviour change: no message, text, order of operations or public method of the controller
   changes.
3. The SwRS markers move with the code they sit on, in the same commit (constitution, section 1).
4. Budget: 2 rounds.

## What the file holds today

`blockEdits.ts` (header l.1-5) holds three responsibilities:

1. **The edit state of a page** (l.44-118): the interfaces `ActiveBlockEdit` and `EditState` and the
   factory `createEditState()`. Types plus one function; no marker. `createEditState` and
   `EditState` are imported by `src/session/previewSession.ts` (l.22, used l.144); `ActiveBlockEdit`
   is used only inside `blockEdits.ts`.
2. **The block edit controller** `BlockEditController` (l.127-701): the message handlers
   (`register`, `handleEditOpen`, `handleEditSave`, `handleEditCancel`), the write path
   (`drainActiveBlockEdit`, `removePastedImages`), the lock acquire and release
   (`beginActiveBlockEdit`, `releaseActiveBlockEdit`, `releaseHostEditKeepingEditor`,
   `completeActiveBlockEdit`, `openPageEditor`, `closePageEditor`), the outside-change tracking
   (`trackOutsideChange`, `keepTextOnOutsideChange`, `releaseCellEditorOnOutsideChange`), and the
   blank-line helpers `RunFields`, `sameBlankRun`, `containerLineHolds` (l.29-42) and the private
   interface `BlockSource` (l.120-125) it uses.
3. **The waits around the page's editors** (l.703-795), seven public methods that use only
   `this.manager` and the `PreviewSession`, never the controller's other members:
   - the page work that waits for an open editor (STAB-03): `deferWhileEditing`, `deferPageWork`,
     `watchPageEditor`;
   - the waits for the page's edits to reach the document: `trackPendingSave`, `settleHostEdits`,
     `saveDocument` (CR 312, `@implements_req SwRS-MDOKFSTUDIO-LIFE-173` l.749) and
     `flushPageEdits` (CR 025, `@implements_req SwRS-MDOKFSTUDIO-TRUST-005` l.769).

The controller's public methods are called as `manager.edits.<method>` from
`src/session/features/{frontmatter,history,links,plantUml,rendering,sourceEdits,viewState}.ts`,
`src/session/hostEvents.ts`, `src/session/pageMessages.ts`, `src/session/previewManager.ts`, and from
the tests `test/session/blockReq.requirements.test.ts`, `test/session/detachedSave.test.ts`,
`test/session/eventFanOut.test.ts` and `test/session/saveCommand.test.ts`.

## What changes

### `src/session/features/` (the only source area touched, plus one import line)

- **New file `src/session/features/blockEditState.ts`**: responsibility 1, moved as is, doc
  comments included: `ActiveBlockEdit`, `EditState`, `createEditState`. It imports what they need
  (`Revision`, `InsertionPlan`, `BlockEditMessage`, `PageMessageOf`, `EditLock`, and the type
  `UnsavedText` from `./detachedEdits`). A short header comment says it holds the state of a page's
  inline block edits, owned by the block edit controller of `./blockEdits`. About 95 lines.
- **New file `src/session/features/editWaits.ts`**: responsibility 3, as a class `EditWaits`
  built like `DetachedEdits` (`./detachedEdits.ts`): `public constructor(private readonly manager:
  PreviewManager) {}`, and the seven methods moved as is, with their doc comments, their markers
  (`// @implements_req SwRS-MDOKFSTUDIO-LIFE-173` above `saveDocument`,
  `// @implements_req SwRS-MDOKFSTUDIO-TRUST-005` above `flushPageEdits`) and their bodies byte for
  byte (`this.manager`, `this.deferPageWork`, `this.watchPageEditor` and `this.settleHostEdits`
  keep working because the four methods move together). It imports `FLUSH_WAIT_MS`,
  `waitForAnswer`, `waitForSettled` from `../../core/preview/flushWait`, `revisionOfStage` from
  `../sessionDocuments`, `fireAndForget` from `../../host-api/logger`, and the types
  `PreviewManager` and `PreviewSession`. A short header comment says it holds the page work that
  waits for an open inline editor (STAB-03) and the waits for the page's edits to reach the
  document before a save or a document switch (CR 025, CR 312). About 110 lines.
- **`src/session/features/blockEdits.ts`** keeps responsibility 2 (the controller, the blank-line
  helpers with their `@implements_req SwRS-MDOKFSTUDIO-BLOCK-268` marker, `BlockSource`), and:
  - a field `private readonly waits: EditWaits;` set in the constructor
    (`this.waits = new EditWaits(manager);`, next to `this.detached = ...`);
  - the seven public methods stay on `BlockEditController` with the same names, parameters and
    return types, each a one-line delegate to `this.waits` with a one-line doc comment that points to
    the `EditWaits` method (`{@link EditWaits.<method>}`). So no caller changes: every
    `manager.edits.<method>` call, in `src/` and in `test/`, stays as it is;
  - the internal calls stay as they are: `register`'s `previewSaveRequest` handler keeps calling
    `this.saveDocument(preview)`, `keepTextOnOutsideChange` keeps calling
    `this.manager.edits.deferWhileEditing(...)`;
  - its imports drop what moved (`HostDocument` stays for `BlockSource`; `Revision`,
    `InsertionPlan`, `EditLock`, `UnsavedText`, `FLUSH_WAIT_MS`, `waitForAnswer`, `waitForSettled`,
    `revisionOfStage` leave if no longer used) and add `EditWaits` from `./editWaits` and the types
    `ActiveBlockEdit`, `EditState` from `./blockEditState` where still used;
  - its header comment (l.1-5) is updated in one sentence: the edit state is in `blockEditState.ts`,
    the waits for the page's editors and the navigation flush are in `editWaits.ts`.
  - It ends at about 655 lines.
- **`src/session/previewSession.ts`** l.22: the import of `createEditState` and `EditState` points
  to `./features/blockEditState` instead of `./features/blockEdits`. No other line changes. No
  re-export is added to `blockEdits.ts`.
- `src/session/features/detachedEdits.ts` is not touched (it imports only the type
  `BlockEditController` from `./blockEdits`, which stays).
- No type, method or field is renamed, no member is added, removed or reordered inside a moved
  block, no doc comment is reworded except the two new headers, the one sentence of the
  `blockEdits.ts` header and the seven one-line delegate doc comments. No user-visible text
  changes.

### Checks the split keeps green, unchanged

- `just check-limits`: `scripts/file-size-baseline.json` stays `"files": {}`; no entry is added.
- `just check-boundaries` (`.dependency-cruiser.cjs`): the new files are in `src/session/` and
  import only what `blockEdits.ts` imports today; no exception is added.
- `just check-exports` (`scripts/check-unused-exports.mjs`): the new runtime exports are
  `createEditState` (used by `src/session/previewSession.ts`) and `EditWaits` (used by
  `blockEdits.ts`); `scripts/unused-exports-allowlist.json` is not touched.
- `just check-markers` (`scripts/check-marker-companions.mjs`): the two moved markers stay single-ID
  blocks above their code; `scripts/marker-baseline.json` is not touched.

### Requirements (`requirements/`)

- No SwRS or StRS text changes: the change has no behaviour.
- Markers that move: `@implements_req SwRS-MDOKFSTUDIO-LIFE-173` and
  `@implements_req SwRS-MDOKFSTUDIO-TRUST-005`, from `blockEdits.ts` to `editWaits.ts`, in the same
  commit as the code. No other marker of `blockEdits.ts` moves (BLOCK-041, 042, 053, 058, 191, 205,
  216, 256, 263, 264, 268, LIFE-039, PALETTE-021, PALETTE-279, TABLE-119 stay). No `@tests_req`
  marker moves (no test changes).
- `just requirements-update` is run and its generated changes committed: the `implemented_in_files`
  of `SwRS-MDOKFSTUDIO-LIFE-173` and `SwRS-MDOKFSTUDIO-TRUST-005` gain
  `src/session/features/editWaits.ts` and lose `src/session/features/blockEdits.ts`; any coverage or
  index block it rewrites. Generated fields are never hand-edited.
- A dated entry in `requirements/tiers/log.md` (project guideline "During a change": a refactor
  moves the markers, and the entry names it): one entry saying the block edit controller was split
  with no behaviour change, the two markers moved to `src/session/features/editWaits.ts`, sources
  `src/session/features/blockEdits.ts`, `blockEditState.ts`, `editWaits.ts`. The older log entries
  that name `blockEdits.ts` stay as they are (dated history, not live pointers).

### Documentation, skill, glossary

None. `CONTRIBUTING.md`, the glossary `.agents/glossary/common.md` and the writing skill do not name
`blockEdits.ts` or its members, and no rendered syntax changes.

### Commit

One commit, Conventional Commits without a scope (scopes are for `feat` and `fix` only,
`.agents/guidelines/git-commit-allowed-scopes.md`), for example
`refactor: split the block edit controller under the line ceiling`.

## Out of scope

- The other files near the ceiling (`src/page/features/pageRuntime.ts`, the styles): their own CRs
  of the same wave.
- Moving the callers to a new `manager` member (`manager.editWaits.<method>`) instead of keeping
  delegates (see question 1).
- Moving the `previewSaveRequest` and `previewEditFlushed` handlers out of `register`, the write
  path (`drainActiveBlockEdit`) or the outside-change tracking out of the controller.
- Any change to `detachedEdits.ts`, to a test file, to an SwRS text, to the file-size baseline, to
  the dependency-cruiser rules or to the unused-export allow-list.
- Any behaviour, message text or performance change.

## Evidence

All read at the head under test, on the files the change ships.

1. Sizes: `wc -l src/session/features/blockEdits.ts src/session/features/blockEditState.ts
   src/session/features/editWaits.ts` shows each file under 800 and `blockEdits.ts` at 700 lines or
   fewer (target about 655); `just check-limits` passes with `scripts/file-size-baseline.json`
   unchanged.
2. No test changed: `git diff --stat origin/main...HEAD -- test/` prints nothing.
3. The moved code is unchanged: `git diff origin/main...HEAD --color-moved=dimmed-zebra
   --color-moved-ws=no -- src/session/features/` shows the state block and the seven methods as
   moved lines (dimmed), with only the new headers, the imports, the `waits` field and the seven
   delegates as added lines. The PR body says so, with the line ranges moved.
4. Callers untouched: `git diff --stat origin/main...HEAD -- src/` lists only
   `src/session/features/blockEdits.ts`, `blockEditState.ts`, `editWaits.ts` and
   `src/session/previewSession.ts`.
5. `just check` passes (TypeScript, boundaries, sizes, unused exports, markers, unit and contract
   tests, among them `test/session/saveCommand.test.ts`, `test/session/blockReq.requirements.test.ts`,
   `test/session/detachedSave.test.ts`, `test/session/eventFanOut.test.ts`, unchanged).
6. Requirements: `just requirements-update` leaves no diff after its committed output;
   `just requirements-lint` passes, and the check as CI runs it (`okfreq validate --check-links
   --project-root .` and coverage with CI's okfreq version) shows no gap. The generated
   `implemented_in_files` of LIFE-173 and TRUST-005 name `src/session/features/editWaits.ts`.
7. `just preflight` passes (on Windows: its static and security stages; CI runs the others on the
   pull request).

## Questions for the Chief of Staff

1. Keep the controller's public API with seven one-line delegates (this specification: no caller
   or test changes, about 28 lines of delegates kept in `blockEdits.ts`), or move the callers to a
   new `PreviewManager` member such as `manager.editWaits` (about 12 source files and 4 test files
   touched, about 25 more lines of headroom)? The request does not say.
2. The file names `blockEditState.ts` and `editWaits.ts` and the class name `EditWaits` are this
   specification's choice; confirm them, or name others (a new term would go in
   `.agents/glossary/common.md`).
3. Evidence 1 sets `blockEdits.ts` at 700 lines or fewer as the headroom the split must leave; the
   request names no figure. Keep 700, or set another?
