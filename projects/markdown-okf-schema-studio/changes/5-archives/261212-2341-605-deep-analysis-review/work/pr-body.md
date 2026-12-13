## Summary

A repository the user opens and trusts could, through its own `.vscode/settings.json`, turn the Java engine of PlantUML on, point the extension at a JAR or program it ships, make frontmatter links read and open files outside the workspace, and the PlantUML process saw every token and secret of the extension host's environment. This change closes those three paths: the sensitive settings are read from the user (or remote) settings only, a repository's attempt is ignored and the preview says so, and the PlantUML process gets a minimal environment.

## Deliverables

- `plantuml.useJar`, `plantuml.jarPath` and `allowOutsideWorkspaceLinks` have the scope `machine`. A workspace or folder value is ignored, and the preview status region shows a warning that names the setting and says to set it in the user settings. It shows on every preview of that workspace, with or without a diagram, and leaves when the value is removed.
- A relative `jarPath` is refused everywhere: the JAR is not started, the diagrams show the invalid-path error and the preview shows a diagnostic naming `jarPath` and asking for an absolute path.
- A bare `java` or `plantuml` is always resolved to an absolute path from the `PATH` before it is started, on every platform; a name not on the `PATH` gives the existing "was not found on PATH" message and no process.
- `frontmatter.bundleRoot` and `frontmatter.projectRoot` from a workspace or folder settings file count only when they resolve inside a workspace folder; otherwise they are ignored with a diagnostic. User settings stay free. A host with no `SettingScopes` port confines every value.
- The PlantUML process receives only an allowlist of variables (path, Java home, temporary folder, home and profile, locale, the Windows system ones) plus its `PLANTUML_*` variables. `JAVA_TOOL_OPTIONS` and `_JAVA_OPTIONS` are never passed.

```mermaid
flowchart LR
  V[VS Code settings + workspace settings files] --> S[SettingScopes.inspect]
  S --> R[session reader: user value only]
  R --> P[PlantUML renderer / link roots]
  R --> D[status-region diagnostic]
```

## Changes

- Registry and manifest: scope `machine`, descriptions, `just generate-settings`.
- `src/core/render/`: absolute `PATH` lookup, relative `jarPath` refused, new allowlist module; `inheritEnvironment` on the process options and the Node runner.
- `SettingScopes.inspect` takes the document and returns the folder level; a session reader filters the three settings and the root levels and builds the diagnostics shown at preview time (never baked into the shared render).
- `src/core/frontmatter/`: root confinement.
- `src/node-services/settingsFiles.ts`, `jsonc.ts`, `src/host-vscode/workspaceSettingsFiles.ts`: the host reader above.
- `docs/security-evidence.md`: the lines this change alters, with the new SwRS ids.
- Requirements: new SwRS for the restricted settings and for the process environment; DIAG-084, DIAG-089, DIAG-097, FMSCHEMA-050 and others updated, markers moved.

Decisions taken without the user:

- VS Code drops a `machine`-scope value found in a workspace or folder file before `inspect` returns it, and fires no change for it. To still show the diagnostic, the VS Code host reads `.vscode/settings.json` of the document's folder and the `settings` of the `.code-workspace` file with a small JSONC reader (no new dependency), and watches them from the first preview.
- A relative `jarPath` diagnostic shows whenever `useJar` is on, with or without a diagram on the page.

## Impacts

User-facing: a new warning line in the preview status region when a repository sets one of these settings. Existing integration assertions that wrote `allowOutsideWorkspaceLinks` at the workspace level now write it at the user level, since the workspace write is no longer honoured.

## Blast radius

Grade: 2

Shared code: the settings registry and `package.json` manifest, the `SettingScopes` and process-runner ports, the PlantUML renderer and the frontmatter link resolution. A user who relied on a workspace value of these settings must move it to their user settings; a revert restores the previous behaviour.

## Test plan

- [x] New or changed tests (they fail on the previous code): unit, session, manifest and runner tests, plus a real-window scenario `restricted-settings`
- [x] Requirements: SwRS updated or added (new TRUST-102 and DIAG-145), markers in code and tests, `just requirements-update`
- [x] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`
- [x] Local gates at `1096d32`: `just check` pass (unit 6785 pass, 0 fail), `just requirements-ids-check origin/main` pass; the test canary values are built at run time so the security scan does not read them as credentials
- [x] Review: approved at `1096d32` (the latest review and the review after the rebase; earlier reviews carried)
- [x] CI green: `gh pr checks 700` at `1096d32`, `security`, `static`, `static-windows`, `visual` 1-4, `embed`, `viewer-graph` pass; heavy run 49019669827 at `1096d32` (integration 1-3, acceptance, perf, stress) pass

## Known gaps

- On POSIX the `PATH` lookup checks that a file exists, not its executable bit.
- A `bundleRoot` or `projectRoot` outside every workspace folder shows its diagnostic after the render that resolves it, not from the settings event alone.
- Remote and WSL windows are not exercised.

<details>
<summary>Details</summary>

## Internal references

CR-605, batch-14 (part A of the deep analysis review: SEC-01, SEC-02, SEC-04).
