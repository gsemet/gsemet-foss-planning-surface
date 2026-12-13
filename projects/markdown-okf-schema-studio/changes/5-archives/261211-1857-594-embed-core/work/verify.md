# CR-594 verification

Head: 77370537f7202da73c87371d34980a64e5451fdc

Base (before): 98d3a4e98516d49e1d1e76efc25bf5a228a9eba5. PR 684, draft, base main. 61 files,
+2359 -103, two commits (`b5b250aa refactor`, `77370537 build`). "Head" below means 77370537.
Before and after pairs: `verifier/evidence/before-after.md`.

## Gate and CI

- SHA 77370537. `git rev-parse HEAD` -> `77370537f7202da73c87371d34980a64e5451fdc`;
  `git status --porcelain` -> empty.
- SHA 77370537. Gate log `gates/preflight-77370537.log`: first line `rm -rf out .artifacts`; line 323
  `security-scan: passed for commit 77370537f7202da73c87371d34980a64e5451fdc (blocking findings 0, failures 0)`;
  also `check: check-browser passed`, `check: passed`, `ci-static: passed`, `ci-security: passed`.
  On Windows the visual and real VS Code stages are skipped.
- SHA 77370537. `$CHANTIER handoff CR-594` -> `head 7737053`, note
  `CI green and preflight pass at 7737053`; no long gate in `chantier.yaml`.
- SHA 77370537. `gh pr checks 684`: pass: static, static-windows, security, visual, visual-2,
  visual-3, visual-4, viewer-graph, visual-scope, report, checks; skipped: integration, acceptance,
  perf, stress, pages, gallery, release jobs, toc-loop. Run 48834468199, headSha 77370537, success.

## Specification evidence

### E1: core and session build for a browser; fails before

- SHA 77370537. `just check-browser` -> `Browser bundles built: .artifacts/browser-build/check/`, exit 0.
- SHA 98d3a4e9. `tsc -p scripts/tsconfig.browser.json` -> exit 1, 36 errors (3 `Buffer`, 10
  `process`, 2 `require`, 17 `NodeJS`, `src/core/path/hostPath.ts(6,23) ... 'node:path'`, one
  consequent). Browser bundle of `src/session/previewManager.ts` ->
  `src/core/path/hostPath.ts: Could not resolve "node:path"`.
- SHA 77370537, scratch copy. The check catches a regression: a `process.env.PATH` export added to
  `sharedRenders.ts` -> `check:browser` exit 1 (TS2591 `process`); `export * as probeFs from
  "node:fs"` -> `Could not resolve "node:fs"`.

### E2: path shim equals node:path

- SHA 77370537. `browserPath.test` passes; on 98d3a4e9 its file fails (module missing).
- SHA 77370537. Own fuzz (`scratch/verifier-fuzz-path.js`, `verifier-fuzz-win.js`), 100000 random
  cases per function, posix and win32 (dirname, basename, extname, isAbsolute, parse, join,
  resolve, relative) -> 0 differ.

### E3: base64 equals Buffer; paste and HTML export unchanged

- SHA 77370537. `base64.test` passes; on 98d3a4e9 its file fails. Paste and HTML-export tests are
  unchanged and pass (see guards below).

### E4: browser worker, web globals only

- SHA 77370537. `browserRenderWorker.test` passes: HTML equal to the in-process render for math,
  code block, note, include and table; the host's home folder is refused as a restricted root; an
  abort terminates the worker. On 98d3a4e9 the file fails (module missing).

### E5: real Chromium worker, not skipped

- SHA 77370537. `STUDIO_REQUIRE_CHROMIUM=1`, `renderWorkerInChromium.test` -> 1 pass, 0 skipped
  (`a blob: worker renders the document and an aborted render terminates it`).
- SHA 77370537. CI `visual` job 150157508016: the command lists `renderWorkerInChromium`, that test
  is ticked, `tests 35`, `pass 35`, `fail 0`, `skipped 0` (`scratch/ci-visual.log` l.1744-1896).
- SHA 98d3a4e9. -> `Could not resolve "src/host-memory/browserRenderWorker.ts"`.

### E6: schema preload from late files

- SHA 77370537. `preloadedSchemas.test` and `preloadedSchemaFiles.test` pass; on 98d3a4e9 the four
  clause tests (a changed time, b refresh without mtime, c outside `$ref` refused and not read,
  d `noSchemaFiles`) fail.
- SHA 77370537, mutations of the compiled copy (`scratch/probe.py`): no invalidate on refresh ->
  b fails; outside `$ref` not loaded -> c fails; unchanged check ignoring mtime -> a fails; no
  prepare before analysis -> 3 tests fail.

### E7: broad restricted roots

- SHA 77370537. `resource-policy.memory.test` and `host-vscode/fileFacts.test` pass; on 98d3a4e9
  `the home folder and the case rule of broad roots are those the file system gives` and
  `the VS Code host's files give the home folder and the case rule of the machine` fail. TRUST-002
  tests (`readOnlyRoot.requirements`, `readOnlyImages`) unchanged and pass.

