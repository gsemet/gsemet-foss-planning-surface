# Keep frontmatter display choices when navigating between documents

## Goal

A reader who hides or shows the Description column of the frontmatter properties table, or
collapses or expands the frontmatter properties, and then moves to another Markdown document in the
same preview panel finds both controls as they left them. Today the Description column takes the
new document's own start state and the properties table always comes back expanded. After this
change the panel carries the reader's latest state of each control, independently and in both
directions, across every move between documents, going back to a document seen before included.
The carried state only changes what is shown: a document's stored Description choice changes only
when the reader presses the Description toggle on that document (owner's decision, Q1 below). A
document without frontmatter or without a schema in between loses neither state. Jumping to a
specific frontmatter row still expands the table, as today.

## Why it changes today (read-only findings)

- A move to another document in the side preview (the one that follows the active editor: editor
  change, link, Back and Next, the Open Preview command on another file) runs
  `PreviewManager.switchAfterFlush` then `switchDocument` (`src/session/previewManager.ts`). It
  shows the pending page, sets `session.state = session.states.get(<new document>)` and renders a
  new page: `showPreview` (`src/session/features/rendering.ts`) patches the content only for the same
  `activeDocumentIdentity` and `activeDocumentPath`; otherwise `assignWebviewHtml` loads a full page.
- A switch to a document of another root, or a change of trust, replaces the session in the same
  panel (`replaceSession`, `src/session/previewManager.ts`); `createSession`
  (`src/session/sessionFactory.ts`) is the only place that reads the stored Description choice
  (`WorkspaceChoices.collapsedDescriptionsOf`, `src/session/workspaceChoices.ts`).
- Description column, page side: `src/page/runtime.ts` sets `state.descriptionsCollapsed` from the
  webview's saved state when it is for the same document, else `context.initialState` (the session's
  per-document panel state from `RenderingController.runtimeContext`), else `window.innerWidth <=
  640`. So a first visit to B in a switch gets the width default (Known issue of
  SwRS-MDOKFSTUDIO-FMSCHEMA-014), and a return to A gets A's older per-document panel state.
- Description column, host side: every page-state message carries `descriptionsCollapsed`
  (`previewReady` in `src/page/features/contentPatch.ts`, `previewScroll`/`previewState` from
  `stateSnapshot` in `src/page/features/scrollCore.ts`, `previewRefresh` in
  `src/page/features/pageInput.ts`), and `ViewStateController.recordPreviewState`
  (`src/session/features/viewState.ts`) writes it to the workspace map
  (`recordCollapsedDescriptions`) each time. A carried value shown on B would therefore become B's
  stored choice, against Q1; the narrow-width default also becomes a stored choice today.
- Frontmatter properties: `state.frontmatterCollapsed` starts `false` in `src/page/runtime.ts`, is
  flipped by the toggle (`bindClicks` in `src/page/features/pageInput.ts`), set back to `false` by
  the issue badge (same file) and by the line marker on a property row (`openWhatHides`,
  `src/page/features/lineMarker.ts`), and is never posted to the host
  (SwRS-MDOKFSTUDIO-FMSCHEMA-090 S3: "never stored in the panel state or the workspace").

## What changes

### 1. The panel holds the carried state of each control (host)

- `ViewStateController` (`src/session/features/viewState.ts`) keeps, per preview panel, a
  `WeakMap<PreviewPanel, { descriptionsCollapsed?: boolean; frontmatterCollapsed?: boolean }>`, the
  same pattern as the histories of `HistoryController` (`src/session/features/history.ts`), so it
  outlives a session that `replaceSession` recreates in the same panel. The two fields are set and
  read independently.
- What sets each field is open: question 1. Either (a) every page-state message that carries the
  field (the state the page shows, automatic expansions included), or (b) only a reader's press of
  that control's toggle. A field not yet set leaves the page to its current start rules.
- Nothing of it is written to the workspace state, the settings or the panel state: it is not kept
  across a VS Code restart and not shared with another preview panel (out of scope, `01-intent.md`).
  A new panel starts with nothing carried.

### 2. The page starts with the panel's carried state

