# Use case walks: the delivery area, Tested by and Accepted by

## Goal

On the published requirements site, every path of the seven delivery use cases shows a test under "Tested by" and a test under "Accepted by". Today none of the 10 paths has a "Tested by", and 3 have no "Accepted by".

Six of the seven paths that already show an "Accepted by" owe it to a test that skips some of their steps. This change completes those tests, so that the site tells the truth.

The product does not change: nothing under `src/`, `skills/` or `com.github.copilot/` is edited.

This change comes after `strs-walks-trust`, which builds the walk bench `test/walks/`.

## Words

- **Path**: one declared way through a use case, `S1`, `S2`..., in the `scenarios:` of a StRS.
- **Walk**: a test that goes through every step of a path, in order, and checks its final result.
- **Tested by**: a walk marked `@tests_req <StRS-ID>#S<n>`, outside `test/integration/`.
- **Accepted by**: a walk marked `@accepts_req <StRS-ID>#S<n>`, in real VS Code, or on the product itself for the use cases whose product is not the editor.
- **Walk bench**: `test/walks/bench.ts`, a page in Chromium driven by the Studio's real host logic, over files in memory.
- **Canvas**: the Studio panel that the Copilot plugin opens in GitHub Copilot App.

## Decisions

| Decision | What it means here |
| --- | --- |
| Every declared path, both columns | The 10 paths below each get a "Tested by" and an "Accepted by". |
| A use case that cannot be tested takes a waiver, agreed by the owner one by one; slow or expensive is no reason | None is planned. |
| One change per product scope (strs-acceptance-Q1) | Only the `delivery` scope is walked here. |
| A path that goes through the host is "Tested by" the bench running the real host logic in memory (Q2) | DELIV-001. The other six use cases do not go through VS Code. |
| Existing partial tests first; new tests for the gaps only; SwRS markers kept (Q3) | The canvas and CFM tests are completed. DELIV-001, 002 and 003 have no test that joins their steps, so each gets a new walk. |
| CI unchanged: acceptance and integration run on pushes to `main` and on demand (Q4) | No trigger changes. |
| Strict marker rule unchanged (2026-11-26) | A walk makes every step through the product, with only the exceptions of walks-delivery-Q2 and Q3 below. Any other exception is a question to the owner. |
| One test may carry both markers when the product under test is the built package itself (walks-trust-Q2) | The canvas walks (DELIV-005 to 007), which run the built Copilot plugin. |
| One test may give both columns for DELIV-002, 003 and 004, because it runs on the product itself (walks-delivery-Q1) | The release walk, the site walk and the CFM walk each carry both markers. No second walk is written for them. |
| For DELIV-002 only, the test supplies the results of the GitHub jobs (walks-delivery-Q2) | The walk gives "green" or "red" for each job. The shipped workflow conditions and scripts decide whether to tag. |
| For DELIV-001 and DELIV-005 to 007 only, copying the plugin's files stands for the install, and a stand-in replaces Copilot's SDK (walks-delivery-Q3) | DELIV-001 copies the skill's files. The canvas walks copy the built plugin, and the stand-in passes the agent's calls to it and records its messages. |
| The waiver shows at the final switch only (walks-trust-Q1) | Nothing about the waiver is built here. |
| Running batch: batch-16. Spec critic: no | |

Two points come from the design this change follows, the specification of CR-505 (its Q32 and Q41):

- DELIV-001 (then CORE-006): what the agent writes is a simulated input, and the use case is accepted in real VS Code.
- DELIV-002 (then CORE-007): the walk stops before the maintainer's review. It checks that nothing is released without the reviewed notes.

## State at `c1884361`

