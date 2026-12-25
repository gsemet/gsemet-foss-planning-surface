# Use case walks: the trust area, Tested by and Accepted by

## Goal

On the published requirements site, every path of the seven trust use cases shows a test under "Tested by" and a test under "Accepted by". Today the 9 paths have no "Tested by", and 4 have no "Accepted by".

This change goes first of 13, one per product scope. It also builds what the other 12 share: **a walk bench**, a test page in Chromium driven by the Studio's real host logic, over files in memory.

The product does not change: nothing under `src/` is edited.

## Words

- **Path**: one declared way through a use case, `S1`, `S2`..., in the `scenarios:` of a StRS.
- **Walk**: a test that goes through every step of a path, in order, and checks its final result.
- **Tested by**: a walk marked `@tests_req <StRS-ID>#S<n>`, outside `test/integration/`.
- **Accepted by**: a walk marked `@accepts_req <StRS-ID>#S<n>`, in real VS Code, or on the product itself for the few use cases whose product is not the editor.

## Decisions

All are the owner's, from the grill of the parent item and of this change.

| Decision | What it means here |
| --- | --- |
| Every declared path, both columns | The 9 paths of the 7 trust use cases each get a "Tested by" and an "Accepted by". |
| A use case that cannot be tested takes a waiver | None is planned. The owner agrees to each one, one by one; being slow or expensive is no reason. |
| One change per product scope (strs-acceptance-Q1) | Only the `trust` scope is walked here. |
| "Tested by" comes from the real host logic in memory (Q2) | The walk bench, section 1. |
| Existing partial tests first, SwRS markers kept (Q3) | Sections 2 and 3 say which tests are completed; new tests fill the gaps only. |
| CI unchanged (Q4) | Acceptance and integration run on pushes to `main` and on demand. |
| Strict marker rule unchanged (2026-11-26) | A walk makes every step through the product, with the single exception below. |
| The waiver shows at the final switch only (walks-trust-Q1) | Nothing about the waiver is built here, not even temporarily: it belongs to the last change of the series. |
| One test may carry both markers when the product is the built VSIX (walks-trust-Q2) | TRUST-006 S1: one real install and package gives both columns. |
| TRUST-005 S2 is "Tested by" a test that reads the packaged VSIX (walks-trust-Q3) | An exception to the strict marker rule, limited to this path. The acceptance test walks the real view. |

## State at `c1884361`

| Path (`StRS-MDOKFSTUDIO-...`) | Tested by | Accepted by |
| --- | --- | --- |
| TRUST-001 S1, edit in an untrusted workspace | to write | `trust-security.restricted.acceptance.ts` |
| TRUST-002 S1, load a local image | to write | `trust-security.acceptance.ts` |
| TRUST-003 S1, preview a document with scripts and unsafe HTML | to write | `trust-security.acceptance.ts` |
| TRUST-004 S1, the page asks the host to act | to write | `trust-security.acceptance.ts` |
| TRUST-004 S2, the host answers the page | to write | `trust-security.acceptance.ts` |
| TRUST-005 S1, read a text of the preview | to write | to write |
| TRUST-005 S2, find the Studio in the Extensions view | to write | to write |
| TRUST-006 S1, install and package from pinned dependencies | to write | to write |
| TRUST-007 S1, read a document with no network call | to write | to write |

The acceptance files are under `test/integration/acceptance/`. The 111 scenarios of the 25 trust SwRS each have a test marker already.

## What changes

### 1. The walk bench: `test/walks/`

A new folder, with `test/walks/bench.ts` (shared) and one test file per product scope. This change adds `test/walks/trust.test.ts`.

**What is real.** `PreviewManager` and its session (`src/session/`), the render, the sanitizer, the page builder, the content security policy, and the built page (`out/bundle/`) running in Chromium.

**What is in memory.** Only the ports of `src/host-api/`, built from `src/host-memory/` (`createMemoryDocumentStore`, `createMemoryHostPorts`) and `createPlatformMemoryFileSystem` of `test/shared/memoryHostPaths.ts`, which maps Windows paths. The bench declares the capabilities of VS Code (undo, save, trust), not those of the web host.

The embedded web Studio is the model, but its host cannot be reused: `createWebHost` always answers `trusted: true`, has no save, and shows another kind of page (a sandboxed frame with inline scripts).

