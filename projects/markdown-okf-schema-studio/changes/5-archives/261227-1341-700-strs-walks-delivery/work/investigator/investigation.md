# CR-700 investigation: walks of the delivery area

- Smallest change: walk tests, one shared helper each for GitHub-workflow tests, skill examples and the SDK stand-in, `--package` in `test:embed`, `rendering-core` in the acceptance matrix, docs and requirement logs. No `src/` change, except for Q1.
- Q1 (Questions): the canvas accepts a reply to a closed (resolved) thread and writes it; DELIV-007 S2 and SwRS-DELIV-045#S3 say refused. Allow the fix in this CR?
- R1 (Risk R1): DELIV-007 S2 cannot pass without Q1. The spec forbids `src/` changes and tells the coder to stop.
- R2 (Risk R2): the walk bench takes text files only and drops diagnostics; DELIV-001 S1 needs both.
- R3 (Risk R3): visual-3 time grows (about 28 more page loads; 275 s today, 12 min limit).
- R4 (Risk R4): `--package` puts about 32 MB under `out/reports/`, which the `embed` job uploads whole.
- R5 (Risk R5): the skill has 28 examples by the spec's own pattern, not 27.
- R6 (Risk R6): DELIV-003: no retired requirement in the delivery area; README link is absolute.
- R7 (Risk R7): canvas include and schema are supported in code, proven by no test.
- R8 (Risk R8): canvas "missing file" refusal is a raw error that holds an absolute path.

## Files and entry points

| Subject | Where |
| --- | --- |
| Walk bench (CR-697) | `test/walks/bench.ts` (`openWalk`, `fixtures`, `until`); only walk so far: `test/walks/trust.test.ts`; `npm run test:walks`, `just ci-visual 3` |
| Skill and its examples | `skills/writing-for-markdown-okf-schema-studio/`; `examplesOf`, `referencedFiles`, `stubContent` in `test/core/render/writingSkill.test.ts` |
| Release chain | `.github/workflows/ci.yml` (release-check, tag-release, release), `release.yml` ("Verify release tag", "Prepare the reviewed release notes"), `scripts/version.py`, `scripts/release_notes.py` |
| Release test helpers | `test/build/test_workflows.py` (`_bash`, `_ci_jobs`, `_step`, `_verify_tag`, `_expression`, `_context`, `_run_if`, `released_main`), `test/build/test_release.py` (`git`, `write_notes`, `run_notes`, `repository`); `release-tests` list in `justfile` |
| Built site | `test/site/siteLayout.browser.test.ts` (`withSite(..., "requirements")`), `test/site/cfmSpec.browser.test.ts`, `test/site/siteHeader.ts`, `test/site/socialCard.ts` |
| Copilot canvas | `com.github.copilot/extensions/markdown-studio/extension.mjs`, `scripts/copilot-canvas.mjs`, `src/node-services/copilotCanvas/{index,document,files,server}.ts`, `test/embed/copilotCanvas.test.ts`, `test/node-services/copilotCanvas.test.ts` |
| Acceptance | `test/integration/acceptance/support.ts`, `test/shared/e2eGroups.ts`, `.github/workflows/ci.yml` acceptance matrix |
| Docs | `requirements/guidelines/project.guidelines.md` (Benches), `docs/how-we-test.md`, SwRS-DELIV-042..045 verification notes, `requirements/tiers/log.md` |

## The ten paths

Walks run by `test:walks` in visual-3; `test:embed` and Python walks keep their own jobs (correction of `02-answers.md`).

### DELIV-001 S1: install the plugin, the agent writes, Studio renders
- Exists: `.claude-plugin/marketplace.json` (source `./`), the skill, `writingSkill.test.ts` (renders examples without a browser), the bench. No walk, no `rendering-core` acceptance file.
- Walk: follow the catalog's `source`, copy `skills/` outside the repository, read SKILL.md and `references/` from the copy, write each example and its referenced files, open each, assert no diagnostic, no `myst-unresolved` or `myst-directive-error`, each `.myst-*-figure` drawn (vega: `.myst-vega-view > svg`). Print the count. Accepted by: the same in real VS Code, in `test/integration/acceptance/rendering-core.acceptance.ts`, documents written at run time.
- Needs R2: `images/settings.png` is a real picture of about 1600x900 (review-thread frames reach x=1306, y=790); `stubContent` gives the text `stub`.

