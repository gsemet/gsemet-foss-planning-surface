# Investigation CR-607 (first, before round 1)

Head read: worktree `batch-14-CR-607`, `f117d09f` (base = CR-604 branch). Spec line numbers (origin/main
`170f3d3d`) re-found at this head. Command output below is from reading files and `git diff 170f3d3d HEAD`;
no test or gate was run.

## What the performance rework closed

Nothing of the two points. `git diff 170f3d3d HEAD` on `frontmatter.ts`, `links.ts`, `hostEvents.ts`,
`sessionFactory.ts` and `sharedWatchers.ts` shows only unrelated edits (schemaPreload seam for the web host,
`replacePropertiesTableInPage`, `threadChanges.tryApply` before the refresh, `webview.outdated`). Both points
are still open, so both get a change. CR-596's web host exists (`src/host-web/webHost.ts:29`
`WEB_CAPABILITIES.watch: false`, its `watcher.watch` is inert), but no code under `src/session` reads
`capabilities.watch` yet.

## Where each place is now (spec line -> head)

| Spec | Head |
| --- | --- |
| `rendering.ts:239` render analysis | `rendering.ts:249` (`analyzeFrontmatter` inline, `inspectLinks:false`), then `manager.frontmatter.setState(..., false)` at 262 |
| `frontmatter.ts:98` analyze / 111 analyzeWithLinks / 125 analyzeLink | same lines (98, 111, 125) |
| `frontmatter.ts:291/309/316` refresh | `refresh` 291, `analyze` 309, `scheduleLinkEnrichment` 316 (unchanged) |
| `frontmatter.ts:256` enrichLinks | 256 |
| `frontmatter.ts:463` candidate | 465 |
| `links.ts:129` | 129 |
| `sessionFactory.ts:159` | 161 |
| `hostEvents.ts:98` / 103 / 127-135 / 152 | 98 / 103 / 130-139 / 152 (shifted 3-4 lines by the `tryApply` block above, not these) |
| `sharedWatchers.ts:142`, comment 166-167 | 142, 166-167 |
| `buildQueue.ts:151` dependsOn | 151 |

## PERF-14: how one edit analyses the frontmatter today

Per edit at one revision R: (1) render finishes -> `showPreview` analyses (no links) and `setState(false)`;
`plantUml.scheduleDeferredWork` (`plantUml.ts:75`) schedules a link enrichment (150 ms) -> `analyzeWithLinks`;
(2) `onDocumentChanged` -> `refreshPreview` -> `frontmatter.refresh` (300 ms) -> `analyze` again, `setState(false)`
(which resets `linkResultsRevision` and puts the pending links back in the table), `patchPropertiesTable`,
then `scheduleLinkEnrichment` again -> `analyzeWithLinks` again. So per edit: 2 linkless analyses and up to 2
link resolutions, and the refresh undoes the resolved table for a moment. `onSettingsChanged` (`hostEvents.ts:496`),
the open-edit branches (337, 344) and the thread-only branch (351) also call `refresh`.

Smallest change (all in `src/session/features/frontmatter.ts`, plus `rendering.ts:249`):
- One `analyze` seam with a per-session cache: key = documentUri + revision + a settings key (the four
  `frontmatterConfiguration` values the options read, `restrictedReads`, `workspaceRoot`, `sessionRoots`,
  file path). Route `rendering.ts:249` through `manager.frontmatter.analyze(...)` (it needs the stage's
  `sourceText`/path, which equal the document text at that revision) so both callers hit the same entry. The
  render may finish before or after the refresh: either order gives one analysis. The candidate analysis at
  `frontmatter.ts:465` must bypass the cache (other text; spec says so).