**What the bench offers a walk:**

- the files of the workspace, its folders, and whether it is trusted;
- the opened document, with the page shown and ready;
- the Playwright page, for real clicks and key presses;
- what reached the edge of the host: files written, clipboard, notices, links opened.

**How the page and the host are joined.** The bench gives the session a `PreviewPanel` over a Chromium page:

- the page is served from `http://127.0.0.1`, with the policy the builder wrote;
- a local file is served only when it lies in a folder the session allowed with `setResourceRoots`, and refused otherwise, as VS Code does;
- `acquireVsCodeApi` hands the page's messages to `onDidReceiveMessage`, and `postMessage` reaches the page as a window message.

**Rule for every walk on the bench.** It acts only as the user does: opening a document, a click, a key, an edit of the document. It never posts a page message itself, calls a controller or fakes an answer of the host. This is the strict marker rule, unchanged.

**Wiring.**

- `package.json`: `test:breakout` gets the pattern `"out/test/walks/*.test.js"`. The next 12 changes then add files without editing that list. The walks run in the existing job `visual` (`just ci-visual 1`), where Chromium is required. No CI job is added.
- `scripts/visual-scope-paths.txt`: add `test/walks/` and `test/integration/fixtures/acceptance/`, so that a pull request that changes only a walk or its fixture runs the job.
- `test/build/test_workflows.py` (the exact list of `test:breakout`) and `test/build/visualScope.test.ts` (`breakoutTests()`, which reads file names only) learn the pattern.
- As with the other Chromium tests, a walk is skipped with a message when no Chromium starts, and fails with `STUDIO_REQUIRE_CHROMIUM=1`.

### 2. The "Tested by" walks

No existing simulated test joins the host and the page, so none can be completed into a walk in place. The SwRS tests stay with their markers. A test is merged into a walk only when the walk makes the same assertions; its markers move with it.

Each walk reuses the fixture of its acceptance test where there is one (`test/integration/fixtures/acceptance/trust-security/`).

| Path | The walk, in `test/walks/trust.test.ts` unless said otherwise |
| --- | --- |
| TRUST-001 S1 | Untrusted workspace. The preview opens with restricted reads and an enabled edit button. Turn edit mode on, click the paragraph, type, press the save key. The document and the file in memory hold the new text. |
| TRUST-002 S1 | A document refers to `diagram.svg` beside it. The page holds an address of that file, the file lies in an allowed folder, and the image is decoded (width above 0). |
| TRUST-003 S1 | `hostile.md`. The page has no script of the document, no active element, no `on*` attribute, and carries the deny-by-default policy. The document's sentence is shown, `hostileRan` is undefined, and Chromium sent no request outside the bench. |
| TRUST-004 S1 | Click the Copy button of a code block. The clipboard of the host holds the code and the button says "Copied". |
| TRUST-004 S2 | Edit the document. The page shows the new paragraph through a content patch: a mark set on the window before the edit is still there, and the page carries the identity of the new render. |
| TRUST-005 S1 | Open a document and read the Studio's own texts in the page: visible text, `title`, `aria-label`, `data-tooltip` and `placeholder` outside the document's content. None names Sphinx, and at least one speaks of the preview ("Refresh preview"). |
| TRUST-007 S1 | Open a document with a code block, maths, a Mermaid and a PlantUML diagram. Neither the host process nor the page opens a connection, except the bench's own. |
| TRUST-005 S2 | In `test/security/`: read the VSIX that the TRUST-006 test writes, as the Extensions view does. Its manifest declares the product name and the icon `images/logo.png`, and that icon is in the package as a 256 by 256 PNG (walks-trust-Q3). |
| TRUST-006 S1 | In `test/security/`: the same test as its acceptance, with both markers (walks-trust-Q2). |

The TRUST-007 walk also shows that its recorder works: a connection the test opens on purpose is recorded.

### 3. The missing acceptances

#### TRUST-005 S1 and S2, TRUST-007 S1: a window with the VSIX really installed

Today the `vsix` window runs the VSIX unpacked, as an extension under development (`launchVsix` in `test/integration/acceptanceRunner.ts`). It becomes a real install:

