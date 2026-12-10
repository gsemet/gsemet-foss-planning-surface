# Follow a frontmatter link while its resolution is pending

## Goal

In the properties table, a frontmatter link sometimes stays in its loading state: its text and
spinner stay visible and a click does nothing. The reader saw it after changing pages; only a full
preview refresh brought the links back. After this change:

- a click (or Enter, or Cmd/Ctrl+click in edit mode) on a pending frontmatter link resolves that
  one link on demand and, when its target is valid, follows it in the same activation; otherwise the
  reader gets the same warning as for a resolved broken link;
- a result computed for a page or a revision that changed during the resolution is never followed;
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
  (`resolveFrontmatterLinkRoots`), the stem index and the frontmatter object, all available for a
  single item. The stem suggestions of `analyzeFrontmatterWithLinks` (`filenameStemSuggestions`)
  are for the field editor, not for navigation. So the clicked item is resolved alone (area 2). The
  whole-analysis fallback of the decision applies only if the coder proves this assessment wrong;
  then the round report says why, and the whole analysis is recorded with `setState(..., true)` for
  the revision it was computed from, only when that revision is still shown (area 3 guard).
- **pending-fm-link-Q2 (Chief of Staff):** a click whose result is dropped because the document
  changed stays silent; a failed resolution shows "⚠ Link unavailable" with the message "The linked
  files could not be resolved: {error}" (area 4, candidate 3).
- **pending-fm-link-Q3 (Chief of Staff):** the page change the reader made is not known, so the
  tests cover both: a move to another document in the same preview and back, and a Studio tab
  hidden then shown (Evidence 5 and 6).
