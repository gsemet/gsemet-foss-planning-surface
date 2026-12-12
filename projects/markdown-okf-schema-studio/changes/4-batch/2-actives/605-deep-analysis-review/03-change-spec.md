# Keep PlantUML and link-root settings out of a repository's hands

## Goal

The deep analysis review of the extension (records under `experiments/`) left 12 points open on
`origin/main` at `170f3d3d` (`02-answers.md`). On the user's word they ship as four CRs. This one
is part A, settings and process: points SEC-02, SEC-04 and SEC-01 (sections 1, 5 and 9 of the
whole specification). So that:

- a repository the user trusts can no longer turn the Java engine on, pick the JAR or the program
  the extension starts, nor make the extension read or open files outside the workspace through
  its own settings; when a repository tries, the preview says so and tells the user where to set
  the value;
- the PlantUML process no longer sees the tokens and secrets of the host's environment.

The other points are in their own CRs of `1-inbox`: `bound-preview-sizes` (part B: schema pattern
bound, linked-file cap, CSP, message caps, relative tooltips), `narrow-frontmatter-and-watch-work`
(part C: one frontmatter analysis per edit, no recursive watcher) and
`fix-security-docs-and-package-check` (part D: dead build modules, security evidence, VSIX
content check). None of them is done here.

The line numbers below are those of `170f3d3d`; the coder finds each place again at the head the
CR starts from. A point already closed at that head is said so in the pull request, with the file
and line that close it, and gets no change.

Other items touch the same code:

- CR-594 (the embeddable Studio, batch-14) gives the `ProcessRunner` port
  (`src/host-api/processRunner.ts`) the read-only `environment` and `platform`, filled by
  `createNodeProcessRunner` from `process.env` and `process.platform`. If it has landed, this CR
  adapts: the `PATH` lookup of point 1 reads `PATH` and the platform from them, and the allowlist
  of point 3 filters that `environment`, never `process.env`.
- CR-596 brings a web host with no `SettingScopes` port. Like the memory host, it follows the
  settled rules for a host without `SettingScopes` (points 1 and 2).

## What changes

Order: most serious first (SEC-02, then SEC-04, then SEC-01).

### 1. SEC-02 (rest): a repository cannot pick the PlantUML program

Today `markdownOkfSchemaStudio.plantuml.useJar` and `markdownOkfSchemaStudio.plantuml.jarPath`
have no `scope` (`package.json:434-444`; registry entries `useJar` and `jarPath` of
`src/core/configuration/settingsRegistry.ts`), so a trusted repository's `.vscode/settings.json`
can turn the Java engine on and point it at a JAR it ships; a relative `jarPath` is resolved from
the workspace folder (`resolvedJarPath`, `src/core/render/plantUmlRenderer.ts:236-237`). `java`
and `plantuml` are started by bare name with the workspace folder as working folder
(`renderSource`, `plantUmlRenderer.ts:359`); only a restricted read on Windows looks them up on the
`PATH` alone (`resolveCommandOnPath`).

Change:

- `useJar` and `jarPath` get the scope `machine` (user or remote settings only; a workspace or
  folder settings file cannot set them). The `scope` field of `SettingSchema` in the settings
  registry, today only `"resource"`, also allows `"machine"`; `scripts/generate-settings.mjs`
  writes it into `package.json`, regenerated with `just generate-settings`. The descriptions of
  both settings say they are read from the user (or remote) settings only.
- A workspace or folder value of `useJar` or `jarPath` is ignored, and the preview shows a
  diagnostic in its status region (`PreviewStatusDiagnostic`, `src/core/preview/previewStatus.ts`)
  that names the setting and says to set it in the user settings. It shows on every preview of a
  document of that workspace while the value is there, whether the document has a PlantUML diagram
  or not, and leaves when the value is removed (on the settings change event).
- A relative `jarPath` is refused: the JAR is not started, the diagrams get the error of an invalid
  JAR path (`validateJarPath`, `SwRS-MDOKFSTUDIO-DIAG-089`) and the preview shows a diagnostic of
  the same form as above, naming `jarPath` and saying it must be an absolute path. The description
  of `jarPath` no longer says "A relative path is resolved from the workspace folder";
  `resolvedJarPath` no longer resolves from the workspace folder.
