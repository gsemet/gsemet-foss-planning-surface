# CR-697 investigation (base head f9f3f08b)
Smallest change: `test/walks/{bench,trust.test}.ts`; script `test:walks` run by `just ci-visual 3` (job `visual-3`, no ci.yml edit); two scope-list entries and their guard tests; one `test/security/` walk with the helpers of `builtPackage.test.ts` shared; a real VSIX install with three walks in the vsix window; marker repairs and docs. Nothing under `src/`.
Questions for the user: open: none
Risks (section "Risks"):
- R1 The save key is a VS Code key binding, not the page
- R2 The bench must copy the wiring of `activation.ts`
- R3 The memory host ports do not map Windows paths
- R4 `npm ci` in a copy can reach the checkout, and weighs on `static`
- R5 TRUST-007 in the window: activation order, workers, webview requests
- R6 The installed VSIX window
- R7 Time limits
- R8 Guards that fail if one place is missed

## Wiring of `test:walks` (the correction of 02-answers.md)
| File | Change |
| --- | --- |
| `package.json` | `"test:walks": "node scripts/node-test.mjs walks \"out/test/walks/*.test.js\""`. `test:breakout` unchanged. No compile or bundle prefix (as `test:security`): in part 3, `test:visual` has just run `compile` and `bundle`. Alone: `npm run compile && npm run bundle` first. `bundle:web-host` is not needed. |
| `justfile` `ci-visual` (about l.617-659) | Parts 2, 3, 4 are one `for` loop: add, for part 3 or no part, after its `test:visual`, `STUDIO_REQUIRE_CHROMIUM=1 {{ npm }} run test:walks \|\| failed=1`. Update the recipe comment. |
| `.github/workflows/ci.yml` | None: `visual-3` (l.394-447) already runs `just ci-visual 3` after `just dev-ci visual` (Chromium) and uploads `out/reports/` (report in `out/reports/walks/`). |
| `scripts/visual-scope-paths.txt` | Add `test/walks/` and `test/integration/fixtures/acceptance/`. Its header says `test/integration/` is left out on purpose: reword. `equality-scope-paths.txt` unchanged. |
| `test/build/test_workflows.py` | `PART_3_CALLS` gains `"npm run test:walks chromium=1"` (the `_ci_visual` tests and the `starts` count follow it); assert the script holds `out/test/walks/*.test.js`. |
| `test/build/visualScope.test.ts` | `breakoutTests()` matches `out/....js` names: a glob matches nothing, silently. Add a function that lists `test/walks/*.test.ts` from disk into `entries`; add `test/walks/` to the reached folders; record the fixtures read without import in `READ_WITHOUT_IMPORT`. |

No change needed (grep of the test folder): `test_visual_scope.py`, `test_visual_parts.py`, `test_equality_job.py`; `test:unit` does not glob `walks`; `tsconfig.json` already compiles `test/**`. Later CRs add `test/walks/<scope>.test.ts` only, plus fixtures under the acceptance folder.

## Files and entry points
### Bench (`test/walks/bench.ts`)
- Manager: `new PreviewManager(host, groups)`, then `createSession(panel, document, folderOf(path))` and `requestDocument(preview, document)`, as `openPreview` does (`src/host-vscode/activation.ts` l.371-453).
- Closest models: `src/host-web/webStudio.ts` (`createWebStudioParts`: full wiring, `choices.load`, `initialMode`), `src/host-web/webHost.ts` (a whole `HostServices` literal), `test/session/trustReq.roots.requirements.test.ts` (session on memory and node ports, roots per trust).
- Panel port: `src/host-api/previewPanel.ts`; `assets` = `AssetResolver` (`cspSource` = the server origin, `resourceUri`, `bundleUri` over `out/bundle`); `bundleRoot` set, and served from disk; workspace files served from the memory file system, only under the last `setResourceRoots`.
- Trust: `restrictedReads = !folder || !workspace.trusted` (`sessionFactory.ts` l.76). `ui.writeClipboard` receives TRUST-004 S1 (`session/features/hostRequests.ts` l.169).
- Chromium: `launch(t)` of `test/page/chromiumPage.ts` already does skip or fail with `STUDIO_REQUIRE_CHROMIUM=1`. Its pages are `file:`; `test/host-web/hostServer.ts` shows the loopback server.
- Document: `createMemoryDocumentStore({ write })`: `save` calls `write`, which the bench points at the memory file system.
- "Refresh preview": `src/core/preview/previewToolbar.ts` l.3.

