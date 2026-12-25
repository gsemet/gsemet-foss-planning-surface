# Supply chain: visible vendor pins, ignored .env, audit of what ships

## Goal

A reviewer sees every change to the pins of `vendor/`. A `.env` file cannot be committed or packaged by accident. The CI audit covers every npm package whose code ships in the VSIX or in the embed package, including those listed as development dependencies.

The user of the extension sees no difference.

## State today

Read and measured on 2026-12-25 at `main` `ac9561e8`.

- `.gitattributes` marks all of `vendor/**` as `-diff`, so `vendor/drawio/SOURCE.json` and `vendor/gitleaks/SOURCE.json` show as binary files in a pull request.
- `justfile` loads `.env`. Neither `.gitignore` nor `.vscodeignore` names it. No `.env` file is tracked.
- `just audit` runs `npm audit --omit=dev --audit-level=high`, on the project and on `examples/embed-vite`. It skips development dependencies, but 75 of the packages bundled in the VSIX or the embed package are marked `dev` in the lock file. Most come through `@excalidraw/excalidraw`.

The full `npm audit` reports 15 affected packages, 9 of them high. They come from 9 advisories on 5 packages; the other 10 are listed only because they depend on one of those. Compared with the packages esbuild puts in the bundles:

| Package and version | Advisories | Ships |
| --- | --- | --- |
| `nanoid` 3.3.3, under `@excalidraw/excalidraw` | GHSA-mwcw-c2x4-8c55 (moderate), GHSA-28wg-ghj8-5hjv, GHSA-2v37-7h3g-55p8, GHSA-xwg4-73v4-xw9w (high) | **yes**, in both |
| `nanoid` 4.0.2, under `@excalidraw/mermaid-to-excalidraw` | the same four | no |
| `lodash-es` 4.17.21, under `langium` | GHSA-r5fr-rjxr-66jc (high), GHSA-xxjr-mmjv-4gpg (moderate) | no |
| `minimatch` 10.2.6 | GHSA-g3hv-75wg-m249, GHSA-c859-jr93-m5j4 (moderate) | no |
| `katex` 0.16.47, under `@excalidraw/mermaid-to-excalidraw` | GHSA-238p-pmpm-9mq7 (low) | no |

`nanoid` 3.3.3 must therefore be fixed: it cannot be recorded as not shipped.

## What changes

### 1. Vendor pins (`.gitattributes`)

- `vendor/**` keeps `-text` (the upstream bytes are not converted) and `linguist-vendored`, and loses `-diff`.
- Only the large minified files stay `-diff`: `vendor/drawio/stencils.min.js` and `vendor/drawio/viewer-static.min.js`.
- The other files show as text: both `SOURCE.json`, both `LICENSE` and `vendor/gitleaks/gitleaks.toml`.
- The comment above the rule says this. No file of `vendor/` changes.

### 2. `.env` (`.gitignore`, `.vscodeignore`)

- `.gitignore` ignores `.env` and `.env.*`, in every folder.
- `.vscodeignore` leaves the same names out of the VSIX, in every folder. Its patterns are matched against the whole path, so a nested file needs `**/`.
- There is no negated rule. An example file, if one is ever wanted, takes a name the rule lets through, such as `example.env`. This change adds none.

### 3. The shipped `nanoid` (`package.json`, `package-lock.json`)

Add an npm override, scoped to `@excalidraw/excalidraw`, that gives `nanoid` 3.3.18 or later in the 3.x line. This task allows that override and the lock entries it changes, and no other dependency change.

Tried in a temporary copy: the scoped override moves both nested copies to 3.3.20, changes nothing else in the lock file, and removes the four `nanoid` advisories. The five others remain, none on a shipped package.

### 4. The list of shipped packages (the build)

- The build produces one list for the VSIX and one for the embed package, with the name and version of each npm package. `bundledPackages` in `scripts/embed-page-assets.mjs` already computes this from an esbuild metafile.
- **VSIX:** every build of `esbuild.mjs` whose output ships. The extension, the render worker, the lazy Shiki and KaTeX files and the split Mermaid build produce no metafile today, so they need one.
- **Embed package:** the host bundle, the render worker and the page assets. `buildPackage` in `scripts/embed-package.mjs` already gathers the host bundle and the `out/embed/page/*.packages.json` lists.
- A package counts by name **and version**: `lodash-es` 4.18.1 is a production dependency while 4.17.21 is a development one.
- A JavaScript file of `out/bundle` that no recorded build accounts for is an error, so a bundle added later cannot escape the audit. `drawioPreview.js` is assembled from its parts, whose metafiles count.
- The lists are written outside `out/bundle`, so they do not ship.

### 5. The audit (`just audit`, a new script in `scripts/`)

`just audit` keeps its two current commands and adds the audit of what ships. That step builds the lists from the current sources, so it never reads a missing or old one, then compares them with the full `npm audit --json`, development dependencies included.

| Case | Result |
| --- | --- |
| An advisory, high or critical, on a shipped package | fails, whether or not it is recorded |
| A recorded advisory on a package version that does not ship | passes, and is printed as recorded |
| A new advisory, high or critical, on a package that has a record | fails |
| A record whose package version is in a shipped list | fails: its proof is false |
| Any other advisory (package neither shipped nor recorded, or below high) | printed, passes |
| A record that matches no advisory any more | printed, passes |
| The registry gives no usable answer | fails, and says that the audit did not run |