- New optional boot context field in `PreviewRuntimeContext` (`src/core/protocol/bootContext.ts`):
  `carriedView?: { descriptionsCollapsed?: boolean; frontmatterCollapsed?: boolean }`, filled by
  `RenderingController.runtimeContext` (`src/session/features/rendering.ts`) from the panel's map.
  It is not part of `runtimeContextKey` (`src/core/preview/contentPatch.ts`): a content patch keeps
  the running page, which already holds and reports the same state.
- Whether it is passed on every page load of the panel or only on a load for another document than
  the panel's previous page is question 2.
- `src/page/runtime.ts`, Description column: `state.descriptionsCollapsed` is
  `context.carriedView?.descriptionsCollapsed`, else today's chain (saved webview state of the same
  document, `initialState`, width default). Returning to A therefore shows the carried state, not
  A's older per-document panel state.
- `src/page/runtime.ts`, frontmatter properties: `state.frontmatterCollapsed` is
  `context.carriedView?.frontmatterCollapsed ?? false`, and the page applies it through
  `applyFrontmatterVisibility` (`src/page/features/pageInput.ts`) before the first paint, so
  `html[data-okf-frontmatter-collapsed]`, the toggle's `aria-expanded`, `aria-label` and `title`
  ("Expand frontmatter properties" / "Collapse frontmatter properties") match from the start.
- The controls themselves do not change: same buttons, icons, labels, keyboard behaviour
  (Enter/Space, SwRS-MDOKFSTUDIO-FMSCHEMA-090 S4) and alert-row `colspan`
  (`applyDescriptionVisibility`).

### 3. The page reports both states, and says when the reader pressed a toggle

- `PageStateFields` (`src/core/protocol/pageToHostMessages.ts`) gains `frontmatterCollapsed?:
  boolean` and `viewToggle?: "descriptions" | "frontmatter"`. The host uses each only when it has
  that type (a boolean, one of the two strings) and ignores any other value, as it does for
  `descriptionsCollapsed` (`parsePreviewPanelState`, SwRS-MDOKFSTUDIO-LIFE-137).
- The page adds `frontmatterCollapsed: state.frontmatterCollapsed` wherever it adds
  `descriptionsCollapsed` today (`postPreviewReady` in `src/page/features/contentPatch.ts`,
  `stateSnapshot` in `src/page/features/scrollCore.ts`, `refreshPreview` in
  `src/page/features/pageInput.ts`).
- A press of the Description toggle posts its `previewState` (as today) with `viewToggle:
  "descriptions"`. A press of the frontmatter toggle, which posts nothing today, posts a
  `previewState` the same way with `viewToggle: "frontmatter"`. With option (a) of question 1, the
  issue badge and the line marker's expansion of the table also post a `previewState` (without
  `viewToggle`), so the carried state follows what is shown.
- `frontmatterCollapsed` is not added to `PreviewPanelState` (`src/core/state/previewState.ts`):
  it stays out of the saved panel state and the workspace.

### 4. The stored Description choice changes only on a reader's press (Q1)

- `ViewStateController.recordPreviewState` calls `choices.recordCollapsedDescriptions` only for a
  message with `viewToggle: "descriptions"`. Any other page-state message still updates the
  session's panel state (`preview.state`, `preview.states`) and the panel's carried state, but no
  longer the workspace map.
- Consequences, both intended by Q1: arriving on B with a carried state never changes B's stored
  choice; the narrow-width default of a page (`innerWidth <= 640`) is no longer written as if it were
  a choice.
- Unchanged: `createSession` still reads the stored choice of the first document of a new panel or
  of a restored panel without a saved value (SwRS-MDOKFSTUDIO-FMSCHEMA-014 S4), and a saved panel
  state still wins over it; in a session replaced inside the same panel the carried state wins over
  both, as in a switch. The panel state kept for a restart (`descriptionsCollapsed` of
  `PreviewPanelState`) still records what is shown (SwRS-MDOKFSTUDIO-LIFE-127, unchanged).

### 5. Documents without a schema or frontmatter

