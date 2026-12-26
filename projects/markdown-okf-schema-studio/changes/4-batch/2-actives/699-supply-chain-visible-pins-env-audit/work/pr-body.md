## Summary

The dependency audit skipped development dependencies, yet 73 packages bundled into the extension are marked as development dependencies in the lock file, so an advisory on one of them went unreported. The audit now covers every npm package whose code ships in the VSIX, the embed package or the Copilot canvas plugin.

This builds on #833, which patches the shipped `nanoid`.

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
- `scripts/visual-scope-paths.txt` names the new list script, so the visual jobs run when it changes.
- `semver` is declared as a development dependency, at the version the lock file already held.
- Requirements, `CONTRIBUTING.md` (what to do when the audit fails), `docs/how-we-test.md` and `justfile` comments.

## Impacts

No visual change: build and CI tooling only. The VSIX, the embed package and the canvas plugin hold the same file names as before.

`just audit`, and so `just ci-static` and `just preflight`, now build the artifacts and take longer. In CI, the `static` job took 3 min 3 s with about 8 s for the audit (at `a5604ca`), and 3 min 23 s at `f8b0fb6`, so its limit stays at 8 minutes; the CI guideline records the figure.

At `f8b0fb6`, with the `nanoid` override removed (in a temporary copy), the audit fails (excerpt):

```text
audit of what ships: failed
  high advisory GHSA-28wg-ghj8-5hjv (...) on nanoid@3.3.3, which ships in the VSIX, embed package, Copilot canvas plugin
  high advisory GHSA-2v37-7h3g-55p8 (...) on nanoid@3.3.3, which ships in the VSIX, embed package, Copilot canvas plugin
  high advisory GHSA-xwg4-73v4-xw9w (...) on nanoid@3.3.3, which ships in the VSIX, embed package, Copilot canvas plugin
```

At `a5604ca`, on Windows, starting without `out/bundle`, `just audit` passes (excerpt, advisory titles, links and reasons cut):

```text
audit of what ships: VSIX 273 packages, embed package 281 packages, Copilot canvas plugin 283 packages
  low advisory GHSA-238p-pmpm-9mq7 on katex@0.16.47, which does not ship, recorded
  high advisory GHSA-r5fr-rjxr-66jc on lodash-es@4.17.21, which does not ship, recorded
  moderate advisory GHSA-xxjr-mmjv-4gpg on lodash-es@4.17.21, which does not ship, recorded
  moderate advisory GHSA-c859-jr93-m5j4 on minimatch@10.2.6, which does not ship, recorded
  moderate advisory GHSA-g3hv-75wg-m249 on minimatch@10.2.6, which does not ship, recorded
audit of what ships: passed
```

## Autonomous decisions

- An advisory on a package that neither ships nor has a record is printed and does not fail, even when high: the audit is about what ships.
- A record that matches no advisory any more is printed and does not fail, so that a change in the registry alone does not turn CI red.
- A record whose version or proof is no longer right fails whatever the severity of its advisory.
- The Copilot canvas plugin is audited too, from its own build list, because it ships bundled npm code.
- `semver` is added as a development dependency, so that the audit does not compare versions with code of its own.

## Human decisions

- One threshold everywhere: high and critical advisories fail, lower ones are printed.
- A record is per package version: when a recorded package changes version and its advisory still applies, the audit fails until the record is updated.
- Files left by an earlier build never change the result: the audit judges only what the build of the current sources produces.

## Known gaps

- The vendored draw.io viewer is unknown to npm, so this audit does not cover it.
- No check downloads the vendored files again from upstream.
- The `npm-check-updates` used by `just update` is not pinned.
- The Claude Code and Codex plugin catalogs serve `main`.
- Code a package pre-bundled inside its own `dist` carries no package name in the build, so no list can show it.

## Blast radius

The build scripts (`esbuild.mjs`, `scripts/`) and the `static` CI job; a plain revert restores the previous audit. A new advisory published upstream can now turn `static` red without a commit here.

Grade: 2

## Test plan

- [x] New or changed tests (they fail on the previous code): `test/build/auditShipped.test.ts`, `test/embed/shippedLists.test.ts`
- [x] Requirements: `SwRS-MDOKFSTUDIO-DELIV-052` added (`scripts/audit-shipped.mjs`, `test/build/auditShipped.test.ts`), markers in code and tests, `just requirements-update`
- [x] Changelog: no user-facing change
- [x] Local gates: at `a5604ca`, `just audit` passed, `pytest test/build` 1026 passed, `just requirements-ids-check` passed, `just check` passed every step but `unit`, where one page test timed out on an older race unrelated to this change; `just unit` run again: 8623 passed, 0 failed
- [x] Review: approved at `f8b0fb6` (first approval at `a5604ca`, carried from `f1423db`)
- [x] CI green: at f8b0fb6