### Package test (`test/security/`)
- `builtPackage.test.ts` holds `LOADED_BUNDLES`, `assertPinnedInstall`, `assertExactEngine` (and `assertExactExcalidraw`), all bound to `repositoryRoot`. Move them to a non-test module with a root parameter (importing a `.test` file re-runs its tests). Existing tests and `TRUST-021#S1` stay.
- TRUST-006 S1 (both markers) and TRUST-005 S2 (`@tests_req` only) go in one new file, in that order: files run in parallel, and S2 reads S1's VSIX (`<copy>/out/reports/package/markdown-okf-schema-studio.vsix`). `check-markers` allows `@accepts_req` in `test/security/` for TRUST-006, not for TRUST-005.

### VSIX window
- `test/integration/acceptanceRunner.ts` `launchVsix` (replace unpack by install); `spawnedWindow.ts`: add a hook run after `createRunDirectories` and before spawn that returns extra env (the installed folder name is known only then).
- CLI: `resolveCliArgsFromVSCodeExecutablePath` / `resolveCliPathFromVSCodeExecutablePath` of `@vscode/test-electron`.
- New fixture: empty development extension. `acceptance/trust-security.vsix.acceptance.ts`: replace the header that says "no acceptance marker". Extension and update checks are already off (`test/shared/testProfile.ts`).
- New TRUST-007 document (code, maths, Mermaid, PlantUML) in `test/integration/fixtures/acceptance/trust-security/`, shared by both walks.

### Documents
`docs/how-we-test.md` (l.41, 57, 158-181, 236-239, 331; `test/site/howWeTest.test.ts` fails until `test/walks` is named); `CONTRIBUTING.md` l.546-616 (what part 3 runs, `out/reports/walks/`); `.agents/guidelines/ci.guidelines.md` (l.33, 37, 104); `requirements/guidelines/project.guidelines.md`; `.agents/glossary/common.md`; `SwRS-MDOKFSTUDIO-DELIV-035` S1; `just requirements-update` and `requirements/tiers/log.md`.

## Risks
### R1 The save key is a VS Code key binding, not the page
In VS Code, Cmd/Ctrl+S is `contributes.keybindings` in `package.json` -> command `saveDocument` -> `manager.runSaveCommand()` (`activation.ts` l.173). The page posts nothing (`previewKeyDown` is for embedded pages only), so on the bench the key alone does nothing and TRUST-001 S1 cannot end in a saved file. Smallest answer within the spec: the bench stands for the workbench. It hears the real key press in the page, checks it against the `package.json` binding and runs what the command runs (`runSaveCommand`, which needs `panel.active`). This lives in the bench, never in a walk; say so in "Benches". The binding itself is proven by the restricted acceptance walk.

### R2 The bench must copy the wiring of `activation.ts`
The manager subscribes to nothing. The bench must connect `documents.onDidChange` -> `manager.events.onDocumentChanged` (else TRUST-004 S2 never patches), plus `onDocumentSaved` and `onDocumentWillSave` (l.180-200). A break in `activation.ts` cannot fail a bench walk, so the C4 breaks must be in `session/`, `core/` or `page/`.

### R3 The memory host ports do not map Windows paths
`createMemoryHostPorts` normalises POSIX only, while the session calls `path.resolve` (`C:\...` on Windows): `sourceExists` answers false and the preview is "missing-source". The spec names the mapping of `createPlatformMemoryFileSystem` alone; the bench must also wrap `paths` and the queue's `canonicalize` (in the bench, not in `src/`). C3 asks a Windows run.

