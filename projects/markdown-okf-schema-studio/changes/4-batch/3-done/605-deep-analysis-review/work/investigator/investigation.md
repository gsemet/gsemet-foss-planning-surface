# CR-605 investigation (round 0, read only, head f117d09f)

Nothing was run: the worktree has no `node_modules` (`just dev` not run), so every statement below
comes from reading code, not from a command. Line numbers are those of `f117d09f`.

## 0. State of the base

- CR-594 has landed. `ProcessRunner` (`src/host-api/processRunner.ts`) has `environment` and
  `platform`; `createNodeProcessRunner` fills them from `process.env` and `process.platform`
  (`src/node-services/processRunner.ts:15-16`); the web host gives `{}` / `"web"`
  (`src/host-web/webHost.ts:125`). `PlantUmlProcesses` (`src/core/render/plantUmlHost.ts`) has them
  too and `renderPlantUmlDiagrams` already reads `options.environment ?? processes.environment`
  (`plantUmlRenderer.ts:416-417`; `renderPipeline.ts:348-349` passes them). So the allowlist of
  point 3 filters `environment`, never `process.env`, and the PATH lookup of point 1 already has
  the platform.
- CR-596's web host exists (`src/host-web/`, `settings.get` returns the default, no
  `settingScopes`). Memory host: `src/host-memory/` has no settings and no `SettingScopes` at all
  (`HostServices.settingScopes` is optional, `src/host-api/index.ts:84`); only tests fake it.
- None of the three points is closed at this head: `package.json:434-444` has no scope on
  `useJar`/`jarPath`; `resolvedJarPath` still resolves from the workspace (`plantUmlRenderer.ts:236`);
  PATH lookup only when `restricted && win32` (`:458`); runner merges `process.env` (`:19`).

## 1. Map by point

### Point 1, PlantUML program (SEC-02)

| Place | Today | Change |
| --- | --- | --- |
| `src/core/configuration/settingsRegistry.ts:28` `SettingSchema.scope?: "resource"` | only resource | `"resource" \| "machine"` |
| registry `useJar` (`:~429`) and `jarPath` (`:~437`); `allowOutsideWorkspaceLinks` (`:318`) | no scope | `scope: "machine"`; descriptions say "read from the user (or remote) settings only"; jarPath text drops "A relative path is resolved from the workspace folder" and says absolute only |
| `package.json` (generated, `scripts/generate-settings.mjs` copies the whole schema, no code change in the script) | no scope | `just generate-settings`; `just check-settings` guards it |
| `src/core/render/plantUmlRenderer.ts` `resolvedJarPath` (`:236`) and the `configuredPath` block (`:427-440`) | relative refused only when `restricted`; else resolved from workspace | relative refused always: `refuseAll(msg, "error")`, no spawn; `resolvedJarPath` goes away (jarPath used as written). Message form: reuse the existing `The PlantUML JAR path "x" is relative; ...` wording, say "absolute" and name `markdownOkfSchemaStudio.plantuml.jarPath` |
| `resolveCommandOnPath` (`:290-318`) and the call (`:458`) | `restricted && win32` only; names tried are `<cmd>.com`, `<cmd>.exe` | called for every platform and every read; **POSIX must try the bare name** (today the function only knows `.com/.exe`; the existing unit test `plantUmlRenderer.test.ts:365` asserts `/opt/bin/java.exe` on linux and must change, say why). `files.stat` gives only `kind` (follows symlinks), no exec bit: a non-executable earlier PATH entry would win on POSIX; accept and say so. Windows PATH key is matched case-insensitively already. Not found: existing `missingExecutableMessage` ("was not found on PATH"), status `unavailable`, no spawn |
| `resolveJavaCommand` (`:253`) | returns `"java"` when no JAVA_HOME binary | unchanged; its `"java"` then goes through the PATH lookup |
| `executablePath` option (`:52,423`) | no production caller sets it (grep: only the renderer) | leave; its relative-path rule stays (`resolveExecutablePath`) |
| working folder `cwd: options.workspaceRoot` (`:359`) | | unchanged |
| `src/core/configuration/plantUmlConfiguration.ts` (`readPlantUmlConfiguration`, `readPlantUmlEngineSettings`) | read through `SettingsSource.get` | gain the way to be fed the user value only (see "Session reading") |
| `PlantUmlController.engineFor` (`src/session/features/plantUml.ts:51`) | reads `preview.plantUmlEngineSettings` | unchanged if the session stores the already-filtered values |
| `src/session/sessionFactory.ts:115-117` and `hostEvents.ts:484-491` | read the 3 sections with `host.settings.section(name)` (no resource) | one shared reader (see below) used by both; also `sharedRenders` key carries `plantUmlJarPath` (`sessionFactory.ts:133`), so a changed jarPath still invalidates |