| Path (`StRS-MDOKFSTUDIO-...`) | Tested by | Accepted by today |
| --- | --- | --- |
| DELIV-001 S1, install the skill and write Markdown | to write | to write |
| DELIV-002 S1, ship a version | to write | to write |
| DELIV-003 S1, find a use case and read it | to write | to write |
| DELIV-004 S1, read an example and take the page's Markdown | to add | `cfmSpec.browser.test.ts`; the social card step is not walked |
| DELIV-005 S1, open a file with editing, images and diagrams | to add | canvas test; include, schema, diagram and the plugin itself are not walked |
| DELIV-005 S2, refuse unsafe paths, report startup failures | to add | canvas test; only the startup failure is walked |
| DELIV-006 S1, save an edit, refresh outside changes | to add | canvas test; the recovery copy is not checked |
| DELIV-006 S2, keep both versions after a competing save | to add | canvas test, complete |
| DELIV-007 S1, notify Copilot and receive a reply | to add | canvas test; the reply is a direct call, not the agent's action |
| DELIV-007 S2, no notification by default, no loop | to add | canvas test; saving with notifications off and the refused replies are not walked |

The canvas test is `test/embed/copilotCanvas.test.ts`. It builds the canvas host from `src/` and never loads the shipped entry point, `com.github.copilot/extensions/markdown-studio/extension.mjs`. That file holds the opening, the refusal of a panel already in use, and the agent's `status`, `comments` and `reply` actions.

All 7 StRS and all 48 SwRS of the scope are `proposed`, so no approval is needed.

## What changes

### 1. DELIV-001: the writing skill

Both walks make the same steps:

1. **Install the plugin.** Read `.claude-plugin/marketplace.json` as an agent host does, follow the plugin's `source` to its root, and copy `skills/` from there to a temporary folder outside the repository. The walk reads only that copy afterwards.
2. **Read the skill.** Open its `SKILL.md` and the files of `references/`, and take every complete example (27 today).
3. **Write and render.** Write each example as a document, with the small files it refers to, and open it in the Studio. The page shows the document with no diagnostic, no unresolved directive and no error box, and each diagram or chart is drawn.

| Column | File | Where it runs |
| --- | --- | --- |
| Tested by | `test/walks/delivery.test.ts`, on the walk bench | job `visual` |
| Accepted by | `test/integration/acceptance/rendering-core.acceptance.ts`, a trusted VS Code window | job `acceptance`, shard `rendering-core` |

- The helpers that find the examples and create the files they name (`examplesOf`, `referencedFiles`, `stubContent`) move from `test/core/render/writingSkill.test.ts` to a shared file under `test/shared/`. The tests of that file stay, with their markers.
- `rendering-core` is the e2e group CR-505 gave this use case. If another walk change has already created the file or the shard, this walk is added to it.
- Otherwise `rendering-core` joins the `acceptance` matrix of `.github/workflows/ci.yml`, in the order of `test/shared/e2eGroups.ts`. The existing test of the matrix checks it.
- `skills/` stays out of `scripts/visual-scope-paths.txt`, as that file says on purpose. A pull request that changes only the skill is still guarded by `writingSkill.test.ts`, and the walk runs on the push to `main`.

### 2. DELIV-002: the release

A new file, `test/build/test_release_walk.py`, added to the `release-tests` recipe of the `justfile`. One walk with both markers, in a scratch repository with a bare remote:

1. **Set the version.** Run `scripts/version.py`. One commit holds the new version in every manifest, and there is no tag. `scripts/release_notes.py --check` refuses the version while it has no notes. With the reviewed notes, given by the test, it passes.
2. **Green heavy run.** Push to the remote's `main`; `--bump-since` reports a version change.
   - With one heavy job red, the conditions of the shipped `ci.yml` choose the refusal step. Its script fails, names the red job, and the remote has no tag. This is repeated for each of `integration`, `acceptance`, `stress` and `perf`.
   - With all of them green, the conditions choose the tag step. Its command tags the version commit on the remote, and the condition of the `release` job is true.
3. **Release notes.** On that tag, the "Verify release tag" script of the shipped `release.yml` passes, and the notes command prepares the release text and its images from the reviewed file. In `release.yml`, that step comes before any publication. For a tag without notes the command fails and writes nothing.

