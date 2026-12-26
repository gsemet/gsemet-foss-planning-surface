## Summary

The dependency audit skipped development dependencies, yet 73 packages bundled into the extension are marked as development dependencies in the lock file, so an advisory on one of them went unreported. The audit now covers every npm package whose code ships in the VSIX, the embed package or the Copilot canvas plugin.

This builds on the previous change, which patches the shipped `nanoid`.

## Deliverables

`just audit` keeps its two commands and adds a step that builds the three artifacts, lists what each one bundles from the build's own metafiles, and compares the lists with the full `npm audit`.

```mermaid
flowchart LR
  A[esbuild.mjs] --> L[shipped package lists]
  B[embed-package.mjs] --> L
  C[copilot-canvas.mjs] --> L
  L --> J[audit-shipped.mjs]
  N[npm audit --json] --> J
  E[audit-exceptions.json] --> J
```

| Advisory on | Result |
| --- | --- |
| a shipped version, high or critical | fails, recorded or not |
| a shipped version, below high | printed |
| a recorded package that does not ship, new, high or critical | fails |
| a recorded package that changed version, or now ships | fails until the record is corrected |

A record names one advisory, one package version and why it does not ship. Five advisories are recorded today, on `lodash-es` 4.17.21, `minimatch` 10.2.6 and `katex` 0.16.47; none of these versions ships.

## Changes

- `scripts/shipped-list.mjs`, used by the three build scripts: each writes the list of what it bundles under `out/reports/`. A JavaScript file that no recorded build accounts for is an error.
- `scripts/audit-shipped.mjs`: runs the three builds from a clean `out/bundle` and judges the advisories.
- `scripts/audit-exceptions.json`: the recorded advisories.
- `semver` is declared as a development dependency, at the version the lock file already held.
- Requirements, `CONTRIBUTING.md` (what to do when the audit fails), `docs/how-we-test.md` and `justfile` comments.

## Impacts

No visual change: build and CI tooling only. The VSIX, the embed package and the canvas plugin hold the same file names as before.

`just audit`, and so `just ci-static` and `just preflight`, now build the artifacts and take longer.

With the `nanoid` override removed, the audit fails (excerpt):

```text
audit of what ships: failed
  high advisory GHSA-28wg-ghj8-5hjv (...) on nanoid@3.3.3, which ships in the VSIX, embed package, Copilot canvas plugin
  high advisory GHSA-2v37-7h3g-55p8 (...) on nanoid@3.3.3, which ships in the VSIX, embed package, Copilot canvas plugin
  high advisory GHSA-xwg4-73v4-xw9w (...) on nanoid@3.3.3, which ships in the VSIX, embed package, Copilot canvas plugin
```

At the head, on Windows, starting without `out/bundle`: `VSIX 273 packages, embed package 281 packages, Copilot canvas plugin 283 packages`, the five recorded advisories printed, `audit of what ships: passed`.

## Known gaps

- The vendored draw.io viewer is unknown to npm, so this audit does not cover it.
- No check downloads the vendored files again from upstream.
- The `npm-check-updates` used by `just update` is not pinned.
- The Claude Code and Codex plugin catalogs serve `main`.
- Code a package pre-bundled inside its own `dist` carries no package name in the build, so no list can show it.

## Blast radius

`scripts/` build steps and the `static` CI job; a plain revert restores the previous audit. A new advisory published upstream can now turn `static` red without a commit here.

Grade: 2

## Test plan

- [ ] New or changed tests (they fail on the previous code)
- [ ] Requirements: SwRS updated or added, markers in code and tests, `just requirements-update`
- [ ] Changelog: no user-facing change
- [ ] Local gates:
- [ ] Review
- [ ] CI green