- Only a package's own advisories count, not those it is listed for through a dependency. In the npm report these are the `via` entries that are objects, matched by `range` with the installed version.
- `npm audit` also exits with an error code when it finds advisories. The script tells that apart from a failed request by reading the JSON.
- A failure names the advisory, its severity, its link, the package and version, and the package it ships in (VSIX, embed package or both).

### 6. The recorded exceptions

One JSON file next to the script, read by the audit. Each entry names one advisory, one package with its version, and the reason it does not ship. There is no wildcard and no entry for a whole package. The proof is the build's own list, checked again at each run.

It starts with the five advisories left after the override: two for `lodash-es`, two for `minimatch`, one for `katex`. The reasons:

- `lodash-es` and `katex`: they come only through `@excalidraw/mermaid-to-excalidraw`, which `scripts/excalidraw-bundle.mjs` replaces with an empty module.
- `minimatch`: only development tools use it (`@vscode/vsce`, `@stryker-mutator/core`).

### 7. Requirements and documents

- A new SwRS for the audit of shipped packages, created with `okfreq new` and derived from `StRS-MDOKFSTUDIO-TRUST-006`.
- `SwRS-MDOKFSTUDIO-DELIV-031`: scenarios S3 and S4 gain the `.env` patterns.
- The visible vendor pins get their SwRS or scenario, as `requirements/guidelines/project.guidelines.md` asks.
- The comment of the `audit` recipe, "Security tests" in `docs/how-we-test.md`, and a short passage in `CONTRIBUTING.md` on what to do when the audit fails: fix first, record only what does not ship.
- "Dependency overrides" in `CONTRIBUTING.md` gains the `nanoid` override, with its reason and when to remove it.

## CI

No job is added. The audit still runs in the job `static` only, through `just ci-static checks`: `ubuntu-latest`, Node.js from `.nvmrc`, dependencies from `just dev-ci`, Git LFS files present, no earlier `out/`, access to the npm registry.

The new step builds the bundles there, so the job gets longer. Its limit is 8 minutes, and it took 3.4 minutes (median) and 4.6 (maximum) in the runs recorded in `.agents/guidelines/ci.guidelines.md`. The limit is not raised. Only the first CI run can prove the duration.

The job must be green on `main` at the merge. Advisories change without a commit, so the audit is run again on the rebased head just before the merge. A new advisory found then is handled as above.

## Out of scope

The pull request names the first three:

- a check that downloads the vendored files again from upstream;
- the unpinned `npm-check-updates` of `just update`;
- the Claude Code and Codex plugin catalogs that serve `main`.

Also unchanged: the draw.io viewer, which is vendored and unknown to npm, so this audit does not cover it; and any upgrade other than `nanoid`.

## Evidence

Checks on `.gitattributes`, `.gitignore`, `.vscodeignore`, the lock file and the exceptions read the repository's own files at the head under test. Prepared reports and lists serve only for cases those files cannot hold.

- **C1**: `git check-attr diff` on every tracked file of `vendor/` gives `unset` for the two minified files and only for them; `text` stays `unset` for all. The test fails on the code before this change.
- **C2**: in a temporary repository with the project's `.gitattributes`, a changed `SOURCE.json` gives a text diff with its old and new lines, and a changed `.min.js` gives a binary one.
- **C3**: with the project's `.gitignore` alone, without the machine's own excludes, git ignores `.env`, `.env.local` and `examples/embed-vite/.env`, and does not ignore `example.env`. The test fails on the code before this change.
- **C4**: the packaging tool's file listing, with the project's `.vscodeignore`, leaves out `.env` and `.env.local` at the root and in a folder that ships. The contract test in `test/security/package-contract.test.ts` fails when a pattern is removed.
- **C5**: the lists built at the head hold `@excalidraw/excalidraw` and a `nanoid` of at least 3.3.18, for the VSIX and for the embed package. They hold none of the recorded package versions.
- **C6**: a JavaScript file in `out/bundle` that no recorded build accounts for makes the list step fail and is named.
- **C7**: one test per row of the table in section 5, on prepared npm reports and lists. It includes a package listed only through a dependency, and two versions of one package of which one ships.
- **C8**: with the real build and registry, and the override removed in a temporary copy, the audit fails and names `nanoid` 3.3.3 and its high advisories. The pull request quotes the output.
- **C9**: `just audit` passes at the head, starting without `out/`. The pull request quotes the output, with the five recorded advisories.
- **C10**: the Excalidraw tests and the visual jobs pass with no reference picture changed.
- **C11**: the CI job `static` is green at the final head within its 8 minutes. The pull request gives its duration and that of the audit step.
- **C12**: `just requirements-lint` passes, and no existing assertion changes its intent. `test/build/test_workflows.py` and `test/build/test_embed_workflow.py` still find the two current audit commands.

## Questions for the Chief of Staff

Each one says what this specification assumes until answered.

1. **Which severity fails the audit of shipped packages?** Assumed: high and critical, as `just audit` does today. A moderate advisory on a shipped package would be printed only. Nothing shipped has one after the override, so a stricter level would also pass today.
2. **Should a new high advisory on a development tool that does not ship and has no record fail the CI?** Assumed: no, it is printed, since the answers limit the audit to what ships. As a result, a package with a record is watched more strictly than one without.
3. **Should a record that matches no advisory any more fail the audit?** Assumed: no, it is printed, so that a change in the registry alone does not turn pull requests red. The gitleaks allowances do fail in that case.
4. **Should the Copilot canvas plugin be audited too?** It also ships bundled npm code, but the answers name only the VSIX and the embed package. Assumed: no. It bundles two packages that the others do not, `devlop` 1.1.0 and `js-yaml` 4.3.2, with no advisory today.
