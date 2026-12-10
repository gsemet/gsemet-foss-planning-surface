# CR-581 investigation (read only, code at worktree HEAD; nothing built or run: `just dev` was still running)

Paths below are relative to the worktree `markdown-okf-schema-studio.worktrees/batch-13-CR-581`.

## Files and entry points

- Pending markup: `src/core/frontmatter/propertiesTable.ts` `formatLinkedValue`, line 82-84: the pending link is a
  `<span ... aria-busy="true">` with no href, no tabindex, no `data-sphinx-preview-navigation`; the valid one (line 85 and
  above) is the `<a>`. Area 1 is a local change there (use `linkRequest(link)` as the valid branch does).
- Click resolution: `src/session/features/links.ts` `resolve` (line 84-177, `okf-link:` branch 90-176) and `handleLink`
  (216-). Today: reuse `frontmatterState.result` when `linkResultsRevision === revision` and the cached link is not
  `filename-stem`, else `analyzeWithLinks` (whole analysis) then `setState(..., currentDocument.revision, true)` read AFTER
  the await (line 115-122: the bug the spec names). `handleLink` already drops when the stage's document changed (line 238).
  No revision/uri guard after the awaits (roots 134, validation 143, target read 166).
- Whole-analysis path to split: `src/core/frontmatter/fileLinks.ts` `inspectFrontmatterLinks`; `okfFrontmatter.ts`
  `analyzeFrontmatterWithLinks`; `src/session/features/frontmatter.ts` `analyzeWithLinks` (line 105-116) is where
  `analyzeLink` goes, built with `optionsFor` (71-89). I did not open `fileLinks.ts`/`okfFrontmatter.ts`; the spec's
  assessment of them is not re-checked here.
- Enrichment: `frontmatter.ts` `scheduleLinkEnrichment` (176-197, fireAndForget with no catch that touches the table),
  `enrichLinks` (203-244), `patchPropertiesTable` (308-343), `setState` (119-166), `refresh` (253-280).
- Schedulers of enrichment: `plantUml.ts` `scheduleDeferredWork` (70-79, after every `updatePreview`, rendering.ts:339,
  with `result` + a new generation); `frontmatter.refresh` (278); linked-target watcher (148); `hostEvents.ts` 134, 372.
- Render: `rendering.ts` `updatePreview` (~200-342): calls `setState(..., false)` on every render (247), assigns
  `panel.html` only on a full load (336), or patches content and records `preview.webview` only (310-318, 324-334).
- Page reload detection: `pageMessages.ts` `handlePageState` 272-287 with `contentPatch.ts` `reportsReloadedDocument` (255-265);
  `onReady` `rendering.ts` 565-614; panel show: `sessionFactory.ts` 186-199 (`restorePreviewState`, `renderIfDirty`).
- Test hook file: `src/host-vscode/testHooks.ts` (`deferredWorkPending` line 199 already reads `linkEnrichmentTimer`);
  integration folder `test/integration/realInput/` (`harness.ts`, `run.ts`, `linkEditMode.ts`, `flushBeforeNavigate.ts` are
  the nearest models).

## Candidates (confirm or rule out by reading)

