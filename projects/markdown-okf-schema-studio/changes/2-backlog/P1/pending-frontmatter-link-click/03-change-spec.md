# Follow a frontmatter link while its resolution is pending

## Goal

In the properties table, a frontmatter link sometimes stays in its loading state: its text and
spinner stay visible and a click does nothing. The reader saw it after changing pages; only a full
preview refresh brought the links back. After this change:

- a click (or Enter, or Cmd/Ctrl+click in edit mode) on a pending frontmatter link resolves that
  one link on demand and, when its target is valid, follows it in the same activation; otherwise the
  reader gets the same warning as for a resolved broken link;
- a result computed for a page or a revision that has since changed is never followed;
- the cause of the stuck loading state is found, proven by a test and fixed, and no pending link
  survives a finished, failed or dropped link resolution of the shown revision.

## Decisions (from `02-answers.md`)

- **pending-fm-link-Q1 (owner):** resolve only the clicked item when that is possible without a
  redesign; otherwise analyze the whole frontmatter once and cache the result for the other links
  of the page. The CR also investigates why links stay pending and removes a permanently misleading
  loading state; a result for a page or revision that has since changed is never followed.
- Assessment (required by `01-intent.md`), from the code at `61ad844b`: item scoping is possible
  without a redesign. `inspectFrontmatterLinks` in `src/core/frontmatter/fileLinks.ts` resolves each
  collected link in its own loop iteration (`resolveFilenameStem` or `resolveExact`, then
  `linkedFileDetails`); the only inputs shared between items are the roots
  (`resolveFrontmatterLinkRoots`) and the frontmatter object, both available for a single item.
  The stem suggestions of `analyzeFrontmatterWithLinks` (`filenameStemSuggestions`) are for the
  field editor, not for navigation. So the clicked item is resolved alone (area 2). The
  whole-analysis fallback of the decision applies only if the coder proves this assessment wrong;
  then the round report says why, and the whole analysis is recorded with `setState(..., true)` for
  the revision it was computed from (area 3 guard), as the click path does today.

## What changes

### 1. The pending link is activatable (`src/core/frontmatter/propertiesTable.ts`)

`formatLinkedValue` renders a `pending` link as the same `<a href="#" role="link" tabindex="0">`
as a valid one, with `class="okf-frontmatter-link okf-link-pending"`,
`data-okf-link-status="pending"`, `aria-busy="true"`, the title "Loading linked file" and the
navigation request `data-sphinx-preview-navigation="okf-link:…"` from `linkRequest(link)`; its
content keeps `<span class="okf-link-pending-text">` and the spinner `<span class="okf-link-spinner"
role="status" aria-label="File links are being resolved">`.

Consequences that hold with no other page change, and that the coder checks:

- `src/page/modules/linkNavigation.ts` `activate` posts `previewLink` for it on click, middle click,
  Enter and Space; `beforeNavigate` still flushes an open editor's save first (CR 025 path).
- Edit mode: `bindEditModeCaptureClicks` (`src/page/features/pageInput.ts`) matches
  `a[data-sphinx-preview-navigation^="okf-link:"]`, so a plain click on a pending link in an
  editable value cell opens the field editor and Cmd/Ctrl+click follows it, as for a valid link
  (FMSCHEMA-073 S3). `linkEditTarget` (`linkEditing.ts`) keeps excluding it.
- Link discovery skips `okf-link:` requests (`discover`), so no discovery request is added.
- The Studio link tooltip keeps skipping pending links: `LINK_TOOLTIP_SELECTOR` in
  `src/page/features/linkTooltip.ts` is unchanged (FMSCHEMA-063 S6 keeps its intent).
- Look: the pending link keeps today's look (`.okf-frontmatter-link.okf-link-pending` and
  `.okf-link-pending-text` in `src/core/preview/styles/propertiesStyles.ts`); an `<a>` must not add
  a colour, underline or outline the span did not have, apart from the existing
  `.okf-frontmatter-link:focus-visible` outline now that it can take focus. If a visual baseline of
  `test/visual/` changes, the round report shows the before and after and says why.