- the runner installs the packaged VSIX with VS Code's own `--install-extension`, in the fresh extensions folder of the launch;
- VS Code needs a development extension to run tests, so the launch gives it a small empty one, a new fixture;
- `STUDIO_ACCEPTANCE_EXTENSION` names the installed folder, and the existing check that the window runs that folder, not the repository, stays.

`runSpawnedWindow` (`test/integration/spawnedWindow.ts`) creates the extensions folder itself: it gets a way to install before the window starts. `scripts/unpack_vsix.py` stays, since `scripts/gitleaks_scan.py` uses it.

The two checks of `trust-security.vsix.acceptance.ts`, which accept no path today, are completed into walks. They keep their present assertions:

- **TRUST-005 S1** (from `showsTextsThatSpeakOfThePreview`): the walk also reads the Studio's own texts in the preview page, through the window's debugging port, with the same rule as on the bench.
- **TRUST-005 S2** (from `showsItsOwnIcon`): the walk opens the Extensions view on the installed extensions. The entry of the Studio is there under its product name, and its picture is the `images/logo.png` of the installed folder, decoded at 256 by 256.
- **TRUST-007 S1** (new): before the Studio is active, the test starts recording the connections of the extension host and of the worker threads it starts. It then opens the document of the bench walk. The Studio opens no connection, and the page requests nothing but VS Code's local resource addresses (`*.vscode-resource.vscode-cdn.net`, which VS Code serves from the disk). A connection of VS Code or of another extension is told apart by its origin and is not a failure. The recorder is shown to work here too, in the main thread and in a worker.

The file still never loads the repository's extension bundle, so it imports neither `extensionApi.ts` nor `support.ts`.

#### TRUST-006 S1: a real install and package

One test in `test/security/` walks the path on the product itself. It carries both `@tests_req` and `@accepts_req` for this path (walks-trust-Q2):

1. copy the files git tracks, as they are in the checkout, to a temporary folder;
2. run `npm ci` there on the pinned Node.js 24, preferring npm's cache;
3. run the project's own package command, `npm run package`, there;
4. open the VSIX it wrote. It holds every file of `LOADED_BUNDLES` and the licences, no source map and nothing else of `out/`.

It also checks what `assertPinnedInstall` and `assertExactEngine` check, on the fresh install. These helpers and `LOADED_BUNDLES` are in `test/security/builtPackage.test.ts` and are shared, not copied. The tests of that file stay, with their markers.

The Python checks of the package step run with `uv run --no-sync`: the test points them at the checkout's environment, as the copy has none. Nothing is written to the checkout.

### 4. Marker repairs

The 111 trust scenarios have a marker, but the scopes were renumbered on 2026-12-16. The coder reads each `@tests_req` of the 25 trust SwRS against its test. A marker that names the wrong scenario is moved to the right one, and a scenario left without a test gets one. The pull request lists the corrections, or says there were none.

### 5. Requirements and documentation

- `requirements/guidelines/project.guidelines.md`, "Benches": the walk bench, its rule and where a scope's walks go; one test may carry both markers when the product is the built VSIX; the exception for TRUST-005 S2, limited to that path.
- `docs/how-we-test.md`: name `test/walks`, the installed VSIX window, what `trust-security` now accepts, and which StRS paths the security tests carry. The paragraph saying that the VSIX checks accept no path goes away. `test/site/howWeTest.test.ts` checks the folder name.
- `.agents/glossary/common.md`: add "Walk bench"; update "Bench" and "Simulated VS Code host", which speak of a mock host only.
- `SwRS-MDOKFSTUDIO-DELIV-035`: S1 says that the VSIX window installs the package. Its row on unpacking stays true for the script.
- `just requirements-update`, its generated files, and a dated entry in `requirements/tiers/log.md`.

The text of the seven trust StRS does not change. TRUST-007 is approved, so a change to its wording would need the owner.

## CI

The triggers do not change: acceptance runs on a push to `main` and on demand, the walks in `visual`, the package test in `static` and `static-windows` with the rest of `just security`.

- **`acceptance (trust-security)`** has a 3-minute test step in a 5-minute job, set from a measured 77 s. Three walks and an install are added. After the first heavy run, both limits are set again by the existing rule: about twice the measured healthy time, never above 20 and 30 minutes, and never raised to make a red run pass.
- **What the runner lacks** compared with a developer's machine: an installed VS Code (it is downloaded), a real display (Xvfb stands in) and a warm npm cache when the lock file has just changed.
- **What only CI can prove**: the install by `--install-extension` and the Extensions view on Linux under Xvfb, and the time the new tests add to `visual` (12-minute limit), `static` (8) and `static-windows` (11).