- The carried state lives in the host per panel, not in the page's table: a page with no
  properties table, or a table without a Description column (no schema documentation), keeps the
  booted values in `state` and reports them unchanged, so A (collapsed) then B (no frontmatter) then
  C shows C collapsed. Neither control is shown on such a page, so the reader cannot change it there.
- `applyFrontmatterVisibility` and `applyDescriptionVisibility` already work on a page without the
  table (attribute on `html`, no button to update); nothing else changes there.

### 6. Navigation to a specific frontmatter row: unchanged

- A jump that lands on a property row (a link or an `okf-link:` frontmatter link with a marker line,
  Back/Next to a line, the line marker of SwRS-MDOKFSTUDIO-LIFE-194) still expands a collapsed
  table first and marks the row (`openWhatHides`), even when the carried state is collapsed. The
  issue badge still expands it before focusing the first row with an issue. A marker on another
  frontmatter line (a fence, a comment) still leaves it collapsed.
- Whether that automatic expansion becomes the carried state for the next document follows
  question 1: yes with (a), no with (b).

### 7. Requirements (okfreq)

Follow `requirements/guidelines/requirements.guidelines.md` and `project.guidelines.md` ("During a
change"); scope `frontmatter-schema`.

- StRS-MDOKFSTUDIO-FMSCHEMA-001: its user need and scenario S1 ("Read and fold the properties") gain
  "my choices to hide the Description column and to fold the properties hold while I move between
  documents in the same preview". If it is approved, its re-approval goes to the owner.
- SwRS-MDOKFSTUDIO-FMSCHEMA-014: S3 says the workspace state is written when the reader presses the
  toggle, not when the page reports its state; S4 gains the rows "a carried state in the panel →
  used before the saved webview state, the panel state, the stored choice and the width default"
  and "a narrow start without a press → nothing stored"; the Known issue "the stored choice is read
  only when a session is created and not after a switch" is reworded: after a switch the carried
  state applies, and the stored choice of the arrival document is neither read nor written.
- SwRS-MDOKFSTUDIO-FMSCHEMA-090: S3 rows "A page loads while the table was collapsed in the previous
  page → shown … never stored in the panel state or the workspace" change intent by this request:
  the state is kept in the panel's memory and a page loaded in the panel starts in it (scope per
  question 2); still never in the panel state or the workspace. "A document is opened in a new
  preview → shown" stays.
- A new SwRS (`okfreq new`, never a hand-made id) for the carry across navigation: both controls,
  independent, both directions, A → B → A, a document without frontmatter in between, a switch to
  another root (replaced session), a new panel starting without a carried state, a row jump still
  expanding; unless the requirements guideline says it belongs in FMSCHEMA-014 and -090.
- SwRS-MDOKFSTUDIO-LIFE-125 (what `recordPreviewState` records) and SwRS-MDOKFSTUDIO-LIFE-137
  (accepted field types) take the two new fields.
- Markers move with the code: `@implements_req` at the new code in `viewState.ts`, `rendering.ts`,
  `bootContext.ts`, `pageToHostMessages.ts`, `page/runtime.ts`, `pageInput.ts`; `@tests_req` in the
  tests of section 8.
- `just requirements-update` and a dated entry in `requirements/tiers/log.md`.

### 8. Tests (each fails on the current code)

- Page, `test/page/runtimeScroll.test.ts` and `test/page/runtimeFrontmatterFields.test.ts` (harness
  `test/page/runtimeHarness.ts`, which gains a `carriedView` boot option):
  - `carriedView.descriptionsCollapsed` true wins over a saved webview state and an `initialState`
    of false and over a wide viewport; false wins over a narrow viewport; absent: today's chain;
  - `carriedView.frontmatterCollapsed` true: `data-okf-frontmatter-collapsed="true"`, toggle
    `aria-expanded="false"`, labelled "Expand frontmatter properties"; false or absent: expanded;
  - a press of each toggle posts `previewState` with its `viewToggle` and both booleans; the other
    control's state is unchanged;
  - a page without a properties table booted with both carried values reports them unchanged;
  - with the table carried collapsed, a line marker on a property row expands it and marks the row
    (`test/page/runtimeLineMarkerPlacement.test.ts`), and the issue badge expands it.
