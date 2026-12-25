# Supply chain: the audit covers every shipped package

## Goal

`just audit`, and so the CI, covers every npm package whose code ships in the VSIX, in the embed package or in the Copilot canvas plugin, including packages listed as development dependencies. An advisory on a package that does not ship can be recorded with its proof, and that record never hides a new high or critical advisory.

The user of the extension sees no difference.

This is the second half of a split. It starts once the first half, `vendor-pins-visible-env-ignored-nanoid-fixed` (`pins-env`), is merged: that change fixes the shipped `nanoid`, without which this audit would fail on its first day.

## State today

Read and measured on 2026-12-25 at `main` `c1884361`, before `pins-env`.

`just audit` runs `npm audit --omit=dev --audit-level=high`, on the project and on `examples/embed-vite`. It skips development dependencies, but 73 of the bundled packages are marked `dev` in the lock file. Most come through `@excalidraw/excalidraw`.

| What ships | npm packages bundled, by name and version (the vendored draw.io viewer counted as one) |
| --- | --- |
| VSIX | 274 |
| Embed package | 282 |
| Copilot canvas plugin | 284: those of the embed package, plus `devlop` 1.1.0 and `js-yaml` 4.3.2 |

The full `npm audit` reports 15 affected packages, 9 of them high. They come from 9 advisories on 5 packages. The other 10 packages are listed only because they depend on one of those.

| Package and version | Advisories | Ships |
| --- | --- | --- |
| `nanoid` 3.3.3, under `@excalidraw/excalidraw` | GHSA-mwcw-c2x4-8c55 (moderate), GHSA-28wg-ghj8-5hjv, GHSA-2v37-7h3g-55p8, GHSA-xwg4-73v4-xw9w (high) | **yes**, in all three |
| `nanoid` 4.0.2, under `@excalidraw/mermaid-to-excalidraw` | the same four | no |
| `lodash-es` 4.17.21, under `langium` | GHSA-r5fr-rjxr-66jc (high), GHSA-xxjr-mmjv-4gpg (moderate) | no |
| `minimatch` 10.2.6 | GHSA-g3hv-75wg-m249, GHSA-c859-jr93-m5j4 (moderate) | no |
| `katex` 0.16.47, under `@excalidraw/mermaid-to-excalidraw` | GHSA-238p-pmpm-9mq7 (low) | no |

`pins-env` removes the `nanoid` advisories with an override. The five others remain.

## What changes

### 1. The lists of shipped packages (the build)

The build gives three lists, each with the name and version of every npm package whose code is in the output. `bundledPackages` in `scripts/embed-page-assets.mjs` already computes this from an esbuild metafile.

- **VSIX:** every build of `esbuild.mjs` whose output ships. The extension, the render worker, the lazy Shiki and KaTeX files and the split Mermaid build produce no metafile today, so they need one.
- **Embed package:** the host bundle, the render worker and the page assets. `buildPackage` in `scripts/embed-package.mjs` already gathers them, from the host's metafile and the `out/embed/page/*.packages.json` lists.
- **Copilot canvas plugin:** the host bundle, the browser bundle and the same page assets. `scripts/copilot-canvas.mjs` already has both metafiles and builds the list for its notices.

Rules for all three:

- A package counts by name **and version**: `lodash-es` 4.18.1 ships while 4.17.21 does not.
- A JavaScript file that the build of the head writes for one of the three, and that no recorded build accounts for, is an error that names the file. A bundle added later therefore cannot escape the audit. `drawioPreview.js` is assembled from parts, whose metafiles count.
- That rule looks only at the files this build writes. Files left in `out/bundle` by an earlier build, such as old Mermaid chunks, never fail the audit and never enter a list: the result is that of a clean checkout. `buildBundles` in `test/security/builtPackage.test.ts` already runs the project's bundle step in an empty temporary folder.
- The lists are not part of anything that ships.

### 2. The audit (`just audit`, a new script in `scripts/`)

`just audit` keeps its two current commands and adds the audit of what ships. That step builds the lists from the current sources, so it never reads a missing or old one. It then compares them with the full `npm audit --json` of the project, development dependencies included.