- A bare `java` or `plantuml` is always resolved to an absolute path from the `PATH` before the
  spawn, on every platform and for trusted and restricted reads alike (`resolveCommandOnPath`,
  which already skips empty and relative entries and never searches the working folder). A name
  not found on the `PATH` gives the existing "was not found on PATH" message and no spawn.
  `JAVA_HOME` keeps its precedence (`resolveJavaCommand`).
- The working folder of the process stays the workspace folder: the `ALLOWLIST` profile and the
  `!include` rules (`plantUmlIncludes.ts`) depend on it, and with an absolute program path it no
  longer chooses the program.

How the extension learns that a workspace or folder value was set goes through the `SettingScopes`
port (point 2), never a `vscode` import below `src/host-vscode`. VS Code may drop a `machine`
value of a workspace file before `inspect` returns it; the coder proves in a real window which
source carries it (Evidence 6) and makes the VS Code host read that source.

A host without the `SettingScopes` port (the memory host, the web host of CR-596) reads `useJar`,
`jarPath` and `allowOutsideWorkspaceLinks` as today, with no diagnostic: their values come from
the host application, not from a repository. The relative `jarPath` refusal and the absolute
`PATH` lookup above apply on every host.

SwRS: `SwRS-MDOKFSTUDIO-DIAG-084` (program lookup), `SwRS-MDOKFSTUDIO-DIAG-089` (JAR path, now
absolute only), and the SwRS of the restricted settings and their diagnostic (a new one with
`okfreq new` if none says it).

### 2. SEC-04 (rest): a repository cannot widen the link roots

Today a trusted repository can set `markdownOkfSchemaStudio.frontmatter.bundleRoot` and
`projectRoot` to an absolute folder anywhere on disk (`configuredRoot`,
`src/core/frontmatter/fileLinks.ts:123-126`), and turn on `allowOutsideWorkspaceLinks`
(`fileLinks.ts:250,264`); frontmatter links then read and open files outside the workspace.

Change:

- `allowOutsideWorkspaceLinks` gets the scope `machine`, like point 1. A workspace or folder value
  is ignored with the same diagnostic: it names the setting and says to set it in the user
  settings. A host without `SettingScopes` reads it as today (point 1).
- A `bundleRoot` or `projectRoot` value from a workspace or folder settings file counts only when
  it resolves inside a workspace folder. Otherwise it is ignored (the root is resolved as if the
  setting were unset) and the preview shows a diagnostic that names the setting and says it must
  stay inside a workspace folder or be set in the user settings. A value from the user settings
  stays free, absolute paths outside the workspace included, as today. These two settings keep
  their present scope.
- A host without the `SettingScopes` port (`HostServices.settingScopes` is optional: the memory
  host, the web host of CR-596) treats every `bundleRoot` and `projectRoot` value as a workspace
  value, so it is confined.
- The `SettingScopes` port (`src/host-api/settingScopes.ts`) gains the folder level: `inspect`
  takes the resource the setting applies to (the document) and also returns the folder value
  (`workspaceFolderValue` in `createVscodeSettingScopes`, `src/host-vscode/vscodeHost.ts:158`, read
  from `getConfiguration(section, resource)`); `SettingScope` for `write` stays `user | workspace`.
  Its doc comment changes: it is no longer read only by the association migration
  (`src/session/associationMigration.ts`); the restricted settings and the link roots read it too.
  The memory host and the test fakes that implement it follow.
- The session passes the level each root value came from to the root resolution
  (`readFrontmatterConfiguration`, `src/core/configuration/frontmatterConfiguration.ts`, read in
  `src/session/sessionFactory.ts:117` and `src/session/hostEvents.ts:484`); `src/core` stays free of
  host imports.

SwRS: `SwRS-MDOKFSTUDIO-FMSCHEMA-050` (the configured roots) and the SwRS of the restricted
settings of point 1.

### 3. SEC-01 (rest): the PlantUML process gets a minimal environment

Today the Node process runner (`src/node-services/processRunner.ts:19`) merges the options' `env`
into the whole `process.env`, so the JAR or the `plantuml` command sees every token and secret of
the extension host.