- Protocol, `test/core/protocol/pageToHost.test.ts`: `frontmatterCollapsed` and `viewToggle` of the
  wrong type are ignored and the rest of the message is kept.
- Host, `test/host/lifeReq.requirements.test.ts` (its existing switch-to-B helpers):
  - Description: collapse on A, switch to B (stored: shown) → B's boot context carries collapsed;
    back to A → collapsed even though A's panel state from the first visit said shown; then expand
    on A, B and back: shown both ways;
  - frontmatter: the same, both directions, and independent of the Description column (one changed,
    the other kept);
  - Q1: after arriving on B with a carried state, `collapsedDescriptionsOf(B)` is unchanged; after a
    press on B it holds the pressed value; a `previewReady` from a narrow page writes nothing;
  - A → B without frontmatter → C keeps both states;
  - a switch to a document of another root (replaced session, same panel) keeps both states; a new
    panel starts with nothing carried and reads the stored choice.
- Real window, `test/integration/previewEditing.test.ts` (next to the existing Description test
  that waits for `html[data-okf-descriptions-collapsed="true"]`): in the side preview, collapse the
  Description column and the frontmatter properties on A, open B, see both collapsed, expand both,
  return to A, see both expanded.
- Visual: no new element or style; no new capture.

### 9. Writing skill

No rendered syntax changes: `skills/writing-for-markdown-okf-schema-studio/` is not touched.

## Out of scope

- Keeping the choices across a VS Code restart.
- Sharing them between separate preview panels, including the new Studio tab a link opens from a
  Studio tab (`showDocument` with `fromStudioTab`, a separate panel; see question 3).
- Any change to the controls' markup, icons, labels, styles or keyboard behaviour, and to the
  Description choice's 200-document map, its migration and its malformed-value handling
  (SwRS-MDOKFSTUDIO-FMSCHEMA-014 S5 to S7).

## Evidence

- The tests of section 8 pass at the pushed head and fail on `main` before the change.
- `just requirements-lint` and `just requirements-update` clean; the SwRS of section 7 point to the
  tests that check them.
- `just preflight` passes (on Windows, its static and security stages; CI runs the real-window jobs,
  started with `gh workflow run ci.yml --ref <branch> -f heavy=true` since the integration and
  acceptance jobs do not run on a pull request).
- A short clip or two screenshots for the PR: both controls collapsed on A, B opened with both
  collapsed, back on A after expanding them on B.
- Same files as the batch's `keep-side-by-side-mode-across-navigation` (`bootContext.ts`,
  `rendering.ts` `runtimeContext`, `page/runtime.ts`, a per-panel `WeakMap`): the two branches touch
  the same lines and should be stacked.

## Questions for the Chief of Staff

1. What the panel carries for each control. (a) The state the page shows when the reader leaves the
   document, whatever set it: a press, the document's stored choice, the narrow-width default, an
   automatic expansion by a row jump or the issue badge. (b) Only the reader's last press of that
   toggle in the panel; before any press, each document keeps today's start state (for the
   Description column after a switch: the width default). Proposed: (a), one rule the reader sees
   ("what I had on screen stays"), and it is what lets a document without the table pass the state
   on. This is a behaviour question for the owner.
2. A page reload of the same document (the Refresh button, a render that cannot be patched): with
   the state held by the panel, the frontmatter properties now stay collapsed where today they come
   back expanded (SwRS-MDOKFSTUDIO-FMSCHEMA-090 S3). The request speaks of navigation only.
   Proposed: apply the panel's state on every page load of the panel (one rule; the same answer as
   question 2 of `keep-side-by-side-mode-across-navigation`). Accept, or limit it to document moves?
3. A link followed from a Studio tab (Open With) opens or reveals the target in another Studio tab,
   a separate panel, so nothing is carried there. Confirm it stays out of scope as "sharing between
   separate preview panels".
4. StRS-MDOKFSTUDIO-FMSCHEMA-001 gains a user case: if it is approved, confirm its re-approval is
   asked of the owner at review time of this CR.
