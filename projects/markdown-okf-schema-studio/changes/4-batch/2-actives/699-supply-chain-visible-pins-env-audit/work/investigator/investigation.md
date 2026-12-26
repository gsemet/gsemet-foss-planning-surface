# CR-699 investigation

Smallest change: the three build scripts each write `out/reports/shipped/<target>.json` (JS files written, packages); a new `scripts/audit-shipped.mjs` removes `out/bundle` and the old records, runs the three builds, checks the folders against the records, runs the full `npm audit --json` and judges it with `semver` and `scripts/audit-exceptions.json`; `just audit` gains that one line.

open: none (no question for the user)
Risk "Tests that read `esbuild.mjs` as text": build-call count, literal entries, visual-scope closure.
Risk "Stale sentence in CONTRIBUTING.md": the nanoid paragraph says `just audit` does not report it.
Risk "Values derived from the `static` limit": ci.yml:70, rule 11 lines 54 and 58.
Risk "npm can drop dev dependencies": pass `--include=dev` and `--registry`.
Risk "The full embed script joins the audit": its own checks can now fail `just audit`.
Risk "Lists differ per target": name where it ships from each list.

## Files and entry points

- `esbuild.mjs`: add `metafile: true` to the four builds without one (extension, render worker, lazy, Mermaid); at the end write `vsix.json` from all shipped metafiles. Files = their JS outputs plus `out/bundle/drawioPreview.js` (parts: `drawioMetafiles`). `bundledPackages` comes from `embed-page-assets.mjs`, already imported from. The `out/test/bundle` build stays out.
- `scripts/embed-package.mjs` `buildPackage`: `embed.json` from `result.metafile.outputs` and the `packages` map it already builds.
- `scripts/copilot-canvas.mjs`: `canvas.json` from `host` and `browser` outputs and its `packages` map. Folder: `com.github.copilot/extensions/markdown-studio/build` (the committed `extension.mjs` is outside it).
- `out/reports/**` is already out of the VSIX (`.vscodeignore`); embed and canvas copy named folders only.
- New `scripts/audit-shipped.mjs` (pure exported judge and unaccounted-file check, plus the run) and the records JSON.
  - Removing `out/bundle` is what meets Q3 and C13: old chunks cannot be seen. The embed and canvas scripts already empty their folders.
  - In `out/embed/page`, also require a `.packages.json` beside every `.js` except `index.js` (a later asset cannot escape).
  - Spawn builds with `process.execPath`, `cwd` = root; find npm as `spawnNpm` does in `embed-package.mjs:340`.
  - Drop the `draw.io` pseudo-entry (not npm).
  - Installed versions of a name: every `package-lock.json` entry (`entry.name` or path tail), matched per `via` object `range`.
- `justfile:258` add `{{ node }} scripts/audit-shipped.mjs`; keep the recipe lines contiguous (`test_workflows.py:136`, `test_embed_workflow.py:46`). Comments at 257 and 547.
- `package.json` (between `react-dom` and `typescript`) and the lock root entry: `"semver": "7.8.6"` (installed 7.8.6, `dev`). Edit the two lines, then check with `npm ci`.
- Tests: `test/build/auditShipped.test.ts`, loading the `.mjs` as `embedPackageChecks.test.ts` does.
- SwRS (`okfreq new`, delivery, from TRUST-006; 050 and 051 are taken on this base), markers, `requirements/tiers/log.md`; `docs/how-we-test.md:118`; `CONTRIBUTING.md`; `ci.guidelines.md` rule 11.

## Checked on this head

- Prototype `work/scratch/lists.mjs` (builds in memory, `write:false`; worktree left clean; web host built with empty page assets): 273 / 281 / 283 packages plus draw.io, which is the specification's 274 / 282 / 284. Canvas minus embed: `devlop` 1.1.0, `js-yaml` 4.3.2. All three hold `nanoid` 3.3.20 and 5.1.16, `lodash-es` 4.18.1, `katex` 0.18.10 and 0.19.1, no `minimatch`. About 7 s of builds, warm, this machine; not the real step's duration.
- Full `npm audit --json`: 14 affected packages, 0 critical. Own advisories only on `katex` 0.16.47 (1), `lodash-es` 4.17.21 (2), `minimatch` 10.2.6 (2): the five records of the specification.

## Risks

### Tests that read `esbuild.mjs` as text
`test/build/visualScope.test.ts:90-200` counts 10 `build(` calls and the literal `entryPoints`/`outfile` strings; a new import in `esbuild.mjs` must be listed in `scripts/visual-scope-paths.txt`. `renderWorker.test.ts:176`, `package-contract.test.ts:338` and `diagReq.webview.requirements.test.ts:58` match the text too: add `metafile: true` after `outfile`, never between entry and outfile, and add no import.

### Stale sentence in CONTRIBUTING.md
About line 196 (from CR-695): "`just audit` skips development dependencies, Excalidraw among them, so it does not report this." It becomes false. Section 4 of the specification does not name it.

### Values derived from the `static` limit
`.github/workflows/ci.yml:70` `timeout-minutes: 8`; `ci.guidelines.md:54` "8 for `static`" and `:58` "`static` 3.4 / 4.6". A grep of `test/build` found no assertion on the 8.

### npm can drop dev dependencies
`NODE_ENV=production` or an `omit` setting would silently shrink the "full" report. Pass `--include=dev`. The recipe's `{{ npm }}` adds `--registry`; a spawned npm must add it itself. Accept a report only with `auditReportVersion` and `vulnerabilities`; anything else is "the audit did not run".

### The full embed script joins the audit
`node scripts/embed-package.mjs` also runs `tsc`, the eval allowlist, the licence notices and `npm pack`, and rewrites the `.tgz`. Accepted as the cost of judging the real build; building its host in memory instead would miss a bundle added later (C6).

### Lists differ per target
The embed list has 8 packages the VSIX lacks (`d3` family, `@chevrotain/cst-dts-gen` 13.2.0: the single-file Mermaid). Do not derive one list from another.

Not checked: code a package pre-bundled inside its own `dist` carries no name in a metafile, so no list can show it.

## Evidence plan

Kind: build and CI tooling. Nothing to see in the product; no screenshot (PR: "No visual change", with the reason).

- Before the first edit, on the base: keep the file name lists of the VSIX (`npm run package`, or `vsce ls`), the embed `.tgz` and the canvas build folder (C14); compare at the head.
- Before/after: `just audit` output at base (production dependencies only) and at head without `out/bundle` (recorded advisories printed), on Windows here and on Linux from the CI `static` log (C9). C13: repeat with a leftover `.js` and an old Mermaid chunk, compare the records.
- C5, C15: read the three records and the two diffs. C6, C7: unit tests on prepared folders, reports and lists.
- C8: copy the head into `out/c8/` in the worktree (ignored by git, shorter path than the CR folder), remove the override, update the lock, `npm ci`, run the audit, quote the output, delete the copy.
- C11: job and step durations from the pull request's runs; C12: `just requirements-lint`; visual jobs with no reference picture changed.

Cannot be shown before the PR exists: the CI duration. Cannot be produced on demand: a new live advisory (prepared reports only).