Change: the PlantUML process gets only an allowlist of variables from the host's environment, the
ones a JVM and a launcher script need (path, Java home, temporary folder, home and user profile,
locale, and on Windows the system ones such as `SystemRoot`), plus the `PLANTUML_*` variables it
sets today. The allowlist lives with the renderer, in `src/core/render/`; the runner port
(`ProcessOptions` of `src/host-api/processRunner.ts`, whose `env` doc says "on top of the host's
environment") gains the way to say "this environment only, nothing inherited". `JAVA_TOOL_OPTIONS`
and `_JAVA_OPTIONS` are not passed, since they would override the security profile.

SwRS: `SwRS-MDOKFSTUDIO-DIAG-097` (or a new SwRS for the environment).

### Across the points

- Every behaviour change updates or creates its SwRS (`okfreq new`), moves the markers with the
  code, and ends with `just requirements-update` and a dated entry in `requirements/tiers/log.md`.
- `CHANGELOG.md` gets a line under "Unreleased": the three settings now read from the user settings
  only, a relative `jarPath` refused, repository `bundleRoot`/`projectRoot` confined to the
  workspace, and the diagnostic that says so.
- No rendered syntax changes: the writing skill is not touched.
- No new dependency.

## Out of scope

- Parts B, C and D (the CRs `bound-preview-sizes`, `narrow-frontmatter-and-watch-work`,
  `fix-security-docs-and-package-check`), and every other finding of the review: fixed, obsolete
  or covered by the performance rework (`02-answers.md`).
- The PlantUML security profile, the `!include` rules and the built-in PlantUML engine.
- Restricted Mode as `package.json` declares it today.
- The scope of every other setting, `bundleRoot` and `projectRoot` included.

## Evidence

Each check fails on `170f3d3d` and passes at the head under test.

1. Scopes: a manifest test reads the shipped `package.json` at the head and asserts the scope
   `machine` of `useJar`, `jarPath` and `allowOutsideWorkspaceLinks`, and that `bundleRoot` and
   `projectRoot` keep theirs (next to the `scope` assertions of
   `test/security/package-contract.test.ts`).
2. Program lookup: a unit test of `renderPlantUmlDiagrams` with a recording process port and a
   `PATH` holding a fake `plantuml`/`java` asserts the spawned command is that absolute path, on
   `linux` and `win32` platforms, trusted and restricted; a name missing from the `PATH` gives no
   spawn and the "not found" message.
3. Relative `jarPath`: a unit test asserts no spawn, the invalid-path error on the diagrams and the
   preview diagnostic naming `jarPath`.
4. Ignored workspace values: a session test with the memory host and a fake `SettingScopes` sets a
   workspace (then a folder) value of each of the three restricted settings and asserts the
   preview's status region holds the diagnostic naming that setting and the user settings, and that
   it leaves after the value is removed and the settings change event fires. With no
   `SettingScopes` port, a value of each of the three is read as set (`useJar` true starts the
   JAR, `allowOutsideWorkspaceLinks` true resolves an outside link) and no diagnostic shows.
5. Link roots: unit tests of the root resolution: a workspace-level and a folder-level `bundleRoot`
   outside every workspace folder are ignored with their diagnostic, one inside is used, a
   user-level one outside is used; the same for `projectRoot`; with no `SettingScopes` port, a
   value outside is ignored.
6. In a real window: an integration test (`test/integration/`, run by `just ci-integration`, so on
   the branch with `gh workflow run ci.yml --ref <branch> -f heavy=true`) opens a workspace whose
   `.vscode/settings.json` sets `plantuml.useJar` to true, a `jarPath`,
   `allowOutsideWorkspaceLinks` to true and a `bundleRoot` outside the workspace. It asserts that
   the extension reads the defaults for the three restricted settings, that a PlantUML diagram is
   drawn without starting the JAR, that the preview shows the diagnostic for each of the three, and
   that a frontmatter link that only the outside `bundleRoot` would resolve is not resolved and
   shows the `bundleRoot` diagnostic.
7. Environment: a unit test of the Node runner and of the renderer: with a canary variable
   (`STUDIO_CANARY_TOKEN`) and `JAVA_TOOL_OPTIONS` in the host environment, the spawned process's
   environment holds neither, and holds `PATH` and the `PLANTUML_*` variables; one real spawn of
   `node -e` through the runner prints its environment to prove nothing else is inherited.
8. `just preflight` passes (static and security stages on Windows; CI runs the rest, including the
   integration and acceptance jobs with `heavy=true` on the branch).