### DELIV-002 S1: release a version
- Exists: the two scripts, the shipped conditions, `release-check`, `--bump-since`, `--tag-before`, tag verification, unit tests for DELIV-005. No end-to-end walk.
- Walk (`test/build/test_release_walk.py`): scratch repository and bare remote; version commit without tag; notes refused then accepted; push; each of the four heavy jobs red names the job and leaves no tag; all green tags the version commit; on that tag the "Verify release tag" script passes and `--prepare` writes the text and images; a tag without notes fails and writes nothing.
- Only GitHub job results are supplied (Q2 of the spec). The tag command runs with the test's Python, not `uv run --group release`. Move the helpers to a shared module; add the file to `release-tests`. `bash` and `node` needed on Windows.

### DELIV-003 S1: read the published requirements
- Exists: home, report and map pages, search, History switch, separate tests for map path, History and search (`siteLayout.browser.test.ts`). No single walk.
- Walk: start at `index.html`, use the header "Requirements" link, chain and report figures, delivery area, search finds `StRS-MDOKFSTUDIO-DELIV-003`, use case page with map and path states, behaviour page with rule, scenarios, tests; History step (R6). After the first page, only clicks and typing. Both markers on this test.

### DELIV-004 S1: read and share the CFM specification
- Exists: walk "a tool author reads an example..." with `@accepts_req` (line 74) and a separate social card test (line 172).
- Walk: add a last step on the opened page (`og:title`, `twitter:title`, `og:image`, `twitter:card`) and `@tests_req` beside `@accepts_req`. The picture file is drawn by a separate step, not by `writeCfmPages`: assert the name only.

### DELIV-005..007: shared setup
- Exists: three `@accepts_req` tests in `test/embed/copilotCanvas.test.ts` that drive `src/` classes, not the built plugin. No `extension.mjs` load, no SDK stand-in.
- Walks: `--package`, copy `out/reports/package/copilot-plugin/` to a temporary folder, load the copy's `extension.mjs` with a stand-in for `@microsoft/copilot-sdk/extension` (tiny package in `node_modules` above the copy), one fresh copy or module instance per walk (module-level maps), neutral `userName`. Six walks, both markers, no present assertion lost.
- Supported in code (read, not run): `workspace_required`, `instance_in_use`, non-Markdown, links and outside paths refused (`files.ts`), recovery copies, identifier-only notification, idempotent reply.

### DELIV-005 S1: open a file in the canvas
- Walk: installed folder holds manifest, entry and browser files; the VSIX list has none (`unexcluded_manifests` of `test_plugin_manifests.py`); open a document with local image, include, diagram file and front matter with its `_schema`; all four shown, light and dark, block edit reaches the file.
- R7: make the schema visible with a violation (`[data-okf-badge][data-okf-errors="1"]`).

### DELIV-005 S2: refused paths and failed startup
- Exists: the runtime test fakes the response with `page.route` (line 401).
- Walk: outside workspace, symlink (skip with a message where Windows refuses to create it), missing file, not Markdown, another document in a panel in use: each refused, nothing written (R8). Then overwrite `build/assets/runtime-*.js` in the copy with `export default "";`: startup error shown, status `failed`. No faked answer.

### DELIV-006 S1: edit and external update
- Walk: edit a block, file holds the edit, `.studio-recovery/` holds the previous text (not asserted today); another program saves the document, then the diagram file: page shows both.

### DELIV-006 S2: competing save
- Exists: test at line 189; delays `**/save` with `page.route` to create the competition; reads the draft with `model.draftText()`.
- Walk: other version stays, draft downloaded through `#draft` holds the writer's text, Reload shows disk. The delay is timing only, no faked answer: say it in the PR.

### DELIV-007 S1: notify, read, reply
- Walk: notifications on, save a comment: one `session.send` with identifiers, no comment text; `comments` action returns it; `reply` action; page shows the reply signed Copilot in the same open thread; the same reply again adds nothing.

### DELIV-007 S2: notifications off, reload, refused replies
- Walk: off at opening sends nothing; on, one new comment sends one; reload, later save and Copilot reply send none; reply to an unknown thread refused; then the writer closes a thread (`[data-okf-comment-resolve]`, `commentPopoverView.ts:116`; not tried in the canvas) and the reply must be refused, file unchanged.
- **The last step fails on this base** (Q1).