Diagnostic of a refused relative `jarPath`: the renderer returns early when the page has no
PlantUML diagram (`:394`), so its own diagnostic only shows with a diagram. The spec wants a preview
diagnostic naming `jarPath` (Evidence 3). Proposal where the spec is silent: the session adds the
same diagnostic to the status region whenever `useJar` is on and `jarPath` is relative, diagram or
not; the diagram error comes from the renderer. Decided by the investigator, not a user question.

### Point 2, link roots and `allowOutsideWorkspaceLinks` (SEC-04)

| Place | Change |
| --- | --- |
| `src/host-api/settingScopes.ts` | `inspect(section, key, resource?)` returns `{ user?, workspace?, workspaceFolder? }`; doc comment no longer says "only the association migration" (the restricted settings and the link roots read it too). `SettingScope` for `write` stays `user \| workspace` |
| `createVscodeSettingScopes` (`src/host-vscode/vscodeHost.ts:164-170`) | `getConfiguration(section, resource ? Uri.parse(resource) : undefined).inspect(key)`; add `workspaceFolderValue`. Callers: only `associationMigration.ts:74,79` (extra optional field and param are compatible) |
| test fakes of the port | `test/session/associationMigration.test.ts:20` (`memoryScopes`, compatible, may add the folder field), `test/host/openAtLine.test.ts:52,67` (real VS Code adapter, write refusal only). No fake in `src/host-memory` |
| `src/core/frontmatter/fileLinks.ts` `configuredRoot` (`:116-130`) and `resolveFrontmatterLinkRoots` (`:162-182`) | new options on `FileLinkInspectionOptions` (`fileLinkTypes.ts:45-58`): which of `bundleRoot`/`projectRoot` came from a workspace or folder level (a plain boolean each is enough; core stays host free). A confined value counts only when `rootPath(candidate)` (realpath) is inside a realpath'd `navigationRoots` entry (use `isWithin`, `:90`); else ignored (resolved as unset) and reported. `FrontmatterLinkRoots` gains the list of ignored roots |
| Option plumbing | `FrontmatterOptions` (`okfFrontmatter.ts:344-361`), `linkInspectionOptions` (`:586-595`), the three callers: `session/features/frontmatter.ts:75-95` (`optionsFor`), `session/features/rendering.ts:249-260`, `session/features/links.ts:148-152`. `filenameStemSuggestions` (`fileLinks.ts:193`) goes through `resolveFrontmatterLinkRoots`, so it follows |
| `allowOutsideWorkspaceLinks` | machine scope as point 1; ignored value reads as `false` (default); consumers read `frontmatterConfiguration.allowOutsideWorkspaceLinks` at `frontmatter.ts:92`, `rendering.ts:259`, `links.ts:169` and do not change |
| Host without `SettingScopes` | every `bundleRoot`/`projectRoot` value is a workspace value (confined); the three machine settings are read as today, no diagnostic |

Note on `sessionRoots` (`sessionFactory.ts:81`): it is `[]` for restricted reads, so
`navigationRoots` is then the document folder (`fileLinks.ts:165`); "inside a workspace folder" is
therefore the document folder in that case. Say it in the SwRS.

### Point 3, minimal environment (SEC-01)