### R4 `npm ci` in a copy can reach the checkout, and weighs on `static`
- A test run by `npm run test:security` inherits `npm_config_*`, `npm_package_*`, `INIT_CWD`: strip them, or the child `npm` may act on the checkout. On Windows, spawn npm through `process.env.npm_execpath` with `node`.
- Python steps of `package-extension.mjs`: set `UV_PROJECT_ENVIRONMENT` to the checkout's `.venv`; they are called with `uv run --no-sync`.
- `security` is part of `just check` and of `static` / `static-windows`, in parallel with `unit` or other steps: every local `just check` gets an install and a package.
- CI checkouts use `lfs: true` and `git lfs pull`, so `images/logo.png` is a real PNG there.

### R5 TRUST-007 in the window: activation order, workers, webview requests
- The Studio activates on `onLanguage:markdown`: the TRUST-007 step must run first in the vsix file, before TRUST-005 opens `installed.md`.
- Workers have their own `net`: the recorder has to wrap `worker_threads.Worker` before the bundle loads.
- Webview resources go through VS Code's service worker; a Playwright request listener on the workbench may see nothing. An empty list must not pass: assert that the document's known resources were seen. Not run; only a real window shows it.
- The file may not import `support.ts` or `extensionApi.ts`: it needs its own CDP connection (`STUDIO_CDP_PORT` is in the window's env).

### R6 The installed VSIX window
Not run. The CLI is `code.cmd` on Windows (needs a shell), and needs the launch's own `--extensions-dir` and `--user-data-dir`. The installed folder is `<publisher>.<name>-<version>` in lower case: read it from the folder. The marketplace holds the same id: the walk must assert that the picture's address is in the installed folder. A VSIX that will not install offline, or does not appear in the view, is a stop named by the spec.

### R7 Time limits (values derived from the old ones)
- `visual-3`: 274 s on the base's last PR run (run 51949917311) of 720 s; stop line at three quarters, 540 s. All 12 later CRs spend the same margin.
- `static` 161 s of 480 s (line 360 s); `static-windows` 338 s of 660 s (line 495 s), the tightest for R4.
- `acceptance (trust-security)` 120 s job, 81 s test step (run 51943424373), limits 5 and 3 min (lines 225 s and 135 s): likely to need the reset the spec plans. Then update the limits, the `ci.yml` comment above them (run id and figures) and keep `test_workflows.py`'s bounds (step < job <= 30, step <= 20).

### R8 Guards that fail if one place is missed
`howWeTest` (new test folder), `visualScope.test.ts` and `test_workflows.py` (above), `check-limits` (1500 lines per test file: `trust.test.ts` plus bench are far below), `check-markers` (`#S<n>` required on each StRS marker).

## Questions for the user
open: none. R1 and R3 are the plan's to decide.

## Evidence plan
Kind of change: tests, test infrastructure, requirements and docs; no product change (`git diff` holds no `src/`). The pull request's Impacts says "No visual change" with that reason; the two images below are proof, not UI before/after.

| What | Before | After | Technique |
| --- | --- | --- | --- |
| Counts (C1) | run here at f9f3f08b: 184 paths, 177 without Tested by, 150 without Accepted by; trust 9 paths, 9 and 4 | 168 and 146; trust 0 and 0 | one script over StRS `scenarios:` and markers |
| Site (C2) | one trust page without files | every path of the 7 pages lists both | `just requirements-chunks` and the site step |
| Walks (C3, C5, C8) | none | list and time of each, none skipped | `STUDIO_REQUIRE_CHROMIUM=1 npm run test:walks` on Windows; log of `visual-3` |
| Walks can fail (C4) | - | break, failed assertion, per walk | temporary breaks, never committed |
| Package (C9, C16) | - | Node version, `npm ci`, VSIX, name, icon, size; fails on a broken copy; `git status` unchanged | logs of `static`, `static-windows` |
| VSIX window (C6, C7) | unpacked VSIX | installed folder, walk names, time; Extensions view image | heavy run on the branch (`-f heavy=true`); crop to the view, no user name or home folder |
| Scope and gates (C12-C15) | - | markers corrected, `just check`, CI, job times | diff and run pages |

Cannot be shown: the walks on Windows CI and the VSIX window on a Windows pull request (not run); the `activation.ts` wiring by bench walks (R2); the window results before a heavy run.