There is one threshold for advisories everywhere: high and critical fail, lower ones are printed. A record whose advisory still applies, but whose version or proof is no longer right, fails whatever the severity of that advisory. A record is per package version; the watch on a recorded package is per package name.

| Case | Result |
| --- | --- |
| An advisory, high or critical, on a shipped package version | fails, whether or not it is recorded |
| An advisory below high on a shipped package version | printed, passes |
| A recorded advisory, on the recorded version, which does not ship | printed as recorded, passes |
| A new advisory, high or critical, on a recorded package that does not ship | fails |
| A new advisory below high on a recorded package that does not ship | printed, passes |
| A recorded advisory of any severity that still applies after the package changed version, and the new version does not ship | fails until the same pull request updates the record. Example: an update of `minimatch` to another affected version fails until its two records are updated, although both advisories are moderate |
| A record whose advisory still applies, but whose package version now ships | fails: its proof is false |
| An advisory of any severity on a package that neither ships nor has a record | printed, passes |
| A record that matches no advisory any more | printed, passes; the next pull request that touches the file removes it |
| An advisory whose range `semver` cannot read | fails, and names the advisory and the range; it is never skipped |
| The registry gives no usable answer | fails, and says that the audit did not run |

- Only a package's own advisories count, not those it is listed for through a dependency. In the npm report these are the `via` entries that are objects. One advisory can have several entries, one per range; each `range` is matched with the installed version.
- The comparison of a version with a range is done by `semver`, never by code of the script. It uses the options npm itself uses for advisories (`includePrerelease` and `loose`): by default, `semver` leaves an installed pre-release out of most ranges, and its advisory would be missed.
- `semver` becomes a declared development dependency, at the exact version the lock file already holds for it on the rebased base (7.8.6 at `c1884361`, where other development tools bring it in). This task allows that one addition (constitution, section 5). The declaration is the only change to `package.json` and `package-lock.json`.
- `npm audit` also exits with an error code when it finds advisories. The script tells that apart from a failed request by reading the JSON.
- A failure on an advisory names the advisory, its severity, its link, the package and version, and where it ships (VSIX, embed package, Copilot canvas plugin) or that it does not ship. A failure on a record names the record and what to correct.

### 3. The recorded exceptions

One JSON file next to the script, read by the audit. Each entry names one advisory, one package with its version, and the reason it does not ship. There is no wildcard and no entry for a whole package. The proof is the build's own lists, checked again at each run.

The first records are written from an audit run on the rebased base, not copied from the table above: other changes of the batch touch the same manifest and lock file (`release-split` takes `ovsx` out, CR-683 stacks Dependabot updates). Each advisory found then is fixed, if this task allows it, or recorded as not shipped.

On today's lock file with `nanoid` fixed, that gives five records: two for `lodash-es`, two for `minimatch`, one for `katex`. Their reasons:

- `lodash-es` and `katex`: these versions come only through `@excalidraw/mermaid-to-excalidraw`, which `scripts/excalidraw-bundle.mjs` replaces with an empty module.
- `minimatch`: only development tools use it (`@vscode/vsce`, `@stryker-mutator/core`).

Apart from the declaration of `semver` (section 2), this task allows no other dependency change. If a shipped package has a new high or critical advisory by then, the Driver reports it instead of upgrading on its own.

### 4. Requirements and documents

- A new SwRS for the audit of shipped packages, in the scope `delivery`, created with `okfreq new` and derived from `StRS-MDOKFSTUDIO-TRUST-006`, with its markers and a dated entry in `requirements/tiers/log.md`.
- The comment of the `audit` recipe in the `justfile`, and the comment of `ci-static` where it explains why the audit runs on Linux only: the audit now also builds.
- "Security tests" in `docs/how-we-test.md`, which speaks of an audit of the production dependencies.
- A short passage in `CONTRIBUTING.md` on what to do when the audit fails: fix first, record only what does not ship, update a record when its package changes version.
- `.agents/guidelines/ci.guidelines.md`, rule 11: the figures of `static` (see "CI").

