## Summary

A web application (React and Vite, or an Electron app) could not install the Studio and use it
like a text editor. This last part of the embedding work packages what the earlier parts built as
one installable file, releases it with every version of the extension, and adds a sample Vite
application that proves the whole request in Chromium, under the desktop application's CSP and
without CORS.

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
- The release workflow builds the package and attaches the `.tgz` to the GitHub release (not
  published to the npm registry); the security scan also scans the unpacked `.tgz` for leaked
  credentials.

## Changes

- `scripts/embed-package.mjs`, npm `package:embed`, `just package-embed`, `just embed-api-check`.
- `scripts/release_notes.py` (the "Embedding API" rule), `.github/workflows/release.yml`,
  `scripts/gitleaks_scan.py` and `just security-scan`; tests in `test/build/`.
- `.vscodeignore`: `docs/embed/**` and `examples/**` stay out of the VSIX.
- Release documentation: `CONTRIBUTING.md` ("How to Release") and the release-process guideline.

## Impacts

No visual change. The extension and its VSIX are unchanged.

## Blast radius

Grade: 3. It touches the release workflow, the CI scan and a new public package, so a release
could fail at the packaging step; the previous release steps are unchanged and a revert restores
them.

## Test plan

- [ ] New or changed tests (they fail on the previous code): `test/build/test_release.py`,
      `test/build/test_workflows.py`, the gitleaks tests
- [ ] Requirements: SwRS updated or added, markers in code and tests, `just requirements-update`
- [ ] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`
- [ ] Local gates:
- [ ] Review
- [ ] CI green

<details>
<summary>Internal references</summary>

Embeddable Studio, part 4 of 4 (package and sample application). This body describes the round in
progress; the sample application and its end-to-end proof follow in later commits of this PR.

</details>