- Link resolution reuse: keep `lastResolution = {key, linkResults, per-field suggestions}` where key = the
  link-bearing values (`pendingFrontmatterLinks` output: field path, index, raw value, plus the schema's
  `x-okf-link` settings) + the settings above. The refresh and the post-render enrichment skip
  `analyzeWithLinks` when the key equals the previous resolution key and rebuild the table from the fresh
  linkless analysis with the stored link results. This needs a small seam in core: `analyzeFrontmatter` (or a
  sibling) accepting precomputed `linkResults` (and stem suggestions) for `buildFields`/`completeAnalysis`
  (`okfFrontmatter.ts:599/608`), so the summary counts stay right. This also removes the pending flicker: the
  refresh would not call `setState(false)` over resolved links when the key is unchanged.
- MUST keep forced resolution for the callers that mean "the file system changed": a linked target event
  (`hostEvents.ts:135`, the per-target `refresh` in `setState`), `onDocumentSaved` (`hostEvents.ts:377`), the
  click (`links.ts:126`), a create/delete of a Markdown file (filename-stem index, `invalidateStemIndex`; the
  stem suggestions depend on the workspace's files) and a schema-file change. Add a `force` parameter to
  `scheduleLinkEnrichment`; only the refresh and the post-render call pass `false`. Without this the table
  would go stale when a target changes (FMSCHEMA-063/066 behaviours).
- Keep the public names `analyze`, `analyzeWithLinks`, `analyzeLink` on the controller: `test/session/linkEnrichment.test.ts`
  spies `manager.frontmatter.analyzeWithLinks` and calls `manager.frontmatter.analyze` (lines 36, 96, 133, 150, 201).
  The spec's evidence test counts these.
- `onSettingsChanged` refresh at the same revision: the settings key differs, so it re-analyses (correct).
  A schema file edit with no text edit is not in the key today either (the registry checks file dependencies
  per call); the cache would hide it until the next edit. Include the schema registry's validity in the key
  or accept that as a known limit and say so in the PR (risk below).

SwRS: FMSCHEMA-043 (marker `frontmatter.ts:284`, "re-analyse 300 ms after the last change": reword to say the
analysis of a revision already made is reused), FMSCHEMA-063 (enrichment), FMSCHEMA-066/073 as the coder finds.

## PERF-16: the preview-wide `**/*` watch

Today `sessionFactory.ts:161` acquires `(resourceRoot, "**/*")` shared per (base, pattern) by `SharedWatchers`;
every event runs `refreshReferencedPath` (`hostEvents.ts:98`): `isIgnoredWatchPath` (string work), then
`sharedRenders.invalidate()` (103), then `canonicalPath(filePath)` (a `realpath`), then `concerns` (152:
shown file, linked target, `plantUml.includeWatch`, `queue.dependsOn`). The delete handler (`sessionFactory.ts:169`)
resolves two canonical paths per delete event. `session.dependencyWatch` (`previewSession.ts:127`) is disposed at
`previewManager.ts:689`.

Smallest change:
- Replace the one acquire by a `WatchSet` per session (new small module, e.g. `src/session/dependencyWatch.ts`, or
  a method on `HostEvents`): computes the folder set = folders of {the active file, `stage.dependencies` of the last
  good stage (via `session.queue.getState().lastGood.stage.dependencies`; `dependsOn` itself only answers a
  yes/no, so expose the list from the queue or read the stage), the resolved paths of
  `frontmatter.linkedTargetWatchers`, `plantUml.includeWatch`}; one `sharedWatchers.acquire(folder, "*", handlers)`
  per folder (a non-recursive glob; `SharedWatchers` already shares per (base, pattern)); re-run `sync()` which
  acquires new folders and disposes dropped ones, keeping holds that stay.
- `sync()` call points: after a render is shown (`showPreview`, after `preview.stage = result.stage`), after
  `frontmatter.setState(..., true)` changes the target set, after `plantUml.includeWatch.remember`
  (`plantUml.ts:173`) and `clear` (`previewManager.ts:644`), on document switch (`switchAfterFlush` /
  `requestDocument`: the active path changes), and at creation. Disposed in `disposeSession`.
- The ignored-folder filter stays in `refreshReferencedPath` (LIFE-044 S3), unchanged.
- `watch: false` host: the `sync()` returns without acquiring (read `host.capabilities.watch`). The foreign-document
  path `refreshPreview -> refreshReferencedPath` (editor edits of an include, not a watcher event) is a separate
  trigger and stays as is.
- Keep the file-granular noise out of the realpath: a folder pattern `*` still delivers every sibling of the
  active file. The evidence demands "no refresh and no `realpath`" for a file outside the dependencies. Do a cheap
  gate before `canonicalPath`: a `Set` of the watched raw file names per folder (basename + folder), skip the event
  when its raw path is not there. A glob `{a.md,b.md}` per folder is possible (`globLiteral` exists,
  `sessionDocuments.ts:37`) but it does not escape `,` and a long include list makes a long pattern; prefer `*`
  plus the raw-path gate. Caveat: a dependency reached through a symlink arrives under another raw name; the
  present code resolves canonically, so the gate must test both the raw path and (only when raw misses and the
  folder holds a symlinked dependency) nothing more: state this limit in the SwRS "Known issues" or compare
  against `stage.dependencies` as the render recorded them (already the resolved `read.path`).
- Order of events for missing -> created: folder of a not-yet-existing file is watched because the dependency
  list holds the candidate path (see question 1).
- Reword `sharedWatchers.ts:166-167` ("rides on the shared recursive workspace watcher"): after this CR no
  recursive preview watch exists; the host's watcher of a path inside a workspace folder is the VS Code
  watcher itself (may still sit on VS Code's own recursive watcher). Keep the direct `fs.watch`.
- Tests that name `"**/*"` and must change: `test/session/eventFanOut.test.ts:159,184` (share/last-release tests
  move to the per-folder pattern), `test/host/lifeReqHarness.ts:182` (`entry.pattern === "**/*" && entry.base === root`).
  Both use their own fake watcher; `src/host-memory` has no `Watcher` (only `linkedTargets`): the spec's
  "memory host" test should build the fake watcher like `eventFanOut.test.ts` does, or the coder adds a small
  memory `Watcher` to `src/host-memory/memoryHostPorts.ts` (then `test/host-memory/memoryHostSession.test.ts:32`,
  `preloadedSchemas.test.ts:94` could use it). `test/host-web/webHost.test.ts:113` is unrelated (the web host).
- Other cross-cutting: `SwRS LIFE-143` S1-S3 (shared watchers, "previews of one root share one watcher") and its
  `LIFE-044`, `DIAG-053`, plus a new SwRS "no recursive watch" (`okfreq new`); `previewSession.ts:125` comment
  ("every file below the resource root") reworded.

## Spec premises that do not hold at this head (need a decision)

`stage.dependencies` is filled only by `{include}` that were read, toctree entries, diagram/chart files and the
candidate path of a **missing diagram or chart file** (`diagramFiles.ts:49`, `diagramKindSteps.ts:79`;
test `diagramKindsShipped.test.ts:244` "a missing file is watched for its creation"). So:

1. A **missing `{include}`** is not a dependency: `renderPipeline.ts:231` `resolveInclude` returns undefined with
   no candidate (`mystRenderer.ts:107-113`, `expandIncludes` line 161). Today, creating the include later does not
   refresh the preview through `**/*` either (`concerns` is false). The spec lists "a missing include refreshes
   once created" as an existing behaviour to keep. It is not one.
2. **Plain local images** (`![](a.png)`) are not dependencies anywhere (`grep dependencies.add` in `src/core/render`:
   includes, toctree, diagram files only; `previewSession.ts:125` comment says "includes, images" but the code does
   not). Today a changed image does not refresh the preview via the watch. The spec lists "a changed image
   refreshes the preview" and "a missing image refreshed once created" as existing behaviours. They are not.

Either the CR keeps behaviour (the watched set is the same set `concerns` already answers: active file, linked
targets, PlantUML includes, `stage.dependencies` incl. missing diagram candidates), and the two behaviours are
dropped from the spec's list and evidence; or the CR adds them (core change: record the resolved path and the
candidate of a missing include in `resolveInclude`, collect image sources in the renderer, a new SwRS for each),
which widens it ("does not widen them"). Recommended: the first, because the guarantee "what the preview shows does
not change" and the "smallest change" favour it. Needs the user's word.

## Risks

- Stale link table if the "unchanged key" reuse is applied to a target/save/stem/schema event (forced path needed).
- A watch folder missing from the set silently loses a refresh (active-document's own folder, the include's, the
  linked target's, a PlantUML include's `watch` candidate, an included include's folder). Test each source.
- Rebuild timing: the set rebuilt only after a render shows; a new include appears in `lastGood` at that time,
  while a render in flight reads files not yet watched (a window of one render, as today's `**/*` covered it).
  Acceptable? Alternative: sync also when the build completes (`handleQueueState`).
- Race on delete/create of the active document: `onDidDelete` handler compares canonical paths; with a per-folder
  watch the active folder is always in the set, including after a document switch (sync on switch).
- The root folder removed from the set when the active doc is the only dependency: the doc folder only; the old
  behaviour of "any file below the root" (e.g. the conf.py under the root) is not a preview watch concern (own
  watcher), but check `hostEvents.refreshForConfFileEvent` is independent: yes (own `**/conf.py` watcher).
- A symlinked dependency: raw vs canonical name mismatch (see gate above).
- Values derived from the old pattern: `"**/*"` appears in `sessionFactory.ts:161`, `eventFanOut.test.ts:159,184`,
  `lifeReqHarness.ts:182` only (grep over `src` and `test`).
- Windows: path case/separators of the folder key; use `hostPath` helpers and the canonicalised folder as key.

## Questions only the user can answer

1. Keep behaviour (drop "missing include", "changed image", "missing image" from the claimed existing behaviours
   and from evidence), or add those dependencies to the render (widens the CR)? (See above; recommendation: keep.)
2. Accept that a schema-file edit with no text edit is not re-analysed until the next edit (current cache key
   does not include schema file state), or include the registry's validity in the key (cost: a stat per analysis)?
   Recommendation: include a cheap "schema registry generation" if the registry exposes one, else accept and document.

## Evidence plan

Kind: performance / behaviour of the session, no visible change (the properties table and the preview look the
same). Per the project's rules the proof is automated tests, not screenshots; no screenshot (nothing to see).
- Before/after: node tests in `test/session/` (new `frontmatterOnce.test.ts`, `dependencyWatch.test.ts`) that fail on
  `170f3d3d` and pass at head, with a fake `Watcher` (copy of `eventFanOut.test.ts`'s) and a spy on
  `manager.frontmatter.analyze`/`analyzeWithLinks` (as `linkEnrichment.test.ts`), and `mock.method(fs, "realpathSync")`.
  Show them with `git stash`-free means: run the new test files against a checkout of `170f3d3d` is not possible without a
  worktree; instead state the old counts from the same fixture in the PR (2 analyses, 2 resolutions, 1 `**/*` watch).
- Command output to keep as evidence: the failing-then-passing counts of the two new tests, `just check` summary,
  `just requirements-update`, `just requirements-lint`; CI `-f heavy=true` run on the branch (integration,
  acceptance: real VS Code watches).
- Cannot be shown: the real-folder event savings (a checkout or a build) without a real VS Code window; a small
  count of watchers/events in an integration probe could show it (`preview.probe` has `activePathChanges`), optional.
- No GIF/screenshot; the guideline for performance changes asks figures: count analyses/watches/realpath calls
  before and after in the changelog line, and a CHANGELOG line under "Unreleased" naming the PR (the file's current
  entries give the form, e.g. `CHANGELOG.md:5`).