## Risks

### R1: closed thread accepts a reply
Probe on this worktree, run: a thread set to `resolved = true`, then `reply()`: `reply accepted`, `file changed = true`. `reply()` (`src/node-services/copilotCanvas/document.ts:236-249`) refuses missing, broken and duplicate threads, never `thread.resolved`. The only test of SwRS-DELIV-045#S3 (`test/node-services/copilotCanvas.test.ts:183`) tries a missing comment and a missing thread only. The probe ran the service, not the page. Probe: `../scratch/probe-reply-resolved.ts`.

### R2: bench gaps
`files` of `openWalk` is `Record<string,string>`: accept bytes too (the memory file system has `writeFile`). The `diagnostics` port does nothing: record the entries, or "no diagnostic" cannot be asserted. Check first whether comment or TODO examples emit informational entries.

### R3: time of visual-3
One page per example plus diagram rendering. Print times; past three quarters of 12 minutes, spread walks over the visual jobs (correction of `02-answers.md`).

### R4: derived values of `--package`
`ci.yml` `embed` (15 min) uploads `out/reports/`: exclude `out/reports/package/copilot-plugin/**`. `test/build/test_workflows.py` and `test_embed_workflow.py` assert artifact names and the recipe; rerun them. Adding `rendering-core` to the acceptance matrix is checked against group order (first).

### R5: example count
28 (SKILL.md 4, `examples.md` 21, `svg.md` 3). Count at run time; C6 compares with what ships.

### R6: DELIV-003 site
Retired requirements exist only in GFM (GFM-004, GFM-012): the "retired hidden until History" step goes to a GFM page by clicks or search. The README "Requirements" link is an absolute github.io URL and the test aborts other origins.

### R7: canvas include and schema
The web host preloads `_schema`/`_schemas` through the canvas read route (`previewManager.ts:122`), include reads through the same files. No test in `test/embed/` opens an include or a schema in the canvas; `rendering.test.ts` proves the schema for the web host only. If the walk fails there, it is a product stop, not a test fix.

### R8: missing file refusal
`CanvasFiles.open` lets the Node `ENOENT` through: it is refused, but the message holds the absolute path. Keep it out of screenshots and PR output (floor rule 8).

## Questions for the user

### Q1: reply to a closed thread
The canvas lets the agent reply to a thread the writer closed; the use case says refused.
- (a) recommended: fix it in this CR (refuse in `reply()` when the thread is resolved, plus a unit test and a dated requirements log). The spec's "no change under `src/`" and C15 are amended for that file; the PR and release notes name the fix.
- (b) file a bug as its own CR: DELIV-007 S2 gets no marker here; C1 counts 9 of 10.

## Evidence plan

Kind: tests, CI and docs; no visible product change (with Q1 (a): one refusal, seen in text, not in an image).

| What | Before (base) | After |
| --- | --- | --- |
| Markers per path (C1, C2) | count of `@tests_req`/`@accepts_req` for the 10 paths, built site columns | 10/10/10, both columns |
| Walks pass, none skipped (C5, C8, C9) | files absent | logs of `test:walks`, `test:embed`, `pytest` with `STUDIO_REQUIRE_CHROMIUM=1`; printed count, copy folder and plugin version |
| Walks can fail (C4) | none | temporary breaks, not committed, failure text in the PR: unknown directive in a skill example copy, perf red with tagging, use case page without map, reply to a closed thread |
| Heavy run (C7) | `rendering-core` not in matrix | link and time of the branch run (`-f heavy=true`) |
| CI cost (C14) | times of visual, static, static-windows, viewer-graph, embed on the base | same after, plus embed artifact size |
| Image (C10) | none | one screenshot from the 005 S1 walk (image, include, diagram, front matter table), neutral user, no path; in `work/verifier/evidence/`, published per "Screenshots in the PR" |
| Q1 (a) | probe: `reply accepted` | unit test and walk: refused, file unchanged |

Also C11 (assertion list of the three former canvas tests), C12, C13 (`just check`), C15, C16.

Cannot be shown: installation by a real agent host or the Copilot App (copy and stand-in replace them), a real GitHub release run and publication, the unfurled social card.
