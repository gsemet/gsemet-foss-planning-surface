# Close the points the deep analysis review left open

## Goal

The deep analysis review of the extension (records under `experiments/`, written on 2026-10-08
against an older layout) found 43 problems. On 2026-12-11 the Chief of Staff checked them against
`origin/main` at `170f3d3d` (`02-answers.md`): every finding is fixed, obsolete or covered by the
planned performance rework, except the 12 points below. This change closes those 12, so that:

- a repository the user trusts can no longer pick the program the extension runs, nor make the
  extension read or open files outside the workspace through its own settings;
- a schema, a linked file or a page message from the preview can no longer stall the extension
  host;
- the PlantUML process no longer sees the tokens and secrets of the host's environment;
- an edit no longer analyses the frontmatter several times, and a preview no longer watches a whole
  folder tree;
- the security documentation describes the code that ships, and the build fails when the VSIX
  holds a file it should not.

The CR runs after the performance rework (`02-answers.md`). The line numbers below are those of
`170f3d3d`; the coder finds each place again at the head the CR starts from. A point the rework
has already closed at that head is said so in the pull request, with the file and line that close
it, and gets no change.

Other items touch the same code. CR-594 to CR-597 (the embeddable Studio, batch-14) are already
in a batch, so this CR runs after them and adapts to them. Backlog item 544 (the Copilot App
canvas) is not ordered against this CR: whichever lands second adapts. Point by point:

- Point 1 and point 9: CR-594 gives the `ProcessRunner` port (`src/host-api/processRunner.ts`) the
  read-only `environment` and `platform`, filled by `createNodeProcessRunner` from `process.env`
  and `process.platform`. This CR adapts: the `PATH` lookup of point 1 reads `PATH` and the platform
  from them, and the allowlist of point 9 filters that `environment`, never `process.env`.
- Point 4: CR-595 adds a standalone CSP for its page and says VS Code's
  `createContentSecurityPolicy` is unchanged. This CR adapts: it changes that VS Code function only;
  the standalone CSP of CR-595 is not touched.
- Point 8: CR-596 brings a web host with `watch: false`, and item 544 a canvas host whose
  `watcher.watch(base, pattern)` is a recursive `fs.watch`. This CR adapts to CR-596: a host with
  `watch: false` creates no dependency watch, as today. If 544 lands first, this CR's per-folder
  non-recursive patterns go through 544's watcher like any other; if it lands second, 544 adapts.
- Point 12: CR-595 adds the `.vscodeignore` line `out/embed/**` and an `assertIgnoreContract`
  assertion in `test/security/package-contract.test.ts`; CR-597 adds `docs/embed/**` and
  `examples/**`; item 544 adds `out/copilot-canvas/**`. This CR keeps those lines and that
  assertion. Its allowlist lists the VSIX entries, so a line that excludes files needs no allowlist
  change; an item that ships a new file adds it to the allowlist (544 does so if it lands second).

## What changes

Order: most serious first, as `02-answers.md` ranks them (SEC-02, SEC-08, SEC-09, then the rest).

### 1. SEC-02 (rest): a repository cannot pick the PlantUML program

Today `markdownOkfSchemaStudio.plantuml.useJar` and `markdownOkfSchemaStudio.plantuml.jarPath`
have no `scope` (`package.json:434-444`), so a trusted repository's `.vscode/settings.json` can turn
the Java engine on and point it at a JAR it ships; a relative `jarPath` is resolved from the
workspace folder (`resolvedJarPath`, `src/core/render/plantUmlRenderer.ts:236-237`). `java` and
`plantuml` are started by bare name with the workspace folder as working folder
(`renderSource`, `plantUmlRenderer.ts:359`); only a restricted read on Windows looks them up on
the `PATH` alone (`resolveCommandOnPath`).

Change:

- The two settings get a scope that a workspace or folder settings file cannot set (see question
  Q1 for which one). The scope is declared in the settings registry
  (`src/core/configuration/settingsRegistry.ts`) and `package.json` is regenerated with
  `just generate-settings`; the descriptions of both settings say where they can be set.