| Place | Change |
| --- | --- |
| `ProcessOptions` (`src/host-api/processRunner.ts:11-13`) and `PlantUmlRunOptions` (`plantUmlHost.ts:8-19`) | new field, e.g. `inheritEnvironment?: boolean` (default true; `false` = spawn with `env` alone). Core declares its own shape, so both interfaces get it; the `env` doc comment ("on top of the host's environment") is updated |
| `createNodeProcessRunner` (`:19`) | `env: options.inheritEnvironment === false ? { ...options.env } : options.env ? {...process.env, ...options.env} : process.env` (Sphinx/`uv` callers keep inheriting; the only `run` caller in `src` is the renderer) |
| `renderSource` (`plantUmlRenderer.ts:358`) and `env` build (`:467-471`) | pass `inheritEnvironment: false`; `env` = allowlist filtered from `environment` + the three `PLANTUML_*` |
| New module in `src/core/render/` (e.g. `plantUmlEnvironment.ts`) | allowlist and `plantUmlProcessEnvironment(environment, platform)`. Match names case-insensitively on `win32` (`Path`, `SystemRoot`), keep the host's key spelling. Suggested set: `PATH`, `JAVA_HOME`, `TMPDIR`, `TMP`, `TEMP`, `HOME`, `USERPROFILE`, `APPDATA`, `LOCALAPPDATA`, `LANG`, `LANGUAGE`, `LC_*`, `TZ`, `DISPLAY` (headless JVM may still ask), and on win32 `SystemRoot`, `SystemDrive`, `windir`, `COMSPEC`, `PATHEXT`, `ProgramData`, `ProgramFiles`, `ProgramFiles(x86)`, `NUMBER_OF_PROCESSORS`, `PROCESSOR_ARCHITECTURE`, `USERNAME`, `USERDOMAIN`. Never `JAVA_TOOL_OPTIONS`, `_JAVA_OPTIONS`, `JDK_JAVA_OPTIONS`, nor an incoming `PLANTUML_*` (the three the renderer sets win). The coder confirms the final list with a real `java -jar` run on Windows (a JVM without `SystemRoot` fails to start) |
| Web host | `environment: {}`: filter yields only `PLANTUML_*`; irrelevant, it runs no process |

## 2. Session reading and the diagnostic

Plan: one session function (e.g. `src/session/restrictedSettings.ts`, no `vscode`) used by
`sessionFactory.ts:115-117` and `hostEvents.ts:484-491`. It returns the filtered
`plantUmlEngineSettings`, `plantUmlConfiguration`, `frontmatterConfiguration`, which level the two
roots came from, and the list of diagnostics.

- With `host.settingScopes`: for each of the three machine settings, `inspect(section, key,
  documentUri)`; if `workspace` or `workspaceFolder` is defined, the value is ignored and
  **the user value (else the default) is used, not `section.get`**, because a fake or another host
  may let `get` return the workspace value; otherwise `section.get` (keeps VS Code's remote
  machine settings, which `inspect().user` may not hold). One diagnostic per ignored setting.
- Roots: level = `workspaceFolder` if defined, else `workspace` if defined, else user.
- Without `settingScopes`: values as today for the three, roots confined, no diagnostic.
- Diagnostic code: a new `code` (e.g. `restricted-setting`), severity `warning`, message names the
  full setting (`markdownOkfSchemaStudio.plantuml.useJar`) and says "set it in the user settings".
  Root message: "must stay inside a workspace folder or be set in the user settings".
- Where it shows: two places add `preview.<diagnostics>` to the status lines, both with the
  *current* session value, never baked into the shared `RenderResult` (`sharedRenders` shares a
  result between sessions, and `lastGood` would keep a stale one after removal):
  `rendering.ts:305-309,333` (`setPageStatus(..., result.diagnostics)`, `statusLines`,
  `webview.diagnostics`) and `plantUml.ts:122` (`[...result.diagnostics, ...diagnostics]`). On a
  settings change `onSettingsChanged` already re-reads and calls `updatePreview(lastGood)` or a
  re-render (`hostEvents.ts:498-513`), so the diagnostic leaves with the value. Status-only pages
  (pending, missing source, error via `pageDocument.setStatus`) are not covered and need not be.