### E8: PlantUML environment and platform

- SHA 77370537. `plantUmlRenderer.test` passes; on 98d3a4e9 `the program is looked up in the
  environment and platform of the machine that runs it` fails.
- Same head tests on 98d3a4e9 in total: `tests 34, pass 22, fail 12`; at head 47 of 47 pass.

### E9: guards

- SHA 77370537. node-services `renderWorker`, `renderPipeline`, both `htmlExport`, `pasteImageWrite`,
  `readOnlyRoot.requirements`, `readOnlyImages`, `visualScope` -> 85 of 85 pass; `git diff
  98d3a4e9..HEAD` changes none of these test files.
- SHA 77370537. `just package` exit 0: `out/bundle/lazy/highlight.js` and `katex.js` exist and
  `extension.js` references both; 263 files, secret scan no finding, content check all allowed.
- SHA 98d3a4e9. Same packaging -> 263 files; names without hashes equal (only mermaid chunk hashes
  differ, from the linked `node_modules`); `scratch/vsix-base.txt` equals the head's names exactly.

### E10: static checks

- SHA 77370537. `just check-boundaries` -> 479 modules passed; `check-limits` -> 1650 files passed;
  `check-exports` -> no unused export in 479 modules; `check-markers` passed; `visualScope.test`
  passes; `just preflight` passed (gate above).
- The spec asked for `unused-exports-allowlist.json` entries: none added, because the check counts
  `test/` and `scripts/` as consumers and an unneeded entry is itself an error. Not a failure.

### VS Code host unchanged

- SHA 77370537. `src/host-vscode/vscodeHost.ts` still passes `schemaFiles: nodeSchemaFiles`,
  `paths: nodeHostPaths`, `processes: createNodeProcessRunner()`, `previewRenderer:
  createWorkerRenderer()` and the Node file system, which only gains the `homeFolder` and
  `caseInsensitivePaths` getters. The Node `renderWorker.ts` is not in the diff. All callers of the
  resource policy pass the whole `host.files`.

### Deviations from the spec

- SHA 77370537. `scripts/tsconfig.browser.json` and `.artifacts/browser-build/` replace the spec's
  paths: with probe files at the spec's places, `vsce ls` lists `tsconfig.browser.json` and
  `out/browser-build/check/probe.js`; it lists nothing under `.artifacts/browser-build/`. The spec
  forbids a `.vscodeignore` change and any VSIX difference, so the deviation is justified.

## PR description

- SHA 77370537. `gh pr view 684` -> head 77370537, draft, base main; title and body equal
  `pr-body.md`. Its mermaid block renders in Chromium (`scratch/verifier-mermaid.js` ->
  `{"nodes":6,"edges":7}`). No image, no STALE mark.
- SHA 77370537. Port table, Changes and Impacts match the diff. `package.json` changes scripts only,
  CI visual jobs pass: no visual change. 263 names: E9. One more `check` step: `justfile` diff and
  `check: check-browser passed`.
- SHA 77370537. Known gaps: schema-folder nesting reproduced (`scratch/verifier-gaps.js`: after the
  outer prepare the outer file reads `{}`, after the nested prepare `readText` throws, after the
  outer prepare again `{}`; after `invalidate` it throws). Chromium only: E5. Real VS Code jobs
  skipped: CI list above.
- SHA 77370537. Boxes: Requirements (requirement file lists, CORE-099 S5, `log.md` entry,
  `requirements-lint` 0 errors, `check-markers`); Changelog (`CHANGELOG.md` not in the diff, no
  `feat` or `fix` commit); Local gates and CI (above); Review (Driver's note `move b068eef..7737053
  (conflict) inspector approved at 7737053`).
- No `issue:` line for this CR (issue 413 belongs to part 4).

Wording: Test plan: "- [ ] New or changed tests (they fail on the previous code)" -> "- [x] New or changed tests (they fail on the previous code, at `7737053`)"

## Description pass (posted body only; evidence not re-run)

- SHA 77370537. `git rev-parse HEAD` and `gh pr view 684` headRefOid -> `77370537f7202da73c87371d34980a64e5451fdc`;
  draft, base main, title `refactor: build the preview engine and session for a browser`.
- SHA 77370537. Posted body against `pr-body.md` (CR removed) -> only the final empty line differs. The
  Wording line above is applied: `- [x] New or changed tests (they fail on the previous code, at `7737053`)`.
- SHA 77370537. GitHub `body_html`: all sections, the table and the task list (6 checked) render; the
  mermaid block is served as a mermaid enrichment (its diagram: previous pass, above). No image, no
  fold, no STALE mark.
- SHA 77370537. `gh pr checks 684`: every run check passes, the others are skipped. Review box:
  Driver's log note `move b068eef..7737053 (conflict) inspector approved at 7737053`.

VERIFIED