- A bare `java` or `plantuml` is always resolved to an absolute path from the `PATH` before the
  spawn, on every platform and for trusted and restricted reads alike (`resolveCommandOnPath`,
  which already skips empty and relative entries and never searches the working folder). A name
  not found on the `PATH` gives the existing "was not found on PATH" message and no spawn.
  `JAVA_HOME` keeps its precedence (`resolveJavaCommand`).
- The working folder of the process stays the workspace folder: the `ALLOWLIST` profile and the
  `!include` rules (`plantUmlIncludes.ts`) depend on it, and with an absolute program path it no
  longer chooses the program.
- Whether a relative `jarPath` stays resolved from the workspace folder is question Q1.

- A real VS Code window proves VS Code itself ignores a workspace value of these settings (see
  point 5 and Evidence 14).

SwRS: `SwRS-MDOKFSTUDIO-DIAG-084` (program lookup), `SwRS-MDOKFSTUDIO-DIAG-089` (JAR path), and
the SwRS of the setting scopes (a new one with `okfreq new` if none says it).

### 2. SEC-08: a schema `pattern` cannot hang the extension host

Today Ajv (`src/core/frontmatter/schemaValidator.ts:6-10`) runs the `pattern` and
`patternProperties` of workspace schemas with the native `RegExp` engine, with no time limit, on the
extension host thread (`analyzeFrontmatter` from `src/session/features/rendering.ts:239`). A
pattern such as `^(a+)+$` against a long value backtracks for seconds or more.

Change: a schema pattern can no longer block the host for longer than a bounded time. When the
bound is hit, the field gets a validation diagnostic that names the pattern and says it was not
checked, and the rest of the frontmatter is still validated. The means is question Q2.

SwRS: `SwRS-MDOKFSTUDIO-FMSCHEMA-084` (the shared validator) and a new SwRS for the bounded
pattern check.

### 3. SEC-09: a linked file is read with a byte cap

Today `linkedFileDetails` (`src/core/frontmatter/fileLinks.ts:53`) reads the whole linked target
to extract a few frontmatter fields, whatever its size or type.

Change: only the start of the target is read, up to a byte cap, through the host's file port (a
bounded read, like `readBoundedText` of `src/core/security/resource-policy.ts` for includes). A
target whose frontmatter block does not end inside the cap shows its fields as unavailable, with a
reason that names the cap, as the other unreadable-target cases do. The cap value is question Q4.

SwRS: `SwRS-MDOKFSTUDIO-FMSCHEMA-067`.

### 4. SEC-06 (rest): the page CSP allows only nonce-bearing scripts

Today `createContentSecurityPolicy` (`src/core/security/csp.ts:17`) has
`script-src ${cspSource} 'nonce-…'`, so any script file under a resource root (the workspace
folder) may run if a sanitizer gap ever lets a `<script src>` through. The sanitizer already
removes every document script (`html-sanitizer.ts:309`).

Change:

- `script-src` holds no host source: only the nonce (with `'strict-dynamic'` if the code-split
  Mermaid bundle needs it to load its chunks; the coder proves which, see the evidence).
  `img-src`, `style-src`, `font-src`, `media-src` keep `cspSource`.
- Every script the host adds (the runtime, `src/session/webview.ts:92`; the diagram bundles,
  `src/session/webviewScripts.ts`) keeps its nonce and still loads.
- `allowExternalScripts` is ignored by the sanitizer (its doc comment says so,
  `html-sanitizer.ts:43-44`): the sanitizer removes every document script whatever its value. The
  option and the `allowExternalScripts` parameter of `buildPreviewWebviewHtml`
  (`src/session/webview.ts:183`, passed on at line 254) are removed. Their callers drop the
  argument: `src/session/features/rendering.ts:275` (`!preview.restrictedReads`),
  `src/session/features/baselineDiff.ts:61` (`false`), `test/security/html-policy.test.ts:95`,
  `test/visual/renderFixtures.ts:164`, and the test callers of `buildPreviewWebviewHtml` that pass
  it positionally (`test/page/`, `test/core/preview/`, `test/security/trustReq.pageBuild.requirements.test.ts`
  and the others `grep` finds). Their assertions keep their intent: the html-policy test still
  proves a document `<script src>` is removed with its `blocked-script` diagnostic, and the visual
  fixtures of an untrusted page still render as before.