- **pending-fm-link-Q4 (Chief of Staff, no behaviour change):** a frontmatter link clicked on the
  page still shown while the preview already switches to another document is followed as today
  (`resolve` falls back to the stage's document); only a change that happens *during* the
  resolution drops the result (area 3).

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

### 2. The host resolves only the clicked item (`src/core/frontmatter/fileLinks.ts`, `okfFrontmatter.ts`, `src/session/features/frontmatter.ts`, `links.ts`)

- `fileLinks.ts`: factor the body of the `inspectFrontmatterLinks` loop into one function that
  resolves one collected link, and add an exported `inspectFrontmatterLink(frontmatter, schema,
  options, identity: { fieldPath, arrayIndex })` that collects the links, picks the one matching the
  identity (same match as `LinkController.resolve` today: `fieldPath` equal, `arrayIndex` equal or
  both undefined) and resolves only it. `inspectFrontmatterLinks` uses the same per-link function,
  so both paths give the same result for the same item (a unit test checks it, Evidence 2).
- `okfFrontmatter.ts`: add `analyzeFrontmatterLink(options, identity)` beside
  `analyzeFrontmatterWithLinks`: `prepareAnalysis`, then `inspectFrontmatterLink` with the same
  `linkInspectionOptions` (stem index included). It returns the one `FrontmatterLinkResult`, or
  undefined when the identity matches no link. It computes no stem suggestions and no fields.
- `src/session/features/frontmatter.ts`: `FrontmatterController.analyzeLink(preview, filePath,
  sourceText, identity, workspaceRoots)` wraps it with `optionsFor`, like `analyzeWithLinks`.
- `LinkController.resolve` (`okf-link:` branch, `src/session/features/links.ts`): keep reusing the
  cached result when `canReuseResolvedLinks` and the cached link is not a filename stem (today's
  rule). Otherwise call `analyzeLink` for the clicked identity instead of `analyzeWithLinks`, and
  **do not** call `setState(..., true)` with it (a single item is not a resolved table). The rest is
  unchanged: `status !== "valid"` returns `blocked` with the link's message ("The frontmatter link
  is unavailable." when it has none), then roots, `validateResolvedPreviewNavigation`, marker line.
  So an invalid or unavailable pending link shows "Markdown OKF-Schema Studio could not follow the
  link: {reason}" through `handleLink`, as a resolved one does (FMSCHEMA-073 S4, S5).

### 3. A result of a page or revision changed during the resolution is never followed (`src/session/features/links.ts`)

`resolve` already reads the text once (`currentText`) before any await and picks `currentDocument`
(the preview's document, or the stage's document while the preview switches: kept as is, Q4).
Next to the text it records what the click started from: `const startUri = preview.documentUri`
and `const revision = currentDocument.revision`. After the item resolution, and after each later
await whose result is used to navigate (roots, validation, target read), it returns a silent drop
(no `local` navigation, no `blocked`) when the preview is disposed, when `preview.documentUri !==
startUri`, or when `currentDocument.revision !== revision`. It never compares `preview.documentUri`
with `currentDocument.id`, so a click on the page still shown while the preview already switches is
followed as today (Q4). The drop needs a return the caller does not turn into a warning (for example
a new `{ kind: "dropped" }` handled by `handleLink` like its existing silent return, or `handleLink`
checking the same guard); the coder picks one and names it in the round report. `handleLink`
already returns silently when the stage's document changed; this does the same for a revision
change (decision Q2).

Bug fixed on the way: today, after `await analyzeWithLinks`, `resolve` calls `setState(...,
currentDocument.revision, true)` reading the revision after the await, so an analysis of old text
can be recorded as the resolved links of a newer revision. With area 2 the click no longer records
state; if the fallback of the decision is used, it records the analysis with `revision` (the one
read with the text) and only when the revision is unchanged.

The existing test `test/session/links.test.ts` ("a frontmatter link finds its marker with the
identity of the text it was analysed from") stubs `analyzeWithLinks` on the frontmatter controller.
Its stub moves to `analyzeLink` (returning the one link instead of a result with `linkResults`);
its assertion (the marker identity comes from the text read before the await) keeps its intent and
still passes. The round report says so.

### 4. No permanently misleading loading state (`src/session/features/frontmatter.ts`, `rendering.ts`, `sessionFactory.ts`)

**Investigation first (round 1).** The coder proves, with a test that fails on `61ad844b`, which
path leaves a shown table pending for the current revision, covering both page changes of Q3 (a
move to another document in the same preview and back; a Studio tab hidden then shown).
Candidates found while writing this specification, to confirm or rule out in the round report:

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
   stale brings no new render with its own enrichment (for example a move to another document and
   back), nothing resolves the shown table.
3. *Failed enrichment.* A rejection of `analyzeWithLinks` is logged by `fireAndForget` ("link
   enrichment") and "leaves the table as it is (links pending)" (comment in
   `scheduleLinkEnrichment`).

**Fix.** The outcome: for the revision the page shows, a properties table with pending links is
resolved without a manual refresh. Candidates 1 and 2 get a code change **only if** the
investigation proves them; candidate 3 and the click path are fixed unconditionally.

- Candidate 1, if proven: when a page reports ready (`onReady`) for the current stage and the host
  holds resolved links for the shown document and revision (`linkResultsRevision === revision`)
  whose markup differs from the table the loaded page was assigned, the host posts the resolved
  table (`previewPropertiesTable`, through `patchPropertiesTable` with the current stage's source
  mapping), so a page reloaded after being hidden shows resolved links. Another fix of the same
  cause (for example keeping `panel.html` in step with the record without reloading the page) is
  acceptable if the round report says why; the panel option `retainContextWhenHidden` is not turned
  on by this CR (memory cost, out of scope).
- Candidate 2, if proven: an enrichment dropped as stale, or a links patch skipped because the
  stage moved on, schedules a new `scheduleLinkEnrichment` for the preview's current document and
  revision when the shown table still has pending links for it and no other enrichment is
  scheduled; never a loop (at most one reschedule per drop, and none when the preview is disposed or
  shows another document).
- Candidate 3 (unconditional): a failed enrichment replaces each pending link of the shown revision
  by an unavailable link (status `unavailable`, code `W15`, warning mark ⚠ and the label "Link
  unavailable", message "The linked files could not be resolved: {error}"), so no spinner stays
  (decision Q2). It never overwrites a result of a newer revision.
- Click path (unconditional): a click on a pending link (area 2) also calls
  `scheduleLinkEnrichment` for the current document and revision when `linkResultsRevision !==
  revision`, so the rest of the table catches up after a click even when the cause is one not
  listed here.

Each candidate ruled out is named in the round report with the evidence; a cause found that is not
listed here is proven, fixed and named the same way.

## Requirements (okfreq)

Read `requirements/guidelines/requirements.guidelines.md` and
`requirements/guidelines/project.guidelines.md` ("During a change") first.

- `SwRS-MDOKFSTUDIO-FMSCHEMA-063` (scope frontmatter-schema):
  - S5 "First paint" now says the pending link is a keyboard-focusable link carrying the navigation
    request `okf-link` and the status `pending`, with its spinner and busy mark.
  - New scenario (unconditional) "Link resolution failed": each pending link shows ⚠ Link
    unavailable with its message.
  - If candidate 1 is proven: a scenario "Panel shown again after being hidden: the table shows the
    resolved links".
  - If candidate 2 is proven: S8 "Document changed meanwhile" is updated: a stale result is dropped
    and nothing is patched, *then* the links are resolved for the current revision (one reschedule);
    "while an editor is open the swap waits" stays.
  - A scenario for any other proven cause, in the same shape.
  - Update the description and Verification notes; keep "The first render and the 300 ms table
    refresh do not touch the file system for links".
- `SwRS-MDOKFSTUDIO-FMSCHEMA-073` (unconditional): add a scenario "Pending link": GIVEN a pending
  link WHEN it is activated THEN only that link is resolved, a valid target is followed in the same
  activation and an unusable one shows the warning with its reason; and a refusal scenario
  "Document changed during the resolution": a result for a revision or page that changed while the
  link was resolved is not followed and no warning is shown. `implemented_in_files` gains
  `src/core/frontmatter/fileLinks.ts` if the marker lands there.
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
- Changing what happens to a click on the page still shown while the preview already switches
  (Q4).
- The known issue of FMSCHEMA-063 (native titles on the pending link and spinner) stays as is.

## Evidence

Each test fails on `61ad844b` and passes at the head under test (constitution, section 3). Items
marked *if proven* exist only for a cause the investigation proves; the round report says which.

1. `test/core/frontmatter/propertiesTable.test.ts`: a pending link renders as `<a … tabindex="0">`
   with `data-sphinx-preview-navigation` equal to `linkRequest` of the link, `data-okf-link-status=
   "pending"`, `aria-busy="true"` and the spinner; a pending list item gets its own request with its
   `arrayIndex`.
2. `test/core/frontmatter/linkFiles.memory.test.ts` (memory file system): `inspectFrontmatterLink`
   for one item of a frontmatter with several links makes no stat, realpath or read of another
   item's target (the roots and the stem index are excluded from this count), and returns a result
   deep-equal to that item in `inspectFrontmatterLinks`, for a valid, a not-found and a
   filename-stem link; an identity that matches no link returns undefined.
3. `test/session/links.test.ts`: (a) an `okf-link:` request with no reusable resolved state calls
   `analyzeLink` with the clicked identity, never `analyzeWithLinks`, and never `setState(..., true)`;
   a valid result navigates, an invalid one returns `blocked` with its message; (b) the document's
   revision changes while the item is resolved: no navigation and no warning from `handleLink`;
   (c) the preview switches to another document while the item is resolved: same; (d) a click
   received while the preview already points to another document resolves against the stage's
   document and navigates, as on `61ad844b` (Q4; this one passes on both); (e) the existing marker
   identity test passes with its stub moved to `analyzeLink`.
4. Page test (`test/page/`, the harness `runtimeScroll.test.ts` uses): a click and Enter on a pending
   link post one `previewLink` with its `okf-link:` request; in edit mode a plain click opens the
   field editor and Cmd/Ctrl+click posts `previewLink`; hovering it shows no Studio tooltip.
5. Session tests (the frontmatter controller with a memory host, as
   `test/session/diagReq.settings.requirements.test.ts` stubs it, or `test/host-memory/`):
   - unconditional: a rejected `analyzeWithLinks` ends with no pending link in the posted markup
     and each formerly pending link unavailable with the message "The linked files could not be
     resolved: …"; a click on a pending link schedules an enrichment for the current revision;
   - if candidate 1 is proven: a panel hidden then shown again (a new `previewReady` for the current
     stage after the table was patched) ends with the resolved table posted to the page;
   - if candidate 2 is proven: a move to another document and back drops the stale enrichment and
     reschedules it once for the current revision; no reschedule when the preview is disposed.
6. Integration, real VS Code, real input (`test/integration/realInput/`, a new file registered in
   `run.ts`, using `harness.ts`): a document with a frontmatter link is shown in Studio.
   - Unconditional: with the link enrichment held back, the properties table in the page's DOM shows
     the link as pending (`[data-okf-link-status="pending"]`, read through `withCurrentFrame`); a
     real pointer click on it (Playwright `page.mouse` on the frame's element box, not a synthetic
     `dispatchEvent`) opens the target in the editor. The enrichment is held back by a new test-only
     hook in `src/host-vscode/testHooks.ts` (none exists today), for example
     `holdLinkEnrichmentForTests(hold: boolean)`, which sets a flag `scheduleLinkEnrichment` reads
     to not start its timer while held; production code never sets it, and the test releases it in
     a `finally`.
   - If candidate 1 is proven: the Studio tab is hidden behind another editor tab and shown again;
     the table in the page's DOM shows the link valid (`data-okf-link-status="valid"`) without a
     refresh.
   - If candidate 2 is proven: the preview moves to another document and back; the table in the
     page's DOM shows the link valid without a refresh.
7. `just check` and `just preflight` pass (on Windows, the stages it runs; CI runs the rest,
   including the integration job with `-f heavy=true` on the branch).

## Questions for the Chief of Staff

None: the decisions of `02-answers.md` and the "Decided by the Chief of Staff" section below cover
every behaviour this specification sets.

## Decided by the Chief of Staff (2026-12-09)

- A click whose result is dropped because the document changed during the resolution stays silent,
  as already happens when the document changes.
- When link resolution fails, each pending link becomes "⚠ Link unavailable" with the message "The
  linked files could not be resolved: {error}", as proposed.
- The tests cover both page changes (another document and back; Studio tab hidden then shown).
- A click on the page still shown while the preview already switches is followed as today.