- The root diagnostic needs a file system check (realpath inside the roots), so it is computed
  async at show time (`showPreview` is already async) from a core helper that `configuredRoot` also
  uses; cache by (value, roots) to avoid a stat per keystroke render.

## 3. Risks and questions

1. **Top risk, a real window decides the design.** For a `machine`-scoped setting VS Code
   drops the value of a workspace or folder settings file while it parses the file (as it does for
   application-scoped ones, see `test/shared/testProfile.ts:8`). I expect `inspect().workspaceValue`
   and `workspaceFolderValue` to be `undefined`, and `affectsConfiguration` to be false when only
   such a value changes. Then the spec's diagnostic cannot come from `inspect` and the VS Code host
   must read `.vscode/settings.json` of each folder and the `settings` of the `.code-workspace`
   itself (JSONC: no `jsonc-parser` dependency in `package.json`, "no new dependency", so a small
   comment/trailing-comma reader in `src/host-vscode/`), and fire its own change signal (a watcher
   from `host.watcher`) because the configuration event may not come. Coder step 1: a tiny
   integration probe (Evidence 6 fixture) that logs `inspect`, `get` and the event for a
   workspace `useJar: true`, before building on either assumption. This is the spec's own
   Evidence 6 instruction; it may grow the CR.
2. Existing integration test `test/integration/previewEditing.test.ts:1229-1239,1368` writes
   `allowOutsideWorkspaceLinks` with `ConfigurationTarget.Workspace`; with the machine scope VS Code
   refuses that write. It must write `Global` (the harness profile is user settings). Say why in the
   PR (constitution section 3: assertion intent unchanged).
3. Existing tests that use a relative `jarPath` and expect it resolved from the workspace:
   `test/core/render/plantUmlRenderer.test.ts:69,282,447` (and `:132` missing JAR, `:427-428`
   restricted wording), plus any in `diagReq.jar.requirements.test.ts`, `diagramFileJar.test.ts`,
   `plantUmlCache.test.ts`, `plantUmlEngine.test.ts`, `diagramFileLimits.test.ts`,
   `test/session/diagReq.plantuml.requirements.test.ts`. Search `jarPath` and the old
   `plantuml.jar` literal; each becomes absolute or an expectation of refusal. SwRS DIAG-084 S3 row
   "Relative jarPath ... inside the workspace folder" is rewritten. `diagReq.settings.requirements.test.ts:64-69`
   feeds `section.get` and no `settingScopes`, so it keeps working (no-port path).
4. Every other test double of `HostServices` (`test/session/*`) has no `settingScopes`: they take the
   "no port" path, where roots are confined. Fixtures that set `bundleRoot` outside the workspace
   (search `bundleRoot` in `test/`) would change result; list them in round 1.
5. Windows `.cmd`/`.bat` shims are not startable with `shell: false` today, so the absolute
   PATH lookup adds no regression there; on POSIX it adds the non-executable-file caveat above.
6. File size ratchet: `plantUmlRenderer.ts` is 586 lines, `hostEvents.ts` 574, `rendering.ts` 636
   (limit 800): keep the new code in new modules (`plantUmlEnvironment.ts`,
   `restrictedSettings.ts`, a root-confinement helper).
7. Docs to update with the change: `docs/user/settings.md:86-109`, `docs/user/plantuml.md:44-53`,
   `CHANGELOG.md` Unreleased line (name the PR, see the two last commits). `docs/security-evidence.md`
   is part D's; do not touch (it still lists the five settings as "restricted", which stays true).
8. Search for the old values: `"A relative path is resolved from the workspace folder"` (registry and
   `package.json` `jarPath` text), `on top of the host's environment` (`processRunner.ts` port),
   `relative to the workspace folder` (`docs/user/settings.md:108`), `RESTRICTED_SETTINGS`
   (`settingsRegistry.ts:~385`: unchanged, Restricted Mode keeps working).

No question only the user can answer. One decision for the Foreman to note: the spec may need to
grow (JSONC reader plus watcher) if risk 1 proves true; that is its own Evidence 6 branch.

## 4. SwRS and markers