### 2. The host resolves only the clicked item (`src/core/frontmatter/fileLinks.ts`, `okfFrontmatter.ts`, `src/session/features/links.ts`)

- `fileLinks.ts`: factor the body of the `inspectFrontmatterLinks` loop into one function that
  resolves one collected link, and add an exported `inspectFrontmatterLink(frontmatter, schema,
  options, identity: { fieldPath, arrayIndex })` that collects the links, picks the one matching the
  identity (same match as `LinkController.resolve` today: `fieldPath` equal, `arrayIndex` equal or
  both undefined) and resolves only it. `inspectFrontmatterLinks` uses the same per-link function,
  so both paths give the same result for the same item (a unit test checks it, area 5).
- `okfFrontmatter.ts`: add `analyzeFrontmatterLink(options, identity)` beside
  `analyzeFrontmatterWithLinks`: `prepareAnalysis`, then `inspectFrontmatterLink` with the same
  `linkInspectionOptions` (stem index included). It returns the one `FrontmatterLinkResult`, or
  undefined when the identity matches no link. It computes no stem suggestions and no fields.
- `src/session/features/frontmatter.ts`: `FrontmatterController.analyzeLink(preview, filePath,
  sourceText, identity, workspaceRoots)` wraps it with `optionsFor`, like `analyzeWithLinks`.