SwRS: `SwRS-MDOKFSTUDIO-TRUST-012`.

### 5. SEC-04 (rest): a repository cannot widen the link roots

Today a trusted repository can set `markdownOkfSchemaStudio.frontmatter.bundleRoot` and
`projectRoot` to an absolute folder anywhere on disk (`configuredRoot`, `fileLinks.ts:123-126`),
and turn on `allowOutsideWorkspaceLinks`; frontmatter links then read and open files outside the
workspace.

Change:

- `allowOutsideWorkspaceLinks` gets a scope that a workspace or folder settings file cannot set
  (same choice as Q1).
- Proposal, to confirm (questions Q6 to Q8): a `bundleRoot` or `projectRoot` set in a workspace or folder settings file is used only when it
  resolves inside a workspace folder; otherwise it is ignored, with a diagnostic that names the
  setting and says why. A value from the user settings keeps today's behaviour, absolute paths
  outside the workspace included. Reading which level a value comes from goes through the host
  port, never a `vscode` import below it.
- The `SettingScopes` port (`src/host-api/settingScopes.ts`) gains the folder level: `inspect`
  takes the resource the setting applies to (the document) and also returns the folder value
  (`workspaceFolderValue` in `createVscodeSettingScopes`, `src/host-vscode/vscodeHost.ts:158`, read
  from `getConfiguration(section, resource)`); `SettingScope` for `write` stays `user | workspace`.
  Its doc comment changes: it is no longer read only by the association migration
  (`src/session/associationMigration.ts`), the link roots read it too. The memory host and the test
  fakes that implement it follow.
- A real VS Code window proves a workspace `.vscode/settings.json` value of the restricted settings
  is ignored (Evidence 14).

SwRS: `SwRS-MDOKFSTUDIO-FMSCHEMA-050` and the SwRS of the setting scopes.

### 6. SUP-04: dead build modules and the stale security evidence

- `src/node-services/build/snapshotWorkspace.ts` and `src/node-services/build/sourceTransforms.ts`
  are imported only by their tests. Both modules and both tests
  (`test/node-services/build/snapshotWorkspace.test.ts`, `sourceTransforms.test.ts`) are deleted;
  `buildQueue.ts` stays.
- `docs/security-evidence.md` describes the retired Sphinx pipeline ("untrusted host spawn count is
  zero", line 12; "isolated temporary stage", line 55). It is rewritten to describe what ships: the
  in-process MyST render, the PlantUML process (off by default, `ALLOWLIST` profile, trusted
  workspaces only, the environment of point 9), Restricted Mode as `package.json` declares it, the
  CSP of point 4 and the sanitizer. Each claim names the test or the requirement that proves it;
  a claim with neither is removed. It stays consistent with `SECURITY.md`.

### 7. PERF-14: one frontmatter analysis per edit

Today one edit analyses the frontmatter of the same text several times: the render
(`rendering.ts:239`), the frontmatter refresh 300 ms later (`refresh`, which calls `analyze`,
`src/session/features/frontmatter.ts:104`), then the link enrichment (`analyzeWithLinks`, line
117) and the link clicks (`analyzeLink`, line 132).

Change: one document revision is analysed without links at most once, whatever asks for it (render
or refresh): the result is kept per document revision and settings, and reused. The links are
resolved at most once per revision, and only when the link-bearing values (the `x-okf-link` fields)
or the settings that resolve them differ from the previous resolution; otherwise the previous
results are reused. A click on a link may still resolve that one link (`analyzeLink`). What the
properties table shows is unchanged.

SwRS: `SwRS-MDOKFSTUDIO-FMSCHEMA-043` and the SwRS of the link enrichment.

### 8. PERF-16: no recursive watcher on the resource root

Today each preview watches `**/*` under its resource root (`src/session/sessionFactory.ts:159`):
the workspace folder, or, for a file outside every workspace folder, the document's folder (the
home folder when the document sits there). Every event of a checkout or a build reaches
`refreshReferencedPath` (`src/session/hostEvents.ts:98`).

Change: a preview watches only what its render depends on: the active document, its includes, its
local images and the other files of the stage's dependencies, with one non-recursive pattern per
folder, rebuilt when the dependencies change. The existing behaviours stay:

- a deleted active document shows the missing-source state, a recreated one recovers;
- a changed include or image refreshes the preview;
- an include or image that is missing refreshes the preview once it is created (its folder is
  watched even while the file does not exist);
- a changed PlantUML include tells the page to read its diagrams' files again
  (`SwRS-MDOKFSTUDIO-DIAG-053`, `session.plantUml.includeWatch`, `hostEvents.ts:131-135`), so the
  PlantUML includes are part of the watched set;
- the preview-wide watch backs up the per-target watches of the frontmatter links, which arm
  asynchronously (`watchesLinkedTarget` then `scheduleLinkEnrichment`, `hostEvents.ts:127-130`):
  the linked targets are part of the watched set;
- an event on a watched file still calls `sharedRenders.invalidate()` (`hostEvents.ts:103`), so a
  finished render of the same revision that read that file is not reused.

The linked-target watches of the frontmatter (`sharedWatchers.ts:142`) are unchanged.

SwRS: the SwRS that the code at `sessionFactory.ts:159` and `hostEvents.ts:98` implements (the
coder names them), plus a new one if none says "no recursive watch".

### 9. SEC-01 (rest): the PlantUML process gets a minimal environment

Today the Node process runner (`src/node-services/processRunner.ts:19`) merges the options' `env`
into the whole `process.env`, so the JAR or the `plantuml` command sees every token and secret of
the extension host.

Change: the PlantUML process gets only an allowlist of variables from the host's environment, the
ones a JVM and a launcher script need (path, Java home, temporary folder, home and user profile,
locale, and on Windows the system ones such as `SystemRoot`), plus the `PLANTUML_*` variables it
sets today. The allowlist lives with the renderer, in `src/core/render/`; the runner port
(`src/host-api/processRunner.ts`) gains the way to say "this environment only, nothing inherited".
`JAVA_TOOL_OPTIONS` and `_JAVA_OPTIONS` are not passed, since they would override the security
profile.

SwRS: `SwRS-MDOKFSTUDIO-DIAG-097` (or a new SwRS for the environment).

### 10. SEC-10 (rest): size caps on the edit messages

Today `editedText`, `originalText` (`previewEditSave`, `src/core/protocol/pageToHost.ts:274`) and
`fieldName` (`isEditRequest`, line 236) have no length bound, while other fields do.

Change: each of these fields gets an upper bound in the validator; a message over a bound is
refused like any invalid message (what the user sees is question Q9). The bound values are
question Q4. The page's own editors stay
far below them on any real document.

SwRS: `SwRS-MDOKFSTUDIO-BLOCK-259`, `SwRS-MDOKFSTUDIO-FMEDIT-016`.

### 11. SEC-11: link tooltips show a relative path

Today a Markdown link's hint (`applyTargets`, `src/page/modules/linkNavigation.ts:207`) shows the
absolute resolved path that the host sends (`handleDiscovery`, `src/session/features/links.ts:225`,
including the "File not found" reason).