The walk stops there: it publishes nothing and calls no network. The job results are the only answers the test supplies in place of GitHub.

The workflow files are read at the head under test. The helpers that read them and evaluate their conditions are shared with `test_workflows.py` and `test_release.py`, not copied. The tag command runs with the test's own Python instead of `uv run --group release`, which would install packages; the rest of the command is the shipped one.

### 3. DELIV-003: the site

One new walk with both markers in `test/site/siteLayout.browser.test.ts`, on the site that file already builds from the real requirements. After the first page, the reader only clicks or types:

1. open the site's home and follow its link to the requirements: the chain and the report figures are shown;
2. open the `delivery` area: its use cases are listed; the search also finds StRS-MDOKFSTUDIO-DELIV-003;
3. open that use case: its map is drawn, with the states of its path;
4. open a behaviour from the use case: its page shows its rule, its scenarios and their tests. Retired requirements are hidden until History is turned on.

The other tests of the file stay, with their markers.

### 4. DELIV-004: the CFM specification

The walk "a tool author reads an example beside its rendering and takes the page's Markdown" in `test/site/cfmSpec.browser.test.ts` gets its last step: the opened page names its social card, title and picture. It then takes `@tests_req` beside its `@accepts_req`. Its present assertions stay, and so do the other tests.

### 5. DELIV-005, 006 and 007: the Copilot canvas

**The walks run the built plugin.** `test:embed` in `package.json` builds the canvas with `--package`, which writes the installable folder `out/reports/package/copilot-plugin/`. The walks copy that folder to a temporary place, as an install does, and load its `extension.mjs`.

**What stands in for Copilot.** `extension.mjs` imports `@microsoft/copilot-sdk/extension`, which only Copilot App provides. A small stand-in, in a new shared file under `test/embed/`:

- receives the canvas the plugin declares;
- opens and closes it, and calls its actions, as the agent does;
- records the messages the plugin sends to the conversation.

It adds no answer of its own. The files, the loopback server, the page and Chromium are real.

**One walk per path.** The three present tests that carry `@accepts_req` become six walks, each with both markers. No present assertion is lost: each moves to the walk of its path, or stays in a SwRS test.

| Path | What the walk does |
| --- | --- |
| DELIV-005 S1 | The installed folder holds the canvas manifest, the entry point and the browser files, and the VSIX's own file list has none of them. The agent opens a document with a local image, an include, a diagram file and a front matter with its schema. The page shows all four, follows the light and dark theme, and is ready to edit: a block edit reaches the file. |
| DELIV-005 S2 | The agent asks for a path outside the workspace, a symbolic link, a missing file, a file that is not Markdown, and another document in a panel already in use. Each is refused with its message, and nothing is written. Then the Studio's runtime does not load: the canvas shows the startup error, and the `status` action says "failed". |
| DELIV-006 S1 | Edit a block: the file holds the edit, and `.studio-recovery/` holds the previous version. Another program then saves the document, and then a diagram file: the page shows both. |
| DELIV-006 S2 | A competing save changes the edited line. The canvas refuses its own save, the other version stays on disk, and the draft can be downloaded and holds the writer's text. Reload shows the version on disk. |
| DELIV-007 S1 | Turn notifications on and save a comment: one message is sent, with identifiers and no comment text. The agent reads the thread with `comments` and answers with `reply`. The page shows the answer, signed Copilot, in the same open thread. The same `reply` again adds nothing. |
| DELIV-007 S2 | With notifications off, as they are at opening, a saved comment sends nothing. Turned on, a new comment sends one message; a reload, a later save and Copilot's reply send no other. A `reply` to an unknown thread, then to a thread the writer closed in the page, is refused and leaves the file as it was. |

- The walks give a neutral `userName`, so that no screenshot shows the machine's user.
- The other tests of the file, WebKit included, and `test/node-services/copilotCanvas.test.ts` stay as they are.
- Creating a symbolic link can be refused on Windows. That one refusal is then skipped with a message, as today; CI runs it on Linux.
- The plugin folder is about 32 MB. The `embed` job's report artifact leaves it out.