- `LinkController.resolve` (`okf-link:` branch): keep reusing the cached result when
  `canReuseResolvedLinks` and the cached link is not a filename stem (today's rule). Otherwise call
  `analyzeLink` for the clicked identity instead of `analyzeWithLinks`, and **do not** call
  `setState(..., true)` with it (a single item is not a resolved table). The rest is unchanged:
  `status !== "valid"` returns `blocked` with the link's message ("The frontmatter link is
  unavailable." when it has none), then roots, `validateResolvedPreviewNavigation`, marker line.
  So an invalid or unavailable pending link shows "Markdown OKF-Schema Studio could not follow the
  link: {reason}" through `handleLink`, as a resolved one does (FMSCHEMA-073 S4, S5).

### 3. A result of a changed page or revision is never followed (`src/session/features/links.ts`)

`resolve` already reads the text once (`currentText`) before any await. It also records the
revision with it (`const revision = currentDocument.revision`). After the item resolution (and
after each later await whose result is used to navigate: roots, validation, target read), it
returns without navigating when the preview no longer shows that document
(`preview.documentUri !== currentDocument.id`), when `preview.document !== currentDocument`, or when
`currentDocument.revision !== revision`. A stale result is dropped with no warning and no
navigation; `handleLink` already drops silently when the stage's document changed, and this does the
same for a revision change (open question 1).

Bug fixed on the way: today, after `await analyzeWithLinks`, `resolve` calls `setState(...,
currentDocument.revision, true)` reading the revision after the await, so an analysis of old text
can be recorded as the resolved links of a newer revision. With area 2 the click no longer records
state; if the fallback of the decision is used, it records the analysis with `revision` (the one
read with the text) and only when the revision is unchanged.

The existing test `test/session/links.test.ts` ("finds its marker with the identity of the text it
was analysed from") changes the text during validation without changing `revision`; its assertion
keeps its intent and still passes.

### 4. No permanently misleading loading state (`src/session/features/frontmatter.ts`, `rendering.ts`, `sessionFactory.ts`)

**Investigation first (round 1).** The coder proves, with a test that fails on `61ad844b`, which
path leaves a shown table pending for the current revision, starting with the observed page-switch
scenario. Candidates found while writing this specification, to confirm or rule out in the round
report:

1. *Hidden panel reloaded from stale HTML (leading candidate).* The Studio panel is created without
   `retainContextWhenHidden` (`src/host-vscode/activation.ts` `createWebviewPanel`), so VS Code
   discards a hidden webview and reloads it from the last assigned `panel.html` when it is shown
   again. `patchPropertiesTable` deliberately updates only the record (`preview.webview.html`) and
   posts `previewPropertiesTable`; `panel.html` keeps the first-paint table with pending links. On
   show, `sessionFactory.ts` calls `restorePreviewState` and `renderIfDirty`, and `onReady`
   (`rendering.ts`) re-sends live state but not the properties table; the host state already says
   `linkResultsRevision === revision`, so no enrichment runs again. A full refresh re-renders, which
   matches what the reader saw.
2. *Dropped enrichment never rescheduled.* `enrichLinks` returns without work when the document,
   revision or render changed during its await, and the `deferWhileEditing(preview, "links", …)`
   patch is skipped when `preview.stage !== stage` by the time it runs. If the change that made it
   stale brings no new render with its own enrichment, nothing resolves the shown table.
3. *Failed enrichment.* A rejection of `analyzeWithLinks` is logged by `fireAndForget` ("link
   enrichment") and "leaves the table as it is (links pending)".

**Fix.** Whatever the proven cause, the outcome is: for the revision the page shows, a properties
table with pending links is resolved without a manual refresh.

- For candidate 1: when a page reports ready (`onReady`) for the current stage and the host holds
  resolved links for the shown document and revision (`linkResultsRevision === revision`) whose
  markup differs from the table the loaded page was assigned, the host posts the resolved table
  (`previewPropertiesTable`, through `patchPropertiesTable` with the current stage's source
  mapping), so a page reloaded after being hidden shows resolved links. Another fix of the same
  cause (for example keeping `panel.html` in step with the record without reloading the page) is
  acceptable if the round report says why; the panel option `retainContextWhenHidden` is not turned
  on by this CR (memory cost, out of scope).
- For candidate 2: an enrichment dropped as stale, or a links patch skipped because the stage
  moved on, schedules a new `scheduleLinkEnrichment` for the preview's current document and revision
  when the shown table still has pending links for it and no other enrichment is scheduled; never a
  loop (at most one reschedule per drop, and none when the preview is disposed or shows another
  document).
- For candidate 3: a failed enrichment replaces each pending link of the shown revision by an
  unavailable link (status `unavailable`, code `W15`, warning mark ⚠ and the label "Link
  unavailable", message "The linked files could not be resolved: {error}"), so no spinner stays
  (open question 2). It never overwrites a result of a newer revision.
- A click on a pending link (area 2) also calls `scheduleLinkEnrichment` for the current document
  and revision when `linkResultsRevision !== revision`, so the rest of the table catches up after a
  click even when the cause is one not listed here.

Only the causes the investigation proves get a code change beyond the click path; each candidate
ruled out is named in the round report with the evidence.

## Requirements (okfreq)

Read `requirements/guidelines/requirements.guidelines.md` and
`requirements/guidelines/project.guidelines.md` ("During a change") first.

- `SwRS-MDOKFSTUDIO-FMSCHEMA-063` (scope frontmatter-schema): S5 "First paint" now says the pending
  link is a keyboard-focusable link carrying the navigation request `okf-link` and the status
  `pending`, with its spinner and busy mark; add scenarios for the cause proven in area 4 (for
  example "Panel shown again after being hidden: the table shows the resolved links") and "Link
  resolution failed: each pending link shows ⚠ Link unavailable". Update the description and
  Verification notes; keep "The first render and the 300 ms table refresh do not touch the file
  system for links".
- `SwRS-MDOKFSTUDIO-FMSCHEMA-073`: add a scenario "Pending link": GIVEN a pending link WHEN it is
  activated THEN only that link is resolved, a valid target is followed in the same activation and
  an unusable one shows the warning with its reason; and a refusal scenario "Document changed
  meanwhile": a result for a revision or page that changed during the resolution is not followed and
  no warning is shown. `implemented_in_files` gains `src/core/frontmatter/fileLinks.ts` if the
  marker lands there.
- Markers: `@implements_req` at `inspectFrontmatterLink`, at the pending branch of
  `formatLinkedValue`, at the revision guard of `resolve` and at each area-4 fix; `@tests_req
  <ID>#<S>` in each new test. No new StRS. If an SwRS for the panel reload belongs to another scope
  (for example `LIFE`), use `okfreq new` there instead of FMSCHEMA-063 and say so in the round
  report.
- Then `just requirements-update` and a dated entry in `requirements/tiers/log.md`.

The writing skill `skills/writing-for-markdown-okf-schema-studio/` does not change: no rendered
syntax changes.

## Out of scope

- Turning on `retainContextWhenHidden` for the Studio panel.
- Changing how a resolved (valid, invalid, unavailable) link looks or behaves, the 150 ms
  enrichment timer, or the stem suggestions of the field editor.
- Showing a Studio tooltip on a pending link (FMSCHEMA-063 S6 stays).
- Caching single-item results across clicks.
- The known issue of FMSCHEMA-063 (native titles on the pending link and spinner) stays as is.

## Evidence

Each test fails on `61ad844b` and passes at the head under test (constitution, section 3).

1. `test/core/frontmatter/propertiesTable.test.ts`: a pending link renders as `<a … tabindex="0">`
   with `data-sphinx-preview-navigation` equal to `linkRequest` of the link, `data-okf-link-status=
   "pending"`, `aria-busy="true"` and the spinner; a pending list item gets its own request with its
   `arrayIndex`.
2. `test/core/frontmatter/linkFiles.memory.test.ts` (memory file system): `inspectFrontmatterLink`
   for one item of a frontmatter with several links reads only the files of that item (count the
   reads or stat calls) and returns a result deep-equal to that item in `inspectFrontmatterLinks`,
   for a valid, a not-found and a filename-stem link; an identity that matches no link returns
   undefined.
3. `test/session/links.test.ts`: (a) an `okf-link:` request with no reusable resolved state calls
   `analyzeLink` with the clicked identity, never `analyzeWithLinks`, and never `setState(..., true)`;
   a valid result navigates, an invalid one returns `blocked` with its message; (b) the document's
   revision changes while the item is resolved: `resolve` returns no `local` navigation and no
   warning is shown by `handleLink`; (c) the preview switches to another document meanwhile: same;
   (d) the existing snapshot test still passes unchanged.
4. Page test (`test/page/`, the harness `runtimeScroll.test.ts` uses): a click and Enter on a pending
   link post one `previewLink` with its `okf-link:` request; in edit mode a plain click opens the
   field editor and Cmd/Ctrl+click posts `previewLink`; hovering it shows no Studio tooltip.
5. Session test of the proven cause (the frontmatter controller with a memory host, as
   `test/session/diagReq.settings.requirements.test.ts` stubs it, or `test/host-memory/`): for the
   page switch, a panel hidden then shown again (a new `previewReady` for the current stage after
   the table was patched) ends with the resolved table posted to the page; a failed
   `analyzeWithLinks` ends with no pending link in the posted markup; a dropped stale enrichment is
   rescheduled once for the current revision, and not when the preview is disposed.
6. Integration (`test/integration/`, real VS Code, in a file other than `previewEditing.test.ts`,
   which is near the 1 500-line limit): a document with a frontmatter link is shown; the Studio tab
   is hidden behind another editor tab and shown again; the properties table shows the link as
   valid without a refresh (read through the test hooks of `src/host-vscode/testHooks.ts`, e.g.
   `propertiesTableAwaited`); and a click on a link still pending (enrichment held back by the test)
   opens the target in the editor.
7. `just check` and `just preflight` pass (on Windows, the stages it runs; CI runs the rest,
   including the integration job with `-f heavy=true` on the branch).

## Decided by the Chief of Staff (2026-12-09)

- A click whose result is dropped because the document changed during the resolution stays silent, as
  already happens when the document changes.
- When link resolution fails, each pending link becomes "⚠ Link unavailable" with the message "The linked
  files could not be resolved: {error}", as proposed.