## CI

No job is added. The audit still runs in the job `static` only, through `just ci-static checks`: `ubuntu-latest`, Node.js from `.nvmrc`, dependencies from `just dev-ci`, Git LFS files present, no earlier `out/bundle`, access to the npm registry. On a developer's machine, `just ci-static` and `just preflight` run it too, on Windows included.

The new step builds the bundles, so the job gets longer. It took 3.4 to 5.0 minutes in the last five runs on `main`, with a limit of 8. On a Windows machine the bundle step took 73 seconds and the canvas step 23; this says nothing about the CI runner, and only the pull request's own runs prove the duration.

Rule 11 of `.agents/guidelines/ci.guidelines.md` sets a job's limit at about twice its healthy duration, and forbids raising one to make a slow or flaky run pass. The `static` figures in that rule (median 3.4, maximum 4.6) and the job's limit are therefore restated from the pull request's runs, by the rule's own "about twice". When the limit changes, `.github/workflows/ci.yml` and the guideline change together, and the pull request gives the measured durations.

The job must be green on `main` at the merge. Advisories change without a commit, so the audit is run again on the rebased head just before the merge. A new advisory found then is handled as in section 3.

## Out of scope

The pull request names the first three:

- a check that downloads the vendored files again from upstream;
- the unpinned `npm-check-updates` of `just update`;
- the Claude Code and Codex plugin catalogs that serve `main`.

Also out: the visible vendor pins, the `.env` rules and the `nanoid` override, which are `pins-env`; the draw.io viewer, which is vendored and unknown to npm, so this audit does not cover it; and any dependency change other than the declaration of `semver`.

## Evidence

Checks on the lock file, the lists and the records read the repository's own files at the head under test. Prepared reports and lists serve only for cases those files cannot hold. C1 to C4 and C10 left with the split and are not reused; `pins-env` numbers its own points.

- **C5**: the three lists built at the head hold `@excalidraw/excalidraw` and a `nanoid` of at least 3.3.18 in the 3.x line. The list of the canvas plugin also holds `js-yaml`, which the two others do not. None holds a recorded package version.
- **C6**: for each of the three targets, a JavaScript file that the build writes and that no recorded build accounts for makes the list step fail and is named.
- **C7**: one test per row of the table in section 2, on prepared npm reports and lists. The set also has a package listed only through a dependency, two versions of one package of which one ships, one advisory with two ranges, an installed pre-release inside a range, and the changed-version row once with a moderate advisory and once with a high one.
- **C8**: with the real build and registry, and the `nanoid` override removed in a temporary copy (manifest, lock file and installed packages), the audit fails. It names `nanoid` 3.3.3, its high advisories and the three places it ships in. The pull request quotes the output.
- **C9**: `just audit` passes at the head, starting without `out/bundle`, on Linux and on Windows. The pull request quotes the output, with the recorded advisories.
- **C11**: the CI job `static` is green at the final head. The pull request gives its duration and that of the audit step, next to the job's limit. If the limit is no longer about twice the healthy duration, it is restated as "CI" says; if the added time is a wait and not the build, the wait is fixed and the limit stays.
- **C12**: `just requirements-lint` passes, and no existing assertion changes its intent. `test/build/test_workflows.py` and `test/build/test_embed_workflow.py` still find the two current audit commands.
- **C13**: with a leftover JavaScript file and an old Mermaid chunk placed in `out/bundle` before the run, `just audit` gives the same result and the same lists as in C9.
- **C14**: the change to the build does not change what ships: the VSIX, the embed package and the canvas plugin hold the same file names as before it, and none holds a package list or the records. The visual jobs, which run because `esbuild.mjs` changes, pass with no reference picture changed.
- **C15**: against the rebased base, the diff of `package.json` holds only the `semver` line in `devDependencies`, and the diff of `package-lock.json` holds only the same line in its root entry. The installed version of `semver` is the one the base already had, and `npm ci` accepts the pair.

## Questions for the Chief of Staff

None.
