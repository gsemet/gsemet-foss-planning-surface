# CR-606 investigation (round 0, head f117d09f, base CR-604 branch)

Nothing of the 5 points is fully closed at this head; point 3 is partly done by the rework.

## Per point

### 1. SEC-08 (pattern)
- `src/core/frontmatter/schemaValidator.ts`: shared Ajv, no bound. Patterns run in one call
  `validate(frontmatter)` at `okfFrontmatter.ts:632` (`getCachedValidator`), allErrors; errors are mapped by
  `instancePath` to field issues (lines 634-648), all `severity: "error"`. Other Ajv users:
  `validateWithCachedValidator` in `frontmatterValidate.ts:186` (`if` branches) and
  `getCachedBranchValidator` in `fileLinkAnnotations.ts:13` (also reads `patternProperties`, line 164).
- `analyzeFrontmatter` is synchronous; a worker thread would make it async through every caller and core must
  also build for the browser (`just check-browser`, embed): too big. `node:vm` timeout is Node only: no.
- Smallest change (no dependency): Ajv option `code: { regExp }` in the `Draft202012Validator` constructor
  (Ajv 8.20 supports it). The factory receives each `pattern`/`patternProperties` key; a static check
  (nested or ambiguous quantifiers: a quantified group containing a quantifier or an alternation with
  overlapping branches, backreferences; plus a length cap on the pattern) returns a stub object
  (`test: () => true`) and records the pattern in a per-compile list. After `validate`, `okfFrontmatter.ts`
  adds a `severity: "warning"` issue "Pattern `<p>` was not checked" on the fields whose property schema holds
  that pattern (walk the property schema, as done for the other keywords), the rest still validates.
  The compile is cached per schema object (WeakMap), so the list must be kept with the cached validator.
- Honest limit: a static check is a heuristic, it cannot prove every pattern safe (for example `(a|aa)+$`
  must be in the refused set; the coder lists the shapes it refuses). State the bound as "no pattern with a
  nested/ambiguous quantifier runs; every other pattern is linear or polynomial" in the PR. Add a second,
  cheap belt: a run-length cap (a string value over N chars, for example 64 KiB, is not matched against a
  pattern: unchecked warning). Decide the bound in the PR; evidence 1 then asserts the elapsed time is small
  (it is constant, not "bound plus margin").
- SwRS: `SwRS-MDOKFSTUDIO-FMSCHEMA-084` (exists, `swrs/frontmatter-schema/`) + `okfreq new` for the pattern
  bound (scope FMSCHEMA).

### 2. SEC-09 (linked file cap)
- `src/core/frontmatter/fileLinks.ts:53` reads whole via `LinkFiles.readFile` (`linkFiles.ts`, 5 methods).
- Smallest change: add an optional `maxBytes` to a new `LinkFiles.readFilePrefix(path, maxBytes)` (or a second
  optional param of `readFile`, simpler: every implementer already compiles; but then a fake that ignores it
  silently passes, so prefer a separate required method so fakes must answer).
- Implementers of the host `FileSystem` (src/core/files/fileSystem.ts) that satisfy `LinkFiles`
  structurally: `src/node-services/nodeFileSystem.ts:58` (use `fs.open` + `read` of `maxBytes`),
  `src/host-vscode/vscodeHost.ts:79` (`workspace.fs.readFile` has no range: it reads whole; use the node
  file system it already wraps at line 106 when the path is a local file, else read and slice; say so),
  `src/host-memory/memoryFileSystem.ts:130` (slice), `src/host-web/webFiles.ts:190` (slice). If the new method
  is added to `FileSystem` (host-api re-exports it) all four must follow; test fakes with `readDirectory:`:
  `test/core/frontmatter/linkFiles.memory.test.ts` (has a counting spy at line 174, reuse it),
  `test/host/fakeVscode.ts`, `test/host-memory/preloadedSchemas.test.ts`,
  `test/session/paletteReq.requirements.test.ts`, `test/shared/memoryHostPaths.ts`.
- Cut at a byte cap may split a UTF-8 char: decode with the default (non fatal) decoder; the frontmatter end
  is detected with `matchFrontmatterBlock`; "unavailable with the reason naming the cap" needs a return shape
  change: `linkedFileDetails` returns `{}` on error today, so a new field (a reason string) on
  `Pick<FrontmatterLinkResult, ...>` and the tooltip/preview rendering of unavailable fields must be found
  (grep `tooltipFields` consumers).
- Also reads whole today and is NOT in the spec: `src/session/features/links.ts:184`
  (`host.files.readFile(navigation.path)` for the marker line on click). Ask the Coder to cap it with the same
  method (same SEC-09 intent), else say in the PR why it stays.
