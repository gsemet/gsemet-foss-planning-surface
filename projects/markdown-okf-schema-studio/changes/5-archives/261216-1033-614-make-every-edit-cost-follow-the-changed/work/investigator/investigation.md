# CR-614 investigation (read at origin/main f6d3fa31, worktree clean)

Nothing was run: this is a reading. Commands below are proposals.

## 1. State of the base

- origin/main holds the #706 commits (5ba6fcef, 8978c443, f6d3fa31), although `gh pr view 706` says OPEN (mergedAt null): the spec's "merged main" holds, the PR state is odd (landed by rebase, or not closed). Ask the steering session only if the PR link matters for the changelog line.
- The spec section 3 was read at ad9405e4. f6d3fa31 ("keep unchanged blocks when a large document patch lands") came after: see step 3.

## 2. Lot 0: what exists, what remains

| Item | Exists | Remains |
| --- | --- | --- |
| 0.1 `references` document | no. `PERF_COMPLEX_DOCUMENTS` (test/probe/perfComplexDocument.ts:39) has `500k`, `2m`, `diagrams`, `nesting`, `comments`; `PerfComplexVariant` = mix, diagrams, nesting, comments | add a `references` variant (500k size, mix + a footnote, labelled section, `{ref}`, link def, numbered figure per tenth section) and a table row; the 5 existing SHA-256 (perfComplexDocument.ts:409 prints them) must not change; header table in perfComplex.ts:1-10; `perfCampaign.ts` `DocumentName` derives from the map so `--document references` comes free; test in test/build/perfComplexDocument.test.ts |
| 0.1 `thread` journey | no. `Journey` = open, scroll, select, comment, type, live (perfComplex.ts:35; JOURNEYS list in perfCampaignReport.ts) | new journey (Reply/Resolve/Reopen/Delete to change shown, limit 500), new `METRICS` row(s), `SAMPLES`, `--journey` list, report tests in test/build/perfCampaign.test.ts |
| 0.1 `editModeLeave` | no. `editModeToggle` is pooled over enter and leave in `type()` (perfComplex.ts:452, 3 commits) | report the last value of `type` after 3 commits as its own key + METRICS row (no limit given in section 4 table: spec says report apart; use 100 like the toggle, to confirm) |
| 0.1 `--profile-commits <n>` | no. `profiles()` passes the default (SAMPLES.commit = 3 for the normal run; spec says profile makes 1 commit) | option in `parseArguments` (perfCampaign.ts:~76-86), pass through `Run`/`STUDIO_PERF_COMPLEX` JSON to `type(context, keys, commits)` (already takes `commits`) |
| 0.1 CONTRIBUTING.md "Performance campaign" | to update | yes |
| 0.3 corpus + 2 tests | none: no `test/page/editEqualityCorpus.ts`, no `editEquality*` test. Reusable: `contentOf`, `firstDifference` in test/page/threadChangeHelpers.ts; `test/host-web/hostPage.ts`, `harness.ts`; neighbours test/page/contentPatchInChromium.test.ts, contentPatchDeltaInChromium.test.ts, threadChangeInChromium.test.ts | create all; add both compiled paths to `test:breakout` (package.json:486 lists out/test/page/*.js and out/test/host-web/*.js; CI already runs it with STUDIO_REQUIRE_CHROMIUM=1) |
| 0.4 counters | `countPageParse`/`parsedPageCount` exist (src/core/preview/pageParseCounter.ts), used by html-sanitizer.ts:621,706, incrementalSanitize.ts:134, contentPatch.ts:97 (`analyze`) | per-step counter tests (see steps) |
| 0.5 properties table | DONE by CR-613. `patchPropertiesTable` (src/session/features/frontmatter.ts:472-501) now writes `propertiesTableHtml: markup` into the record; test `O-4` exists in test/session/linkEnrichment.test.ts:~275 (`@tests_req FMSCHEMA-004#S4`, `LIFE-069#S11`), plus a planner unit test in test/core/security/incrementalSanitize.test.ts:145. CR-613 delivery names it (pr-body.md:39) | run O-4 on the base for evidence #6 ("green on merged main"); the spec's red-before output is not obtainable (fix already in). Add no test unless O-4 is judged not to cover "render with a table equal to the OLD value": it covers the first-paint-table case, which is that scenario. No fix commit needed |

CR-613 evidence holds no "after" campaign (evidence/: sanitizer diff, restyle probe, mutation logs): nothing to quote beside the baseline.

Campaign code notes: the five existing documents must keep their digest; METRICS lives in perfCampaignReport.ts:21-33 (`commitToRender`, `keyToPreview`, `editModeToggle` present; no `editModeLeave`, no `thread`). perfCampaign.ts is 316 lines, perfComplex.ts 775 (limit 1500 in test/).

## 3. Step 1 (render cache): all remains

`splitIntoRenderChunks` (src/core/render/incrementalRender.ts:124) returns `undefined` for: whole-text `FOOTNOTE_SYNTAX` or `MYST_CROSS_REF` (`{ref|numref|eq}` + backtick) tests at line 127; per line `LINK_REF_DEF`, `MYST_TARGET_LABEL`, `DIRECTIVE_NAME_OR_LABEL`, `TOC_MARKER` (213-221). No numbered-construct or repeated-heading bail-out exists at base (CR-613 did not add one): the spec's "if CR-613 sent them" is false, so those two categories are only a risk of wrong output, not a bail-out; the equality corpus must show they are correct per chunk, or step 1 must add the cross-chunk state (numbering counts before a chunk, duplicate slugs).
Chunk cache key (renderChunkedDocument, :318) = sourcePath, frontmatterHash, extensionsKey, digest(chunk.text). Context passed to chunks: `frontmatterPrefix + chunk.text`; no document-wide state is passed today, so step 1 needs a per-render "document facts" digest (definitions, label targets, counts before the chunk) added to the key of dependent chunks only, and the renderer (mystRenderer.ts:537, renderSingleChunk callback) must accept it. Cache key of the sanitizer: incrementalSanitize.ts keyPrefix at :136 (outputRoot, sourceFile, documentId) and per-chunk key = digest of rendered html, so it follows unless links/footnote hrefs change.
Risks: footnote numbering and back-links cross chunks; `{numref}` needs counts from earlier chunks; `{eq}` needs equation labels from elsewhere; heading slug dedup; TOC marker needs all headings. Tests that pin the current `undefined`: test/core/render/incrementalRender.test.ts:44-52 (footnote, link def, label, `{ref}`, TOC): they are expectations to change construct by construct (the spec says no existing test is weakened: the change is the intended one, to be flagged in the PR). Shipped-file case `docs/user/review-comments.md` footnote syntax in code: the regex at :127 runs before fence tracking, so it bails today.
Counter proposal: characters given to `renderSingleChunk` for a one-word edit, 250 vs 1,000 blocks, within 10 percent. Instrument via the callback in a unit test (no code change in src).
Evidence for the margin (50 percent on `references` keyToPreview) is a real-window campaign: owner's machine only.

## 4. Step 2 (host handles only what changed): all remains

- `updatePreview` (src/session/features/rendering.ts:~303-370) calls `planContentPatch(pageForPlan(previousPage), pageForPlan(page))` at :336 BEFORE `planContentPatchDelta` at :360 (which reads only chunk summaries). To flip the order: run the delta planner first; its precondition set is `previousWebview.sanitizedChunks`, shell key, properties table. `planContentPatchDelta` (src/core/preview/contentPatchDelta.ts) does not check the shell key (head, scripts, nonce, theme, status) at all: today that check is implicit in `planContentPatch` (`analyze`, contentPatch.ts:96, which parses the page: `countPageParse`). So step 2 must carry a "shell key" in the webview record (built in src/session/webview.ts ~:356-430, where `sanitizedChunks`, `propertiesTableHtml`, `blankRunsHtml` are recorded) and compare it. `contentPatch.contentHtml` is also used when there is no delta: build lazily.
- The recorded `webview.html` is built with the whole page every render (webview.ts:~420 `html`); it must become lazy (a getter or `parts`) for load, full patch and export. Search every reader of `preview.webview.html` / `.description` before changing the type (rendering.ts previousPage, frontmatter.ts `replacePropertiesTableInPage`, threadChanges.ts:223, baselineDiff.ts:65).
- `replacePropertiesTableEdits` (src/core/frontmatter/propertiesTable.ts) and `replacePropertiesTableInPage` (frontmatter.ts:~485) parse the page when there is no description: use `description` (src/core/preview/pageDescription.ts) as spec says.
- Thread-only change marks the record `outdated` (threadChanges.ts:214-223); the planner returns `undefined` on `previous.outdated` (contentPatchDelta.ts:36), so the next edit gets a full page: needs the record brought to the new text.
- `baselineDiff.ts:7,65` uses `extractMainContent(page.html)` (parse). 
- `pageParseCounter`: `rewriteSphinxHtmlChunks` counts 1 at incrementalSanitize.ts:134 per render (matches the spec). Change to count only when every chunk is parsed (needs the cache hit info already in that function). Tests expecting 1: E3 and R3 in test/host/lifeReq.requirements.test.ts (small docs, unchanged).
- Counter proposal: characters posted to the page (`postContentPatch` payload) 250 vs 1,000 blocks within 10 percent, plus `parsedPageCount` delta 0 per keystroke and per frontmatter refresh in a chunked doc (test/host or test/session with a chunked document).

## 5. Step 3 (page patch): partly done by f6d3fa31

- `applyDelta` (src/page/modules/contentMorph.ts:~335-458) ALREADY pairs the incoming middle elements with the old ones by key (`planKeyedMorph` on `describe(outerHTML)` hash), keeps equal blocks (and their insert points) and only inserts the others; it returns `freshElements`. So spec 3 bullet 1 is done in substance ("every block of a changed section is replaced" is out of date). What remains of bullet 1: it hashes the `outerHTML` of every incoming element (only the changed range, not the whole page: acceptable) and kept nodes are keyed from recorded sources (no outerHTML of the page). It does not return removed blocks. A cheaper compare-by-hash is possibly already the case: step 3's first bullet can be reduced to returning `removed`. Verify with a DOM-count probe before coding.
- `initializeContent` (src/page/features/contentPatch.ts:158-214) runs on the whole document: applyEditMode, warningBanner, sticky headings, description/frontmatter visibility, figure sizes, span colours, images, `headingFold.apply`, `blankLines.refresh`, `find.refresh`, `chipToggle`, `tabs`, `inlineThreads`, `incomingChanges`, `sideBySide`, `commentThreads.apply`, `firstClearance`, `markWideTables`, `widthMode`, `tocColumn`, `scroll.measure`. Only link hints (:~125) already use `deltaFreshElements`. This is the real remaining work: thread `{ added, removed }` into `initializeContent` and into ~12 features; `commentThreads.apply` (src/page/modules/commentPlan.ts, commentPlacements.ts, commentThreads.ts) re-plans every thread: needs the "block changed or not placed or holds the quote" test.
- Counter in Chromium (MutationObserver and geometry reads: `getBoundingClientRect`/offset reads need a spy) at 250 vs 1,000 blocks with 100 threads in edit mode: test/page/contentPatchDeltaInChromium.test.ts is the model.
- Existing page tests likely to need care: contentPatchInChromium, contentPatchDeltaInChromium, commentHighlightBlocksInChromium, insertHoverInChromium, frameReadsInChromium.

## 6. Smallest change and order of commits

1. `test(perf): campaign additions` (0.1: references, thread, editModeLeave, --profile-commits, CONTRIBUTING, build tests).
2. `test: equality of an edited page and a fresh render` (0.3 corpus + 2 breakout tests, "full render expected" for References) + O-4 run for 0.5 (no code).
3. [after baseline] `perf(render): ...` step 1 (+ flip References expectations, update incrementalRender.test.ts rows, counter test).
4. `perf(session): ...` step 2.
5. `perf(page): ...` step 3.
6. requirements (LIFE-069, 119, REVIEW-223/224, TABLE-127; `okfreq`; log.md), changelog `perf:` line with campaign figures, CONTRIBUTING.
Steps 3-5 are conditional on the baseline (rule in spec section 4: a step runs only if its own journey misses target). Lot 0 always ships.

## 7. Questions for the user

None blocking. For the steering session: (a) PR #706 shows OPEN while its commits are on main: confirm the changelog line may name it; (b) limit of `editModeLeave` (assume 100 ms as `editModeToggle`).

## 8. Evidence plan

Kind: performance change, no visual change (no screenshot; no visual reference image may change).
- Before and after: `just perf-campaign` reports (`summary.md`, `report.json`, `launches/`) in `evidence/`, on the owner's machine only, commands exactly as in spec sections 4 and 5 (baseline 15 launches, steps, final full 15). The project has no screenshot guideline relevant here; the technique is the campaign plus unit/Chromium tests.
- Counter tests: red output on the commit before each step (run the new test against the pre-step tree, e.g. by stashing the src change via a temporary worktree checkout; never `git stash`), green after.
- Equality tests: one deliberate defect per step, red log, not committed.
- 0.5: O-4 and the planner test, green at base.
- `just check`, `just requirements-lint`, `just security-scan`, `just preflight` (Windows runs only the static and security stages); heavy CI via `gh workflow run ci.yml --ref <branch> -f heavy=true`, with the run URL; `test:breakout` and `visual` job durations from the CI run at the final head (budget 7.5 min of 15 for the visual job).
Cannot be shown: the campaign gains (owner's machine, unlocked and idle; no CI job); web host timing; the JAR PlantUML engine; the red proof of 0.5 (fix already in).