### 6. SwRS scenarios without a test

Of the 185 scenarios of the 48 delivery SwRS, six have no marker:

| Scenario | Repair |
| --- | --- |
| DELIV-001 S2, old address | Marker on the redirect test of `requirementsSite/write.test.ts`, which already checks it. |
| DELIV-004 S2, drift and dirty manifests | Markers on the drift tests of `test_plugin_manifests.py` and the refusal tests of `test_release.py`. |
| DELIV-009 S2, exempt behaviour | New test: the page of an exempt behaviour says so, with its reason, and lists no file. |
| DELIV-012 S7, no browser | New test: Chromium cannot start; the pages are written and the build stops with its message. |
| DELIV-030 S3, exact engine version | The PlantUML pin test of `package-contract.test.ts` is completed: the version is not older than 1.2026.6. |
| DELIV-030 S4, contract broken | New test, on prepared copies: an `.nvmrc` that holds 22 and an engine pinned with a caret are both refused. |

The scopes were renumbered on 2026-12-16. The coder therefore also reads each marker of the 48 SwRS against its test, and moves a marker that names the wrong scenario. The pull request lists the corrections, or says there were none.

### 7. Requirements and documentation

- `requirements/guidelines/project.guidelines.md`, "Benches":
  - DELIV-002 to 007 carry both markers on one test, because it runs on the product itself;
  - the test supplies the results of the GitHub jobs, for DELIV-002 only;
  - copying the plugin's files stands for the install, and a stand-in replaces Copilot's SDK, for DELIV-001 and DELIV-005 to 007 only.
- `docs/how-we-test.md`: the table rows and paragraphs on DELIV-002 to 007, and the new acceptance shard.
- `SwRS-MDOKFSTUDIO-DELIV-042` to `045`: their verification notes name the plugin walks. The rules do not change.
- `.agents/guidelines/ci.guidelines.md` and the acceptance text of `AGENTS.md`, only where they name the shards.
- `just requirements-update`, its generated files, and a dated entry in `requirements/tiers/log.md`.

`scripts/check-marker-companions.mjs` needs no change: it already allows these markers in these folders.

## CI

| Walks | Job | Limit | Last green `main` run |
| --- | --- | --- | --- |
| DELIV-001, bench | `visual` | 12 min | 7 min 20 s |
| DELIV-001, VS Code | `acceptance (rendering-core)`, new shard | 5 min, test step 3 min | none yet; `trust-security` took 1 min 29 s |
| DELIV-002 | `static` and `static-windows` | 8 and 11 min | 3 min 23 s and 4 min 19 s |
| DELIV-003, DELIV-004 | `viewer-graph` | 15 min | 6 min |
| DELIV-005 to 007 | `embed` | 15 min | 2 min 45 s |

- The last green run is 51828128037, made before `strs-walks-trust` adds its own time.
- **The new shard** runs on Ubuntu, like the other one. It lacks an installed VS Code, which is downloaded, and a real display, which Xvfb replaces.
- **Before the push** the new shard is proved with `npm run test:acceptance -- --group rendering-core`. Only CI can prove it under Xvfb, with the time of 27 documents there.

| Host | DELIV-001 bench | DELIV-001 VS Code | DELIV-002 | DELIV-003, 004 | DELIV-005 to 007 |
| --- | --- | --- | --- | --- | --- |
| Windows, developer | with Chromium | locally | `just release-tests` | with Chromium | `npm run test:embed` |
| Linux, pull request | `visual`, when it runs | on demand (`-f heavy=true`) | `static` | `viewer-graph` | `embed` |
| Windows, pull request | not run | not run | `static-windows` | not run | not run |
| Linux, push to `main` | `visual` | `acceptance (rendering-core)` | `static` | `viewer-graph` | `embed` |

## Out of scope