- Other whole readers (`preloadedSchemaFiles.ts:76`, comments, bibScan) are out of scope.
- SwRS: `FMSCHEMA-067` (exists).

### 3. SEC-06 (CSP, allowExternalScripts)
- CSP: `src/core/security/csp.ts:41` `createContentSecurityPolicy` still has `${cspSource}` in script-src.
  Tests that pin the old string and must change: `test/security/html-policy.test.ts:280`,
  `test/session/diagReq.chart.requirements.test.ts:55`, `test/session/previewRuntimeFile.test.ts:96`.
  Other tests only match `script-src [^;]*'nonce-` (unaffected).
- Mermaid under nonce-only: the bundle is an ES module with splitting (`scripts/page-bundle.mjs:102`,
  `chunkNames mermaid-chunks/...`, `mermaidPreview.ts:90` `import("mermaid")`), loaded by
  `<script type="module" nonce src>` (`webviewScripts.ts:33`). A dynamic `import()` of a chunk has no nonce:
  with no host source the chunk is blocked unless `'strict-dynamic'` is present (strict-dynamic lets a
  nonced script's imports load; it also makes browsers ignore host sources, so it is safe to add). So expect
  `script-src 'nonce-X' 'strict-dynamic'`, which the Coder proves by running the Mermaid page test first
  without it (expect a `script-src` violation on a chunk) then with it. Proof harness exists:
  `test/page/chartPage.ts` (runtime `"mermaid"`, `cspSource: "file:"`, Chromium, collects violations) used by
  `test/page/chartCsp.test.ts`, `mermaidCompact`, `mermaidLabelFit`, `mermaidTextLimit`: those already run
  the page's real CSP; add a case with a code-split type (for example sequence, gantt) checked as drawn and
  `violations` empty. Other engines (vega, drawio, excalidraw, plantuml) are classic scripts with a nonce.
- `allowExternalScripts`, state at head: the sanitizer ignores it (`html-sanitizer.ts:45-46`); the parameter
  is still the 9th positional of `buildPreviewWebviewHtml` (`src/session/webview.ts:222`, default `true`),
  passed at `webview.ts:300`. grep for the name finds only: `html-sanitizer.ts:46`, `webview.ts:222,300`,
  `test/security/html-policy.test.ts:95`, `test/visual/renderFixtures.ts:164`. The rework already removed
  the named callers, but the PRODUCTION callers still pass it POSITIONALLY: `rendering.ts:283`
  (`!preview.restrictedReads`) and `baselineDiff.ts:61` (`false`). Positional test callers (the 9th arg
  `true`, followed by `[], "builtin"`) to edit: `test/page/coreReq.direction.requirements.test.ts:45`,
  `standaloneFrameHarness.ts:111`, `svgBreakout.test.ts:49`,
  `test/security/trustReq.pageBuild.requirements.test.ts:173,212,218,280`,
  `test/session/diagReq.chart.requirements.test.ts:27`, `drawioScript.test.ts:40,97`,
  `excalidrawScript.test.ts:40`, `standalonePage.test.ts:72`, `standaloneTheme.test.ts:42`; the multi-line
  calls (38 call sites in total, `grep -rn "buildPreviewWebviewHtml(" src test`) need a manual look:
  alignedFloat, contentPatch (2), alignedFloatLayout, chartPage:241, chromiumPage:57, codeBlockBreakout,
  codeBlockRightMargin, commentRestyle:95, tableBreakout:232, previewProbe:96, trustReq.requirements 368/391,
  diagramFileLink:29, diagramScripts:39, diagReq.webview:28, previewRuntimeFile:42, readOnlyFirstLoad:39,
  readOnlyImages:72. Cheap safety: removing the parameter makes `tsc` flag every call whose 9th arg is a
  boolean (a boolean where `PlantUmlDiagramRender[]` is expected), so `just check` finds the misses.
  `test/visual/renderFixtures.ts:164` and `html-policy.test.ts:95` pass the option to the sanitizer
  (`rewriteSphinxHtml` options): drop it, keep the `blocked-script` assertion.
- The standalone CSP (`createStandaloneContentSecurityPolicy`) is untouched. CR-595 is the base chain: check
  `git log` that its CSP lines are not touched by this edit.
- SwRS: `TRUST-012` (exists, `swrs/trust-security/`).

### 4. SEC-10 (edit message caps)
- `src/core/protocol/pageToHost.ts:262-263` (`previewEditSave`), `isEditRequest` line ~236 (`fieldName`),
  `afterField` ≤1024 at ~224. Add constants (for example in `src/core/protocol/limits` or beside
  `MAX_COPY_TEXT_TRANSPORT_LENGTH`, find it with grep) `MAX_EDIT_TEXT_LENGTH = 1 MiB` (characters, as the
  validator counts `.length`, not bytes: say so; 1 MiB of characters is up to 3 MiB UTF-8) and
  `MAX_FIELD_NAME_LENGTH = 1024`; use them for `afterField` too.
- Post sites in the page to guard: `src/page/features/blockEditor.ts:460` (`previewEditSave`),
  `frontmatterEditor.ts:91,268` and `frontmatterValueEditor.ts:234` (`previewFrontmatterSave`; its
  `fieldValue` has NO bound in the validator and the spec does not ask for one: leave, mention), and
  two moves that also send `previewEditSave` with whole-block text: `listItemMove.ts:188`,
  `tableRowMove.ts:280` (not editors: over the bound the host refuses silently; the Coder says what they do,
  probably nothing to change, and notes it). Also `detachedSave*.ts` (a detached save replays a message:
  check it cannot loop on a refused message).
- Where an editor "stays open" with the message: find the existing error/notice element of the block editor
  (grep "error\|notice" in `blockEditor.ts`); a new SwRS for the message if BLOCK-259/FMEDIT-016 do not
  say it (both exist).
- SwRS: `BLOCK-259`, `FMEDIT-016` (exist) + a new one (scope BLOCK, `okfreq new`).

### 5. SEC-11 (relative tooltips)
- `src/session/features/links.ts:214-230` `handleDiscovery` sends `...navigation` (absolute `path`) and the
  reason `File not found: ${decodePath(resourcePathPart(request)) ?? request}` (this one is the request, not
  an absolute path, check: it may already be relative; the absolute one is `navigation.path`).
  Page: `linkNavigation.ts:207` `applyTargets` uses `target.path ?? target.reason ?? target.request`.
- `workspaceRelativePath` in `fileLinks.ts:334` is module-private: export it (or move to a small shared core
  helper) and call it in `handleDiscovery` with `navigationRoots` (see `resolve` in links.ts around 150-200)
  and the document path as fallback. Send a relative `path` for the hint but keep the resolved target
  for navigation: `previewLinkTargets` `path` is only used as the hint (check `pageToHost`/`hostToPage`
  `previewLinkTargets` shape and whether the page also uses `path` for opening: grep `target.path`).
  Blocked outcomes carrying an absolute path in `reason` (for example "outside the workspace: <abs>") must be
  grepped in `core/preview` navigation (`resolvePreviewNavigation`).
- SwRS: `TOOLBAR-085`, `TOOLBAR-079` (exist).

## Across
- Each changed SwRS gets its `@implements_req` markers kept; `just requirements-update` and a log entry in
  `requirements/tiers/log.md`; CHANGELOG line under Unreleased; no writing skill change; no dependency.
- Files that cap size: `just check` has a file-size and unused-export check; `workspaceRelativePath` export and
  new constants must be used.

## Risks
- Search for old values: `script-src ${cspSource}` strings in the 3 tests above; the constant 1024 (afterField)
  duplicated if not replaced; `allowExternalScripts` default `true` removed changes nothing (sanitizer ignores).
- `'strict-dynamic'` also affects `test/host-web/webPanel.test.ts:123/137` only if it exercises the VS Code CSP
  (it asserts the standalone one: unaffected).
- A static pattern check can wrongly refuse a legitimate pattern: it then shows "not checked" (a warning), no
  data lost.
- `readFilePrefix` on VS Code virtual file systems reads whole (no range): the cap then bounds the decode and
  extraction, not the read; state it.

## Questions only the user can answer
- Accept a static pattern refusal as the bound for SEC-08 (heuristic, not a proof), or require a true time
  limit (a worker, a larger change)? Spec leaves the choice to the coder; recommend static plus value cap.
- Cap `links.ts:184` (marker read on click) too? Recommend yes, same method.

## Evidence plan
- Kind: security hardening, mostly invisible. Before/after = tests that fail on the base and pass at the head
  (evidence 1 to 5 of the spec, run with `node --test`/the repo's test command, output kept in the PR).
- Visual: one screenshot (project screenshot guideline, via the Chromium page harness `test/page`) of the
  "edit too big to save" message in the block editor; one of a pattern field shown with the warning
  "not checked"; a link tooltip with a relative path. A Mermaid sequence diagram drawn under the new CSP
  (page test, violations list empty) is the proof for point 3.
- Cannot be shown: a real VS Code window's CSP on a code-split Mermaid chunk (CI heavy job
  `gh workflow run ci.yml --ref <branch> -f heavy=true`), and the time of a ReDoS on the base is measured by
  the Coder in the test comment.