1. Hidden panel reloaded from stale HTML: CONFIRMED by code, to be proven by a test.
   - `activation.ts:428` `createWebviewPanel` options have no `retainContextWhenHidden` (grep finds none in `src/`).
   - `patchPropertiesTable` (frontmatter.ts:325-340) takes the in-place branch when `readyRequestId === stage.requestId`: it
     updates `preview.webview.html` and posts `previewPropertiesTable`; it never assigns `panel.html`. `assignWebviewHtml`
     (pageDocument.ts:49-79) is the only writer and runs only on a full load, so `panel.html` keeps the first-paint table
     (`updatePreview` builds it from `analyzeFrontmatter({inspectLinks:false})`, rendering.ts:234-274: pending links).
   - A reloaded page reports `previewReady` with `requestId === assignedRequestId`. The existing recovery
     (`reportsReloadedDocument`, LIFE-071) fires only when `report.requestId !== stage.requestId`, i.e. when a content patch
     moved the stage on. With the same stage (render, enrichment patch only, hide, show) it returns false, `onReady` re-sends
     live state but not the table, host state says `linkResultsRevision === revision`, nothing resolves again. Matches the
     report ("only a full refresh brings the links back").
   - Second variant, same fix: an enrichment that finishes while the panel is hidden posts to a discarded webview (lost
     message); `panel.html` is stale as well.
   - Suggested smallest fix (spec option A): in `onReady`, when the stage is the current one, `linkResultsRevision ===
     document revision` and `preview.webview.html` differs from what the page loaded (needs a marker: compare the table
     markup of the record with the first paint, or keep a flag set by `patchPropertiesTable` "page was patched with a table
     since its last assignment", reset in `assignWebviewHtml` when `changed`), re-post `previewPropertiesTable` via the same
     path. Flag reset is the cheaper and exact test; do not diff HTML. Alternative B (`panel.html = record` in
     `patchPropertiesTable`) is wrong as is: assigning a changed string reloads the page (the comment at 327-328 says why).
2. Dropped enrichment never rescheduled: LIKELY RULED OUT for the two page changes of Q3; the coder must still try to
   fail it in a test before saying so.
   - Every path that changes document or render goes through a render that ends in `scheduleDeferredWork` -> `scheduleLinkEnrichment`
     (rendering.ts:339). `switchDocument` (previewManager.ts:599-640) calls `queue.cancel`, `clearLastGood`, `showPending(true)`
     and `refreshPreviewDocument`, so a move to another document and back always renders (and enriches) again; no lastGood
     reuse. A drop by `isCurrentRender` means a newer render exists and has scheduled its own enrichment; `scheduleLinkEnrichment`
     clears the previous timer, so only the in-flight one is stale.
   - Remaining gap to check: an enrichment started without `result` (watcher, `refresh`, `onDocumentSaved`) whose patch is
     skipped at the `preview.stage === stage` check because the stage moved: the stage move is a render, which enriches. A
     deferred patch (`deferWhileEditing`) after an editor closes behaves the same. No path found where nothing follows.
   - Note an inconsistency to mention, not fix: `deferWhileHidden` skips a render while hidden but the enrichment timer keeps
     running (see candidate 1 variant).
3. Failed enrichment: CONFIRMED. `enrichLinks` has no catch around `analyzeWithLinks` (frontmatter.ts:221);
   `scheduleLinkEnrichment` only logs through `fireAndForget` ("link enrichment"); the comment at line 190 admits links stay
   pending. Fix as the spec says (catch in `enrichLinks`, guarded by the same document/revision/render checks, then patch).

Click path (area 2) facts: for a not-yet-reusable state the existing code already analyzes the whole frontmatter and records it
(`setState(true)`) without patching the table; the spec removes that record. After a pending click the rest of the table
stays pending (hence the spec's `scheduleLinkEnrichment` on click).

## Smallest change (matches the spec's areas)

1. `propertiesTable.ts`: pending branch becomes the same `<a>` as valid with the pending class, status, aria-busy, title and
   `linkRequest`.
2. `fileLinks.ts` per-link function + `inspectFrontmatterLink`; `okfFrontmatter.ts` `analyzeFrontmatterLink`;
   `frontmatter.ts` `analyzeLink`; `links.ts` `resolve` uses it, no `setState(true)`.
3. `links.ts`: `startUri` / `revision` read with `currentText`; guards after each await; a `{ kind: "dropped" }` return (or the
   same guard in `handleLink`; the former keeps `resolve` pure and `handleDiscovery` must treat it, see risks).
4. Candidate 3 catch + click-path enrichment; candidate 1 fix as above (flag in `PageLoadState`, see
   `src/session/features/pageLoadState.ts`); candidate 2 no code change unless a test fails.

## Risks (values derived or measured from the changed things)

- New `resolve` return kind: `resolve` is also used by `handleDiscovery` (links.ts:202) which spreads the navigation into
  `previewLinkTargets`; `okf-link:` requests are skipped by discovery in the page, but the type union must be handled there too.
  Search consumers of the return type (`grep "kind: \"blocked\""` in `src/session`).
- Changing the pending element from `span` to `a`: search for `okf-link-pending` and `data-okf-link-status` in `src/page`,
  `src/core/preview/styles/propertiesStyles.ts`, `test/visual/`, and in tests asserting `<span class="okf-frontmatter-link
  okf-link-pending"`; the `a` default styles (colour, underline) and `a[href]` rules in the stylesheet may apply (spec says
  no visual change); link tooltip selector excludes pending (`linkTooltip.ts`). The `.okf-link-pending` span-only CSS selectors
  need a check before and after; a visual baseline may move (spec says report it).
- `linkEditTarget` (`linkEditing.ts`) and `bindEditModeCaptureClicks` (`pageInput.ts`) match on the navigation attribute: a
  pending cell in edit mode now matches the capture selector (intended, FMSCHEMA-073 S3).
- Ready-flag for candidate 1 must be cleared in `assignWebviewHtml` (changed branch) and set in `patchPropertiesTable` in-place
  branch only; a content patch carries the whole table (`propertiesTableAwaited = undefined`, pageDocument.ts:243), so a
  content patch must also set it or the page-reload recovery by LIFE-071 covers it (it reloads the record): keep the two
  exclusive to avoid a double post.
- `propertiesTableSeq` / `propertiesTableAwaited` (frontmatter.ts:330-331) are reset by `assignWebviewHtml`; re-posting on ready
  must use the same increment so the page's ordering check accepts it.
- Existing test with a stub to move: `test/session/links.test.ts` ("a frontmatter link finds its marker ...") stubs
  `analyzeWithLinks`; also grep the other tests stubbing it (`test/session/diagReq.settings.requirements.test.ts`).

## Questions only the user can answer

None. (One for the coder to settle: whether `{ kind: "dropped" }` or a guard in `handleLink`; the spec leaves it to the coder.)

## Evidence plan

Kind: behaviour change with a visible state (pending link now activatable; table resolved after a hidden/shown cycle).

- Before/after proof of the cause: a session test (memory host, as the spec's Evidence 5) that fails on `61ad844b`: render, let
  enrichment patch (resolved), simulate a reloaded page (`previewReady` with the assigned stage request id) and assert a
  `previewPropertiesTable` with resolved links is posted (fails before: nothing is posted). Same pattern for the rejected
  `analyzeWithLinks` (Evidence 5 unconditional) and, to rule candidate 2 out, a test that switches document and back
  and asserts the table ends resolved (expected to pass before: its result is the evidence it is ruled out).
- Click: unit/session tests per spec Evidence 1-4 (command output of `fnm exec -- npx vitest run <files>` or the project's
  `just` target; I did not run any).
- Real VS Code (spec Evidence 6): the integration test in `test/integration/realInput/` with the test hook; its pass/fail
  log and a screenshot of the DOM-state step is the shown evidence; a before/after screenshot of the properties table (pending
  link, then resolved after hide/show) via the project's visual tooling or the clip kit is optional and the project
  rules decide (not read here; `AGENTS.md` names `just clip` as manual and not in `check`).
- Cannot be shown: the user's exact "changed pages" gesture (unknown, hence both Q3 variants); a screenshot proving no visual
  change of the pending link is only the visual baselines, not a pixel diff of the real window; timing races of a real
  disk-resolved enrichment (held by the hook instead).
