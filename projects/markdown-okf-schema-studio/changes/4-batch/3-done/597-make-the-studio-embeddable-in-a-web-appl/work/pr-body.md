## Summary

A web application (React and Vite, or an Electron app) could not install the Studio and use it
like a text editor. This last part of the embedding work packages what the earlier parts built as
one installable file, releases it with every version of the extension, and adds a sample Vite
application that proves the whole request in Chromium, under the desktop application's content security policy (CSP) and
without cross-origin resource sharing (CORS) headers.

Fixes #413

## Deliverables

- A package, `markdown-okf-schema-studio-embed` (experimental), built by `just package-embed`
  into `out/reports/package/markdown-okf-schema-studio-embed-<version>.tgz`: ESM only, one thin
  `index.js` entry, one `index.d.ts`, every engine and the render worker as modules loaded by
  dynamic `import()`, `LICENSE` and a generated `THIRD-PARTY-NOTICES.md`.
- Build checks that fail the package build: `import.meta.url`, a file that is not JavaScript and
  not on the allowed list, `eval(` or `new Function(` in the package's own code, an `index.d.ts`
  that imports another file, a bundled package with no licence information.
- A committed API snapshot, `docs/embed/api.d.ts`, checked by `just embed-api-check` (run by
  `just check`), and a release-notes rule: while the current version has no tag, a changed
  snapshot needs an "Embedding API" section in its release notes.
- A sample React and Vite application, `examples/embed-vite/`, with an in-memory `files` API, fixtures
  for every engine, and a static server that serves it under the desktop application's CSP, with
  no CORS header and a second origin for images.
- `just ci-embed` (and the `embed` CI job, on every pull request): builds and packs the package,
  installs it in a copy of the sample, runs a standard `vite build`, and runs 14 scenarios in
  Chromium; it reports a screenshot per step, the console and network logs and `size.json`
  (sizes measured, never enforced).
- The release workflow builds the package and attaches the `.tgz` to the GitHub release (not
  published to the npm registry); the security scan also scans the unpacked `.tgz` for leaked
  credentials.

## Changes

- `scripts/embed-package.mjs`, npm `package:embed`, `just package-embed`, `just embed-api-check`.
- `scripts/release_notes.py` (the "Embedding API" rule), `.github/workflows/release.yml`,
  `scripts/gitleaks_scan.py` and `just security-scan`; tests in `test/build/`.
- `.vscodeignore`: `docs/embed/**` and `examples/**` stay out of the VSIX.
- `examples/embed-vite/`, `scripts/embed-sample.mjs`, `test/embed/`, `just ci-embed`, the `embed` job
  of `ci.yml`, its place in `just preflight` (skipped on Windows), and the sample's lock file in
  `just dev`, `just update`, `just audit` and Dependabot.
- `docs/embed/README.md` (install, API, modes, `files` contract, CSP, browsers, sizes), a README
  line, the CHANGELOG line; new SwRS for the package and the `@tests_req` acceptance of the embedding
  StRS moved to the sample's scenarios (`test/embed` joins the acceptance directories outside VS Code).
- Release documentation: `CONTRIBUTING.md` ("How to Release") and the release-process guideline.

## Autonomous decisions

- The package entry is `src/host-web/index.ts`, which already defers loading the host; no extra
  `packageEntry.ts` wrapper was added.
- `index.d.ts` is one file: `StudioMode` is inlined and the build fails if any import remains.
- 41 bundled packages ship no licence file: `THIRD-PARTY-NOTICES.md` then gives their SPDX id,
  author and repository, and the build still fails when a package declares none.
- Scenario 3 tolerates the inline-style violations (`style-src`) of the Mermaid and PlantUML engines in the
  sandboxed frame (13 violations, each logged twice, in the `embed` job's console log) and
  fails on any other violation (including `script-src`), but the schema validator's `script-src` eval one (see
  Known gaps) and the frame's `unload` permissions-policy message.
- Two `.gitleaks.toml` allowances cover false `generic-api-key` findings in the vendored PlantUML and
  Mermaid chunks of the package.

## Known gaps

- **UNVERIFIED:** under the desktop CSP the front matter schema validation of the properties table
  fails (Ajv builds validators with `new Function`); the sample's scenario 3 records it as a todo
  until the earlier part is fixed (a follow-up change will validate without `new Function`).
  The documentation states this limit.
- Scenario 3 and the SwRS SwRS-MDOKFSTUDIO-LIFE-215 say the schema validator is the only policy violation. The
  console also shows 13 inline-style (`style-src`) violations from the Mermaid and PlantUML engines, which the
  test does not count; they do not block rendering, and neither that SwRS nor `docs/embed/README.md` mentions
  them yet.

## Impacts

No visual change. The extension and its VSIX are unchanged.

Measured sizes (gzip in parentheses, never enforced): package `.tgz` 10.1 MB (9.6 MiB; `docs/embed/README.md` gives it as 9.6 MB); host chunk 4.1 MB
(776 kB); render worker 4.2 MB (759 kB), the full per-chunk list is in `size.json` of the `embed` job.

## Blast radius

Grade: 3. It touches the release workflow, the CI scan and a new public package, so a release
could fail at the packaging step; the previous release steps are unchanged and a revert restores
them.

## Test plan

- [x] New or changed tests (they fail on the previous code): the `embed` job (19 tests, 18 pass, 1 todo) and the build tests pass at 6db2fae (carried from 197c7f4); `test/embed/` (14 scenarios),
      `test/build/test_release.py`, `test_workflows.py`, `test_embed_workflow.py`, the gitleaks tests
- [x] Requirements: SwRS LIFE-212 to LIFE-217 added, markers in code and tests, `just requirements-update` clean
- [x] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`
- [x] Local gates: `just check` passed before the push, carried from 197c7f4 (restacked on CR-610 at 6db2fae, only a context line of `requirements/tiers/log.md` differs); the PR's CI runs the rest
- [x] Review: inspector approved the round 4 diff, carried from 197c7f4, and approved the restack at 6db2fae
- [x] CI green: every job that runs on a pull request passes at 6db2fae

<details>
<summary>Internal references</summary>

Embeddable Studio, part 4 of 4 (package and sample application), last of a stack of four.

</details>