| Host | Walks | Package test | Installed VSIX window |
| --- | --- | --- | --- |
| Windows, developer | run locally with Chromium | runs in `just security` | `npm run test:acceptance -- --group trust-security` |
| Linux, pull request | `visual` | `static` | on demand (`-f heavy=true`) |
| Windows, pull request | not run | `static-windows` | not run |
| Linux, push to `main` | `visual` | `static` | `acceptance (trust-security)` |

## Out of scope

- Any change under `src/`. A bug found on the way is reported, not fixed here.
- The other 12 scopes.
- The last change of the series: the switch of the coverage mode, the check that refuses a path with no "Tested by", and the waiver shown under both columns (walks-trust-Q1). The requirements site code (`test/site/requirementsSite/`) and `SwRS-MDOKFSTUDIO-DELIV-036` are not touched here.
- A waiver on any StRS.
- A new CI job or trigger.

## Evidence

Every check reads the files of the head under test. C10 and C11 were about the waiver display and left with it; their ids are not reused.

- **C1**: a count over the declared paths of the live trust StRS gives 9 paths, 9 with a `@tests_req` outside `test/integration/` and 9 with an `@accepts_req`. Over all scopes, paths without "Tested by" go from 177 to 168, and paths without "Accepted by" from 150 to 146.
- **C2**: the built site (`just requirements-chunks`, then the site step) shows, on each of the seven trust use case pages, at least one file under "Tested by" and one under "Accepted by" for every path.
- **C3**: `STUDIO_REQUIRE_CHROMIUM=1` with `npm run test:breakout` runs every walk of `test/walks/trust.test.ts`, none skipped, on Windows locally and in the job `visual`.
- **C4**: each bench walk fails when its path is broken. For each one the pull request names the temporary break in `src/` and the assertion that failed; the breaks are not committed. Examples: a session that refuses an edit in an untrusted workspace, a sanitizer that keeps scripts, a toolbar label that names Sphinx.
- **C5**: on the bench, an image outside the allowed folders is not served, and a workspace declared untrusted gives a session with restricted reads.
- **C6**: a heavy run on the branch is green for `acceptance (trust-security)`. Its log names the walks of TRUST-005 S1, TRUST-005 S2 and TRUST-007 S1, and shows that the window ran the installed folder. The pull request gives the run's link, the measured time and the limits set from it.
- **C7**: a screenshot of the Extensions view from that run shows the Studio with its icon. It shows no user name and no home folder.
- **C8**: both TRUST-007 walks record a connection made on purpose, and none of the Studio.
- **C9**: the TRUST-006 test passes in `static` and `static-windows`. Its output gives the Node.js version, the result of `npm ci` and the VSIX it read, and `git status` of the checkout is unchanged after it.
- **C12**: every scenario of the 25 trust SwRS has a test, and the pull request lists the markers corrected.
- **C13**: `just check` passes, `check-markers` and `requirements-lint` included, with no growth of a baseline.
- **C14**: the pull request CI is green at the final head. The pull request gives the time of `visual`, `static` and `static-windows` before and after, and the time of each walk, so the next 12 changes can be sized.
- **C15**: the difference with `main` holds no file under `src/` or `test/site/requirementsSite/`, and no StRS carries `acceptance_exemption: true`.
- **C16**: the "Tested by" test of TRUST-005 S2 reads the VSIX written at the head under test and prints the product name, the icon path and the icon size it found. It fails on a VSIX whose icon is missing or not 256 by 256; that broken VSIX is a prepared copy, as the package step does not produce one.

## The coder stops and reports when

- a path cannot be walked because the product does not do what the path says;
- a trust path seems impossible to test: a waiver is the owner's decision, never the coder's;
- a walk would need a message posted by the test, or an answer faked, to pass;
- the installed extension does not appear in the Extensions view of a test window, or the VSIX cannot be installed without a network;
- a job goes past three quarters of its time limit with the new tests.

## Questions for the Chief of Staff

None. The owner answered the three questions of the first version on 2026-12-25 (walks-trust-Q1 to Q3, see "Decisions").
