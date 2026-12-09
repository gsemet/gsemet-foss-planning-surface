# Keep the side-by-side mode when navigating between documents

## Goal

A reader who turns on the toolbar's Side-by-side button (changes since the last commit) and then
moves to another Markdown document in the same preview panel finds the mode as they left it. Today
the mode falls back to off on every document change and must be turned on again. After this change
the panel keeps the reader's latest choice, on or off, across every move between documents, going
back to a document seen before included. While the mode is on, each document is compared with its
own last commit only; when no comparison can be made for a document, the mode stays on, no card is
shown and a short message says so.

## Why it resets today (read-only findings)

- A move to another document always loads a new page: `showPreview` in
  `src/session/features/rendering.ts` patches the content only when the previous and next stage
  have the same `activeDocumentIdentity` and `activeDocumentPath`; otherwise `assignWebviewHtml`
  loads the full page.
- The new page starts with the mode off: `installSideBySide` in `src/page/modules/sideBySide.ts`
  sets `on = false`, and `paint()` writes `data-sphinx-preview-sbs="off"`.
- The host still has `IncomingState.sideBySide` true (`src/session/features/incomingChanges.ts`), so
  it posts `previewBaselineDiff`; the page answers in `setBaseline` with
  `previewSideBySideChanged { on: false }` ("A reloaded page starts with the diff off while the host
  still sends it: tell the host"), and the host turns the mode off.
- The host state lives on the `PreviewSession` (`preview.incoming`, created by
  `createIncomingState()` in `src/session/previewSession.ts`). A switch to a document of another
  root recreates the session (`src/session/features/history.ts`: "the history belongs to the panel,
  so it outlives the session a document switch to another root recreates"), so a choice kept only
  on the session would be lost there too.

## What changes

### 1. The choice belongs to the preview panel (host)

- `IncomingChangesController` (`src/session/features/incomingChanges.ts`) keeps the reader's
  side-by-side choice per preview panel, in a `WeakMap<PreviewPanel, boolean>` like the one
  `HistoryController` keeps for its histories, so it outlives a session a switch to another root
  recreates. `setSideBySide(preview, on)` records it there as well as in `preview.incoming.sideBySide`;
  a new session of the same panel starts with `incoming.sideBySide` equal to the panel's choice.
- The choice is not written to workspace state or settings: it is not kept across a VS Code restart
  and it is not shared between two preview panels (both out of scope, see below). A new panel starts
  off, as today.
- The host gives the page the choice when it loads: a new optional boot context field
  `initialSideBySide?: boolean` in `PreviewRuntimeContext` (`src/core/protocol/bootContext.ts`),
  filled in `showPreview` (`src/session/features/rendering.ts`) next to `initialPaletteMode`. It is
  not part of `runtimeContextKey` (`src/core/preview/contentPatch.ts`, built from
  `PREVIEW_STARTUP_SETTING_KEYS`): a patched page keeps its live mode, and a press of the button
  must not turn the next edit's content patch into a full reload.

### 2. The page starts in the panel's choice

- `installSideBySide` (`src/page/modules/sideBySide.ts`) starts with `on = context.initialSideBySide
  === true` (its `SideBySideContext` gains the field; `src/page/runtime.ts` passes it from the boot
  context), paints the button pressed and labelled "Hide side-by-side changes since last commit" and
  sets `data-sphinx-preview-sbs="on"` before the first baseline arrives.
- `setBaseline` keeps telling the host "off" only when the page is really off; a page that starts on
  never posts `previewSideBySideChanged { on: false }` on its own.
- The button, its label, its tooltip and the message it posts on a press do not change
  (SwRS-MDOKFSTUDIO-REVIEW-008 S1, except the "page just loaded" row, see section 6).

### 3. Each document is compared with its own last commit, never another's

- The host's rendered-baseline cache `IncomingState.baseline` is keyed by the document as well as by
  the HEAD text: today `post()` reuses `state.baseline.html` whenever `state.baseline.text ===
  base.text`, so two documents with the same text at the last commit (two copies of a template)
  would share a rendering made for the first one (its relative links, images and source mapping).
  The key becomes the shown document's path (`stage.activeDocumentPath`) plus the HEAD text; a move
  to another document always renders that document's own baseline.
- The page never shows a card made from another document's baseline: a new page holds no baseline
  until its own arrives; a `previewBaselineDiff` addressed to an earlier render is dropped by the
  existing render addressing (`addressing: "render"` in `src/core/protocol/hostToPage.ts`), and
  `render()` already skips a baseline whose `revision` is not the page's. The change keeps both and
  tests them across a navigation (section 7).
- No stale card: on a move the old page and its cards go with the page load; on a move back the
  page starts empty and draws the cards of the baseline the host posts for that document at that
  time (a commit made in between is taken into account, as `watchBaseline` already does).

### 4. A document with no comparison available

Owner's decision (keep-side-by-side-Q1, answer A): the mode stays on, no difference card is shown,
and a short message says that no comparison is available.

- "No comparison available" covers the cases where today's host posts an empty baseline or nothing:
  the file is not known to Git (`host.vcs.headText` returns nothing), the text at the last commit
  cannot be rendered (`renderBaseline` returns `undefined`, or its content would carry a script or a
  nonce), the workspace is untrusted, or the document is not a `file:` document. It does not cover a
  document identical to its last commit: the comparison is available and nothing differs, so the
  page shows no card and no message, as today.
- Protocol: `PreviewBaselineDiffMessage` (`src/core/protocol/hostToPage.ts`) gains a field
  `available: boolean`, checked by `isValidBaselineDiff` (a message without a boolean `available` is
  dropped, like the other malformed baselines of SwRS-MDOKFSTUDIO-REVIEW-009 S4). `postBaseline` in
  `src/session/features/incomingChanges.ts` posts `available: false` with an empty html and no hunk
  in each case above. While the mode is on in an untrusted workspace or for a non-`file:` document,
  the host now posts that unavailable baseline instead of nothing, so the page can say so; it still
  reads nothing from Git there (SwRS-MDOKFSTUDIO-TRUST rules unchanged).
- Page: `setBaseline` (`src/page/modules/sideBySide.ts`, called from
  `src/page/features/hostHandlers.ts`) shows, while the mode is on, in read mode and the last
  baseline says `available: false`, one message element at the top of the content
  (`#sphinx-myst-preview-content`), marked `data-okf-sbs-unavailable`, `role="status"`, with the
  text proposed in question 1. It removes it when the mode goes off, when edit mode goes on, when an
  available baseline arrives and when the page content is replaced. The message is never part of the
  copied or exported content (`src/page/features/rawCopy.ts` lists what the page adds to the chrome).
  Its style goes with the card styles in `src/core/preview/styles/incomingChangeStyles.ts`.
- The single card of a change bar (SwRS-MDOKFSTUDIO-REVIEW-222) shows no message: a bar exists only
  when a comparison was available.
- With `markdownOkfSchemaStudio.preview.showIncomingChanges` off, the Side-by-side button is hidden
  (`incomingChangeStyles.ts`, "the Side-by-side button goes with the Diff button") and nothing is
  read or posted (SwRS-MDOKFSTUDIO-REVIEW-006 S2): no card and no message; the panel's choice is kept
  and applies again when the setting comes back.

### 5. Edit mode: unchanged

- The interaction with edit mode stays as SwRS-MDOKFSTUDIO-REVIEW-008 S2 says: in edit mode the
  button is disabled, no card is shown and the green bars stay; leaving edit mode shows the diff state
  as it was. The no-comparison message follows the cards: hidden in edit mode.
- A move to another document opens it in preview mode (SwRS-MDOKFSTUDIO-LIFE-170, unchanged), so a
  kept "on" shows the new document's cards at once. A page of the same document reloaded in edit mode
  starts with the mode on but the button disabled and no card, and shows the cards when edit mode
  goes off.

### 6. Requirements (okfreq)

Follow `requirements/guidelines/requirements.guidelines.md` and `project.guidelines.md` ("During a
change"); scope `review-annotations`.

- StRS-MDOKFSTUDIO-REVIEW-018 (side-by-side comparison): add the user case "the choice is kept
  while moving between documents of the same panel, and a document with no comparison says so". It
  is `req_lifecycle: proposed`; the change goes to the owner with the CR's review.
- SwRS-MDOKFSTUDIO-REVIEW-008: the S1 row "A page just loaded → the button is not pressed" changes
  intent, by this request: a page loads in the panel's choice (off in a new panel). A new scenario
  covers navigation: on, move to another document, move back (link, Back, Next); off, the same.
- SwRS-MDOKFSTUDIO-REVIEW-006: S2 "No baseline" posts `available: false`; the untrusted and
  non-`file:` rows post an unavailable baseline while the mode is on (still nothing read); the
  baseline cache is per document.
- SwRS-MDOKFSTUDIO-REVIEW-009: S3/S4 take the `available` field.
- A new SwRS (`okfreq new`, never a hand-made id) for the no-comparison message (when it shows, its
  text, `role="status"`, when it goes, never in edit mode, never copied), unless the requirements
  guideline says it belongs in REVIEW-008.
- Markers move with the code: `@implements_req` at the new code in `sideBySide.ts`,
  `incomingChanges.ts`, `rendering.ts`, `bootContext.ts`; `@tests_req` in the tests of section 7.
- `just requirements-update` and a dated entry in `requirements/tiers/log.md`.

### 7. Tests (each fails on the current code)

- Page, `test/page/sideBySideCards.test.ts` / `test/page/runtimePageControls.test.ts` (harness
  `test/page/runtimeHarness.ts`, `test/page/sideBySideDom.ts`):
  - a page booted with `initialSideBySide: true` is pressed, labelled "Hide …", has
    `data-sphinx-preview-sbs="on"`, draws the cards of its baseline and never posts `on: false`;
  - booted with `initialSideBySide` false or absent: today's behaviour;
  - a baseline with `available: false` while on shows the message and no card; an available
    baseline afterwards removes it; off, edit mode on and a content replacement remove it; it is not
    in the raw copy;
  - a baseline whose `revision` or render addressing is another render's draws nothing.
- Protocol, `test/core/protocol/hostToPage.test.ts` (and `hostToPage.holes.test.ts`):
  `previewBaselineDiff` without a boolean `available` is dropped.
- Session, `test/session/reviewReqIncoming.requirements.test.ts` and a navigation test in
  `test/session/previewNavigator.test.ts` or `test/session/links.test.ts`:
  - mode on, follow a link to document B: B's boot context has `initialSideBySide: true` and the host
    posts B's own baseline; Back to A: A's boot context is on and A's baseline is A's; the same with
    the mode off (stays off both ways);
  - a switch to a document of another root (new session, same panel) keeps the choice;
  - two documents with the same HEAD text get each their own rendering (render count and the
    `stage` passed to `renderBaseline`);
  - B unknown to Git, B whose HEAD cannot be rendered, an untrusted workspace: `available: false`,
    the mode still on in the panel; back to a tracked document: its cards;
  - a new panel starts off.
- Real window: extend the incoming-changes scenario (`test/integration/realInput`, real-window gaps in
  `test/integration/realWindowGaps.ts`) or `test/integration/diffPreview.test.ts`: turn the mode on,
  follow a link to a second tracked document, see its cards and not the first's, go Back, see the
  first's cards; follow a link to an untracked document, see the message and no card.
- Visual: `test/visual/capture_sbs_checks.py` gets a capture of the message (light and dark) if the
  visual guideline asks for one for a new page element.

### 8. Writing skill

No rendered syntax changes: `skills/writing-for-markdown-okf-schema-studio/` is not touched.

## Out of scope

- Keeping the choice across a VS Code restart (a restored or new panel starts off).
- Sharing the choice between separate preview panels.
- Any change to the card layout, the word diff, the hunks, the change bars or the single card of a
  bar (SwRS-MDOKFSTUDIO-REVIEW-009, -222).
- Any change to edit mode, the Diff button (SwRS-MDOKFSTUDIO-REVIEW-214) or what is read from Git.

## Evidence

- The tests of section 7 pass at the pushed head and fail on `main` before the change (the
  navigation, cache and message tests).
- `just requirements-lint` and `just requirements-update` clean; the SwRS of section 6 point to the
  tests that check them.
- `just preflight` passes (on Windows, its static and security stages; CI runs the real-window jobs,
  started with `gh workflow run ci.yml --ref <branch> -f heavy=true` since the integration and
  acceptance jobs do not run on a pull request).
- A screenshot or short clip for the PR: mode on, follow a link, the second document's cards; a link
  to an untracked document, the message.

## Decided by the Chief of Staff (2026-12-09)

Routine gaps, settled by the Chief of Staff and told to the owner:

- The message reads "No comparison with the last commit is available for this document." at the top of
  the content, styled like the card labels, as proposed.
- A full reload of the same document keeps the mode on (one rule: the panel holds the choice).
- With `preview.showIncomingChanges` off, the choice is kept silently and applies again when the setting
  comes back.
- StRS-MDOKFSTUDIO-REVIEW-018 is `proposed`, not approved: its new user case is a routine gap, listed in
  the PR for the owner's review; no re-approval is asked before the CR starts.
