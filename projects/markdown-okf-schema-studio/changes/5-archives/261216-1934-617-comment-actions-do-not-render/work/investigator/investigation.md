# CR-617 investigation (read only, origin/main 230f888f)

## 0. Section 3 checked against this main

- Main holds part A's lot 0 only (PR #710: campaign journey `thread`, `editEqualityCorpus.ts`, `perfComplex.ts`). Part A's cost work is NOT here: no placement-check cost test (A's 0.4), no "Comments" corpus document named so (it is the entry `comments`, `test/page/editEqualityCorpus.ts:335`), the CHANGELOG Unreleased shows only CR-613/616/612 lines. "Part A on main" in the brief means #710. The Driver should confirm that is enough for the baseline.
- Section 3 holds: `enabledMystExtensionsFor` check is at `src/session/features/threadChanges.ts:140-144` (only when `claim.update.add.length > 0`, so create and move into the document); `diagnosticsStay` at `:40-49`. A reply/resolve/reopen/delete sends only thread data: confirmed (`send`, `:145`).
- Correction on retarget: `planCodeRetarget` and `planImageRetarget` render nothing and `add` is empty, so they already go in place with extensions on. But an image-target CREATE (`planImageThread`, `imageComments.ts:110`, called up to twice) and a code-target create (`placedTargetBlock`, `documentComments.ts:126`, a bare `renderMyst(written)`; `comments.ts:687` may call `planNewThread` a second time) also render with no context. They are further callers the spec's file list does not name.
- Ids: the spec cites old ids. After CR-620 they are `SwRS-MDOKFSTUDIO-REVIEW-076` (was 257), `MYST-018` (078), `MYST-081` -> `MYST-019`, `REVIEW-046` (226) (`requirements/id-mapping-2026-12.csv`). Code already cites the new ones.

## 1. Cause, in one line

The placement check renders `before` and `after` with `renderMyst(text)` and NO context (`inFilePlacement.ts:453`, `:591`; `topLevelBlocks`/`shownUrls` in `inFileSource.ts` parse on their own). The shown page was rendered by `renderPreviewSource` (`renderPipeline.ts:233`) with `sourcePath`, `enabledMystExtensions`, include/diagram/toctree resolvers. With extensions the two pages can differ, so `classifyCreate` (from `rendered`, `documentComments.ts:191`) cannot be trusted: hence the render fallback.

## 2. Smallest change

1. Extract the context built inline in `renderPreviewSource` (`renderPipeline.ts:240-260`) into an exported `createMystRenderContext(input, files)`; `renderPreviewSource` uses it (no behaviour change; it also keeps the chunk cache keys equal: `sourcePathKey`, `extensionsKey`, `incrementalRender.ts:519`).
2. `planNewThread(source, selection, thread, context?)`: pass `context` to both `renderMyst` calls and to the held-page cache. `heldPages` is keyed by text only (`:441`): key it by text plus `sourcePath` plus sorted extensions, or the held page of one context serves another. Thread the optional arg through `planJsonMove`/`inFileMove.ts:100`, `imageComments.ts:110`, `comments.ts:676,687`, `placedTargetBlock`. Optional keeps every `test/core/comments/*` caller unchanged.
3. In the session, build the context from `host.files`, `stage.activeDocumentPath`, `preview.workspaceRoot`, `preview.restrictedReads` and `enabledMystExtensionsFor(...)`: one place in `comments.ts` (the `changeDocument` plan callback). Remove the check at `threadChanges.ts:138-144` and the import (the file stays far below 800 lines; `inFilePlacement.ts` is 610, `comments.ts` 764: adding there is tight, prefer a new small file for the context helper).
4. Chunks: with the shown render's context, `renderMyst` -> `splitIntoRenderChunks` -> `renderChunkedDocument` already hits `chunkCache` for unchanged chunks, so "before" costs nothing and "after" renders only the changed chunk. Nothing else to write for the bullet; the test below proves it. Whole documents (no chunks) keep two renders.
5. Diagnostics (the bigger one). `diagnosticsStay` today refuses a line `>= firstChangedLine`. New: accept, and shift. The page's status region holds text built by `formatStatusDiagnostic` (`session/webview.ts`, line in the text) and `DiagnosticsController.publish` (`diagnostics.ts:41`) sets Problems entries from `result.diagnostics[].line`. Work: (a) host side, on `applied`, shift `stage.diagnostics[].line` by the update's `lineMap` (`ThreadChangeUpdate.lineMap`, shared function in `threadChangeUpdate.ts`), refuse (fall back) when a diagnostic is inside the written lines; (b) re-publish to the Problems panel from `applied` (a new `publish`-like method taking `stage`, since `publish` wants a `RenderResult`); (c) page: `previewThreadChange` carries the new status diagnostics (`hostToPage.ts:338`, `isThreadChangeUpdate` validator) and `src/page/features/threadChange.ts` calls `applyStatusRegion` (`statusRegion.ts`). Equality with a full render depends on `diagnosticsFitPatch` and the exact text; reuse `formatStatusDiagnostic` on the shifted entries.

## 3. Risks

- Context mismatch is the whole risk: any difference between the check's context and the shown render's (restricted reads, an include changed on disk since the shown render, `listDocuments`) makes the "same page" claim false. The equality tests (hosts + `editEqualityInChromium`) are the guard; keep `enabledMystExtensions` and `sourcePath` identical to what `renderPipeline.ts:341-348` passes.
- The shown HTML ends with `blankRunsMarker` that `renderMyst` does not add: `classifyCreate` already handles blank runs by text; recheck with extensions on.
- `heldPages` key (see 2.2). Value-search for the old key shape: `heldPages` only in `inFilePlacement.ts`.
- Web host: no `conf.py` read in `src/host-web`/`host-memory` (grep empty), so the row "conf.py with extensions" for the web host is "not applicable, the host passes no extensions": the report states it with that code.
- Diagnostics inside the lines the action writes, and diagnostics with `file` of an include (line is the `{include}` line, moves like others): decide per `diagnosticsStay` comment; keep the render for inside.
- No `PERF_KPIS` value or size is touched; no derived value to search for. Requirement text for `REVIEW-076` has known issues to rewrite.
- CR-101 is merged (CR-620 restructure), so the order rule is satisfied; the `comments-on-an-element-of-a-diagram` item also edits `inFilePlacement.ts`: possible conflict.
- Spec test names `threadChangeSession.test.ts` counts `refreshPreviewDocument` calls only (`:108`); it does not see a render inside `planNewThread`. The "0 renders" counter for create must count `renderMyst`/chunk-renderer calls (add a counting hook or spy on `renderChunkedDocument`), otherwise it is green before the change and proves nothing.

## 4. Questions only the user can answer

None. (To flag to the Chief of Staff: section 0, part A cost work is absent; baseline and the cost-of-check test are therefore this change's, or wait for part A's remaining lots.)

## 5. Evidence plan

Kind: performance change on a user action, no visible UI change.
- Before/after figures: `just perf-campaign --document 500k,2m,comments` twice (owner's machine, `evidence/summary.md`, `report.json`, `launches/`), stop-rule values computed from `launches/*.json`; `--profile` for a missed limit. Cannot be shown without the owner's machine time (no CI measures it).
- No-render proof: the counter session test, red output before for create/move with extensions and for a diagnostic below (saved to `evidence/`), green after; the placement-check cost test at 250 vs 1,000 blocks (characters within 10 %).
- Same page: equality tests (`threadCreateInChromium`, `threadChangeInChromium`, `editEqualityInChromium` page and host-web) green, plus the red output of one deliberate defect not committed. The Problems-panel session test.
- Nothing else moved: `just check`, `requirements-lint`, `security-scan`, `preflight` outputs; heavy CI run URL at the final head.
- Not shown: the web host figures (not measured), the 2 MB figures before the owner runs the campaign. No screenshot needed (no visual reference changes; if the status region text changes, a Chromium page test, not an image, shows it).