- Any change under `src/`, `skills/` or `com.github.copilot/`. A bug found on the way is reported, not fixed here.
- The text of the paths of the seven StRS.
- The other 12 scopes, and any change to the walk bench beyond what DELIV-001 needs.
- The last change of the series: the coverage mode, the check that refuses a path with no "Tested by", and the waiver display.
- A run in a real Copilot App, a real publication, and a real agent writing the documents.
- A new CI trigger.

## Evidence

Every check reads the files of the head under test.

- **C1**: a count over the declared paths of the live delivery StRS gives 10 paths, 10 with a `@tests_req` outside `test/integration/` and 10 with an `@accepts_req`. Over all scopes, paths without "Tested by" go down by 10 and paths without "Accepted by" by 3.
- **C2**: the built site shows, on each of the seven delivery use case pages, at least one file under "Tested by" and one under "Accepted by" for every path.
- **C3**: the pull request has a table with one line per step of each path, and the assertion that proves it. No step is without one.
- **C4**: each walk fails when its path is broken. For each one the pull request names the temporary break and the assertion that failed; the breaks are not committed. Examples: a skill example with an unknown directive, a `ci.yml` that tags with `perf` red, a use case page without its map, a `reply` that answers a closed thread.
- **C5**: with `STUDIO_REQUIRE_CHROMIUM=1`, the walks of DELIV-001 (bench), 003, 004, 005, 006 and 007 all run, none skipped, in `visual`, `viewer-graph` and `embed`.
- **C6**: both DELIV-001 walks print the number of examples they rendered. It equals the number of complete examples in the shipped skill, and the skill was read from the installed copy.
- **C7**: a heavy run on the branch is green for `acceptance (rendering-core)`. The pull request gives its link and the measured time.
- **C8**: the DELIV-002 walk passes in `static` and `static-windows`. Its output shows the refused tag for each red heavy job, then the tag on the version commit. `git status` of the checkout is unchanged after it.
- **C9**: the canvas walks load `extension.mjs` and `build/host.cjs` from the copy of the packaged plugin; the test prints the folder and the plugin's version. No walk imports the canvas host from `src/`.
- **C10**: a screenshot of the canvas from DELIV-005 S1 shows the image, the include, the diagram and the front matter table. It shows no user name and no home folder.
- **C11**: a list of the assertions of the three former canvas tests, each with the test that holds it now.
- **C12**: every scenario of the 48 delivery SwRS has a test, and the pull request lists the markers corrected.
- **C13**: `just check` passes, `check-markers` and `requirements-lint` included, with no growth of a baseline.
- **C14**: the pull request CI is green at the final head. The pull request gives the times of `visual`, `static`, `static-windows`, `viewer-graph` and `embed` before and after, and the size of the `embed` artifact, which does not hold the plugin folder.
- **C15**: the difference with `main` holds no file under `src/`, `skills/` or `com.github.copilot/`, and no StRS carries `acceptance_exemption: true`.
- **C16**: "Benches" in `requirements/guidelines/project.guidelines.md` states the three owner answers (walks-delivery-Q1 to Q3), each with the use cases it is limited to. The pull request lists what the walks put in place of GitHub, an agent host or Copilot App. The list holds only the job results and the bare remote (DELIV-002), the copy that stands for the install (DELIV-001 and DELIV-005 to 007) and the stand-in for Copilot's SDK (DELIV-005 to 007).

## The coder stops and reports when

- a path cannot be walked because the product does not do what the path says, for example an include or a schema that the canvas does not show;
- a path seems impossible to test: a waiver is the owner's decision, never the coder's;
- a walk would need a message posted by the test, or an answer faked, beyond what walks-delivery-Q2 and Q3 allow;
- the walk bench of `strs-walks-trust` is not on the base, or cannot open a document from the skill;
- a job goes past three quarters of its time limit with the new tests.

## Questions for the Chief of Staff

None. The owner answered the three questions of the first version on 2026-12-25 (walks-delivery-Q1 to Q3, see "Decisions").