Change: the host sends the same relative path that frontmatter link tooltips already show
(`workspaceRelativePath`, `src/core/frontmatter/fileLinks.ts:334`: relative to the navigation root
that holds the file, else to the first root, else to the document's folder), for both the target
and the "File not found" reason. Navigation itself still uses the resolved target.

SwRS: `SwRS-MDOKFSTUDIO-TOOLBAR-085`, `SwRS-MDOKFSTUDIO-TOOLBAR-079`.

### 12. SUP-03 (rest): the build fails on an unexpected VSIX file

Today `.vscodeignore` is a deny-list: a new file in the working tree ships unless someone thinks of
excluding it, and nothing fails. What exists covers `out/` and a few patterns only:
`SwRS-MDOKFSTUDIO-TRUST-092` is proven by `test/security/builtPackage.test.ts:193` (the packaged
files under `out/` are exactly `out/bundle` without its source maps, and no `.map` ships) and by
`test/security/package-contract.test.ts:409-431` (`assertIgnoreContract`: `.vscodeignore` holds
`**/*.map`, `.claude/**`, `pyproject.toml`, `docs/*.md`, and does not exclude `out/bundle` or the
user docs). Neither fails on a new file outside `out/`, for example a new top-level folder.

Change: `scripts/package-extension.mjs` (run by `just package`, and so by `just security-scan`)
checks the entry list of the packaged VSIX against an allowlist of path patterns kept in the
repository, after `vsce package` and with the secret scan. An entry that matches no pattern fails
the packaging with its name. The allowlist is written from the current VSIX listing. This covers
what the two tests above do not: every entry outside `out/`. `.vscodeignore` stays a deny list,
unchanged by this CR; both existing tests stay as they are.

SwRS: next to `SwRS-MDOKFSTUDIO-TRUST-092` (the package content) and `SwRS-MDOKFSTUDIO-TRUST-093`
(the secret scan of the VSIX), a new SwRS for the content check.

### Across the points

- Every behaviour change updates or creates its SwRS (`okfreq new`), moves the markers with the
  code, and ends with `just requirements-update` and a dated entry in `requirements/tiers/log.md`.
- `CHANGELOG.md` gets a line under "Unreleased" for the user-visible changes (setting scopes,
  ignored workspace values, the VSIX check).
- No rendered syntax changes: the writing skill is not touched.
- No new dependency unless Q2's answer adds one.

## Out of scope

- Every other finding of the review: fixed, obsolete or covered by the performance rework
  (`02-answers.md`).
- The PlantUML security profile, the `!include` rules and the built-in PlantUML engine.
- Restricted Mode as `package.json` declares it today.
- The sanitizer's element rules beyond removing `allowExternalScripts`.
- `docs/` other than `docs/security-evidence.md`.

## Evidence

Each check fails on `170f3d3d` and passes at the head under test.

1. SEC-02: a manifest test reads the shipped `package.json` at the head and asserts the scope of
   `useJar` and `jarPath`; a unit test of `renderPlantUmlDiagrams` with a recording process port
   and a `PATH` holding a fake `plantuml`/`java` asserts the spawned command is that absolute path,
   on `linux` and `win32` platforms, trusted and restricted; a name missing from the `PATH` gives
   no spawn and the "not found" message.
2. SEC-08: a unit test validates against `^(a+)+$` a frontmatter value that does not match: a run
   of `a` followed by `!`. Its length is sized, by a measure on `170f3d3d` written in the test's
   comment, so that the old code returns only after several seconds. The test asserts that the
   result arrives within the bound plus a margin (on `170f3d3d` it fails on that elapsed time),
   with the "not checked" diagnostic, and that another field of the same frontmatter is still
   validated.
3. SEC-09: a unit test of the link enrichment with a target bigger than the cap asserts that at
   most the cap is read (counting file port), that a target whose frontmatter ends inside the cap
   shows its fields, and one whose frontmatter ends after it shows them unavailable with the reason.
4. SEC-06: a unit test of `createContentSecurityPolicy` asserts `script-src` holds no host source;
   the integration or visual test of a page with a Mermaid diagram (one that loads a code-split
   diagram type) still draws it at the head under test, which proves the bundle and its chunks
   still load under the new policy.
5. SEC-04: unit tests of the link root resolution: a workspace-level `bundleRoot` outside every
   workspace folder is ignored with its diagnostic, one inside is used, a user-level one outside is
   used; the manifest test asserts the scope of `allowOutsideWorkspaceLinks`.
6. SUP-04: the two modules and tests are absent; `just check` (unused exports, boundaries) passes;
   a review of `docs/security-evidence.md` finds no claim without a test or requirement.
7. PERF-14: a session test counts analyses with a spy: one edit, then the refresh, gives one
   analysis without links and one link resolution; a second edit that changes no link-bearing
   value gives no new link resolution.
8. PERF-16: a session test with the memory host (`src/host-memory`) asserts that no watch is
   created with a recursive pattern, that an event on a file outside the dependencies triggers no
   refresh and no `realpath`, and that these cases still behave as today: the deleted and recreated
   active document; a changed include and a changed image; a missing include and a missing image
   refreshed once created; a changed PlantUML include notifies the page (DIAG-053); a change of a
   linked target before its own watch arms schedules the link enrichment; an event on a watched
   file calls `sharedRenders.invalidate()`. With a host of `watch: false`, no watch is created.
9. SEC-01: a unit test of the Node runner and of the renderer: with a canary variable
   (`STUDIO_CANARY_TOKEN`) and `JAVA_TOOL_OPTIONS` in the host environment, the spawned process's
   environment holds neither, and holds `PATH` and the `PLANTUML_*` variables; one real spawn of
   `node -e` through the runner prints its environment to prove nothing else is inherited.
10. SEC-10: unit tests of the page message validator: each field at its bound is accepted, one
    character over is refused.
11. SEC-11: a session test of link discovery asserts the target and the "File not found" reason
    are relative, with no absolute prefix, for a file inside the workspace and for a standalone
    document.
12. SUP-03: a Python test (in `test/build/`, added to the list of the `justfile` line that runs
    them) packs a VSIX with an extra entry outside `out/` and asserts the check fails and names it;
    `just package` on the head passes, which checks the shipped VSIX itself; the TRUST-092 tests of
    `builtPackage.test.ts` and `package-contract.test.ts` still pass unchanged.
13. `just preflight` passes (static and security stages on Windows; CI runs the rest, including
    the integration, acceptance and visual jobs with `heavy=true` on the branch).
14. SEC-02 and SEC-04 in a real window: an integration test (`test/integration/`, run by
    `just ci-integration`, so on the branch with `gh workflow run ci.yml --ref <branch> -f heavy=true`)
    opens a workspace whose `.vscode/settings.json` sets `plantuml.useJar` to true, a `jarPath`,
    `allowOutsideWorkspaceLinks` to true and a `bundleRoot` outside the workspace. It asserts that
    the extension reads the defaults for the three restricted settings, that a PlantUML diagram is
    drawn without starting the JAR, and that a frontmatter link that only the outside `bundleRoot`
    would resolve is not resolved and shows the diagnostic of point 5.

## Questions for the Chief of Staff

- Q1 (SEC-02, SEC-04): `useJar`, `jarPath` and `allowOutsideWorkspaceLinks` move to a scope a
  repository cannot set. `machine` (user or remote settings only) or `application` (user settings
  only)? And a relative `jarPath`, today documented as "resolved from the workspace folder":
  refused with an error (the review's proposal), or still resolved from the workspace folder now
  that only the user can set it?
- Q2 (SEC-08): how to bound a schema pattern: (a) validate the frontmatter in a worker thread with
  a time budget and stop it on overrun; (b) replace the regex engine with a linear-time one (`re2`
  or similar, a new native dependency); (c) refuse, before compiling, patterns with nested
  quantifiers (a static check, no new dependency, may refuse a few harmless patterns). And the time
  bound for (a)?
- Q3 (SEC-08): is a pattern that hits the bound a warning (the field shown as not checked) or an
  error of the field?
- Q4 (SEC-09, SEC-10): confirm the caps proposed by the review: 64 KiB for the start of a linked
  file; 1 MiB for `editedText` and `originalText`; 1024 characters for `fieldName`, as `afterField`
  has today.
- Q5: one pull request for the 12 points, or several (for example security settings and process;
  page and messages; frontmatter and watcher performance; documentation and packaging)?
- Q6 (SEC-02, SEC-04): what does the user see when a workspace or folder value of a restricted
  setting is ignored: nothing (VS Code's own greyed-out setting only), a line in the output log, a
  diagnostic in the preview, or a notification?
- Q7 (SEC-04): the confinement rule for `bundleRoot` and `projectRoot` written in point 5 (a
  workspace or folder value is used only inside a workspace folder, else ignored with a diagnostic;
  a user value unchanged) is a proposal: confirm it, or keep these two settings as they are, or
  give them the scope of Q1 too?
- Q8 (SEC-04): a host with no `SettingScopes` port (`HostServices.settingScopes` is optional; the
  web host of CR-596, the memory host): is every `bundleRoot`/`projectRoot` value treated as a
  workspace value (confined), or as a user value (as today)?
- Q9 (SEC-10): an edit whose `editedText` or `originalText` is over the cap: refused silently like
  any invalid message (point 10 as written), or with a message to the user that the edit was too
  big to save from the preview?