- `SwRS-MDOKFSTUDIO-DIAG-084` (`diagrams/`, lists `plantUmlRenderer.ts`, `plantUmlConfiguration.ts`):
  absolute PATH lookup everywhere, relative jarPath refused everywhere; rewrite S3 row and the
  "restricted" sentence. Marker `@implements_req DIAG-084` is on `resolveCommandOnPath` and
  `renderPlantUmlDiagrams`; `DIAG-089` on `validateJarPath`.
- `SwRS-MDOKFSTUDIO-DIAG-097` (bounds): add the environment scenario here or create a new SwRS for
  the minimal environment. Marker is on `renderSource`. Its `tested_in_files` already lists
  `test/node-services/processRunner.test.ts`.
- `SwRS-MDOKFSTUDIO-FMSCHEMA-050` (marker on `configuredRoot`, `resolveExact`): add confinement and
  diagnostic scenarios; S7/S8 (configured root) change.
- New SwRS (`uv run --no-sync --group requirements okfreq new`, never a hand id) for "restricted
  settings read from the user settings only and their diagnostic" (scope `trust-security`,
  derives from `StRS-MDOKFSTUDIO-TRUST-001`; neighbours `TRUST-001`, `DIAG-024`). Markers go on the
  new `restrictedSettings.ts`, the registry entries and the vscode adapter. `DIAG-024` (marker on
  `useJar`) and `LIFE-195` (`createVscodeSettingScopes`) get a line for the changed port.
- After: `just requirements-update`, dated entry in `requirements/tiers/log.md`.

## 5. Smallest change, in order

1. Probe of risk 1 (integration, real window), decides the VS Code host reader.
2. Registry scope `machine`, descriptions, `just generate-settings`, manifest test (Evidence 1).
3. Renderer: relative jarPath refused, PATH lookup everywhere (POSIX names), allowlist module,
   `inheritEnvironment` on both interfaces and the Node runner (Evidence 2, 3, 7).
4. Port `inspect(resource)` + folder level, VS Code adapter, session reader and diagnostics,
   confinement in `fileLinks.ts` and option plumbing (Evidence 4, 5).
5. Docs, SwRS, CHANGELOG, log; `just generate-settings`, `just check`.

## 6. Evidence plan

Kind: security behaviour change, one visible effect (a warning line in the preview status region),
the rest is invisible.

| Evidence of the spec | Before (base `f117d09f`) | After | Technique |
| --- | --- | --- | --- |
| 1 manifest scopes | new test fails | passes | `test/security/package-contract.test.ts`; log of `fnm exec -- node --import tsx --test` for that file or `just check` step log under `out/reports/check/` |
| 2, 3 lookup, relative jar | new tests fail (spawn recorded with bare `java`, relative jar resolved) | pass, `linux` and `win32`, trusted and restricted | unit tests with a recording `PlantUmlProcesses`; keep the two logs |
| 4, 5 ignored values, roots | fail | pass | session test with a fake `SettingScopes`; core tests of `resolveFrontmatterLinkRoots` |
| 7 environment | canary visible in the recorded env and in the real spawn | absent | unit test plus one real `node -e` spawn through `createNodeProcessRunner` printing `process.env` (Windows and Linux, `posixOnly` not needed) |
| 6 real window | probe output first (what `inspect` and the event do), then the test | passes | `test/integration/` run by `just ci-integration`; on the branch `gh workflow run ci.yml --ref <branch> -f heavy=true`; its evidence recorder (`evidence.assertComplete`, as in `previewEditing.test.ts`) can save a screenshot of the status region with the three lines and the unresolved link. Capture it from that harness, not by hand; no image may show the user name or the home folder (floor 8) |
| 8 | | `just preflight` (static and security on Windows) | its log |

A before screenshot is only possible for the "no warning, JAR started" state of the same fixture
on the base commit; the integration job on the base would need a throwaway branch, so prefer the
unit-test failures on the base as the "before". Cannot be shown: the secrets absent from a real
JVM (only the `node -e` spawn proves it), and a remote or WSL window (machine settings of a remote
host), which stays untested.
