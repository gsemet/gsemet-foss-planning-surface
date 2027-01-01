# Update vega to 6.4.6 and vega-interpreter to 2.3.6

## Goal

Charts are drawn with Vega 6.4.6 and vega-interpreter 2.3.6, the two updates of the closed Dependabot PR #917 that PR #921 did not carry (it stopped at 6.4.5 and 2.3.5). A reader sees the same charts as before.

One pull request, type `build`, in the running batch batch-16.

## The trap: the lock command needs a date

Vega 6.5.0 came out on 2026-12-31, with new releases of its sub-packages (`vega-util`, `vega-scale`, `vega-scenegraph` and others). Vega 6.4.6 accepts some of them by its `~` ranges. So a plain `npm install` today puts sub-packages of 6.5.0 under Vega 6.4.6, with some 30 copies of `vega-util` and two versions of `vega-scale` and `vega-scenegraph`.

Tried on a copy of `main` at e1b587186, with `test/page/modules/vegaChart.test.ts` and `test/page/chartCsp.test.ts` (48 tests):

| Lock | `out/bundle/vegaPreview.js` | Tests |
| --- | --- | --- |
| today, Vega 6.4.5 | 932,418 bytes | 48 pass |
| 6.4.6, plain `npm install` | 1,395,640 bytes | 23 fail: no chart is drawn |
| 6.4.6, with `--before=2026-12-30` | 939,970 bytes | 48 pass |

With the date, npm takes the Vega packages released together with 6.4.6: the same Vega versions as the lock of PR #917.

## What changes

### `package.json`

- `dependencies.vega`: `6.4.5` becomes `6.4.6`.
- `dependencies.vega-interpreter`: `2.3.5` becomes `2.3.6`.
- Both stay exact pins: `test/security/package-contract.test.ts` checks it. `vega-lite` stays at `6.5.0`, which accepts Vega `^6.4.0`.

### `package-lock.json`

- Updated on the existing lock, never by hand and not with `just update`, which would move many other packages:

  `fnm exec -- npm install --package-lock-only --ignore-scripts --before=2026-12-30 --registry https://registry.npmjs.org/`

- Expected difference, tried on a copy: 29 packages move, each by one patch, and nothing is added or removed. They are `vega` (6.4.6), `vega-interpreter` (2.3.6), `vega-canvas` (2.0.2), `vega-crossfilter` (5.1.8), `vega-dataflow` (6.1.8), `vega-encode` (5.2.6), `vega-expression` (6.2.6), `vega-force` (5.1.7), `vega-format` (2.1.7), `vega-functions` (6.2.6), `vega-geo` (5.1.7), `vega-hierarchy` (5.1.7), `vega-label` (2.1.8), `vega-loader` (5.1.7), `vega-parser` (7.1.7), `vega-projection` (2.1.7), `vega-regression` (2.1.8), `vega-runtime` (7.1.7), `vega-scale` (8.1.7), `vega-scenegraph` (5.3.5), `vega-selections` (6.1.9), `vega-time` (3.3.5), `vega-transforms` (5.2.7), `vega-typings` (2.3.5), `vega-util` (2.1.7), `vega-view` (6.2.5), `vega-view-transforms` (5.2.6), `vega-voronoi` (5.1.7) and `vega-wordcloud` (5.1.7).
- After a rebase that conflicts in the lock, take the lock of the new base and run the same command, with its date, again. Tried on top of the npm changes of CR-758 (katex, lodash-es, minimatch): only Vega packages move. In the other order, a plain `npm install` on a lock that already holds this update changes nothing.

### `CHANGELOG.md`

- Under `## Unreleased`, one line: `- chore: Vega charts are now rendered with Vega 6.4.6 and vega-interpreter 2.3.6`, ending with the change request reference that "CHANGELOG line" of `.agents/guidelines/pull-request.guidelines.md` asks for.

### What does not change

- No file of `src/`, no test, no reference picture, no requirement, no page of `docs/user/` and no example of the writing skill. If a test fails with the lock above, the cause is found and reported; no test is skipped, removed or weakened.
- One difference in the drawn SVG, seen on a bar chart: the inner groups that carry `role="graphics-object"` now carry `role="graphics-object group"`, a fallback for screen readers. Nothing visible changes. The pull request body says it.

## Decisions of the owner

- No grill question was asked. The owner's words: "Fini les CR, les dependabot etc fini tout".
- Destination: the running batch batch-16.
- Behaviour follows what the shipped product already does elsewhere; a point that needs a product decision is an open question.
- From the request: the change comes after 1.19.0, and PR #917 stays closed.

## Out of scope

- Vega 6.5.0, vega-interpreter 2.3.7 and vega-lite 6.6.0 (question 1).
- The other packages of PR #917 (katex, `@stryker-mutator/core`, ajv): PR #921 carried them. The packages of CR-758 and the okf-schema pin have their own change requests.
- `.github/dependabot.yml` and a guard against several copies of a Vega package.

## Evidence

- **C1**: `package.json` at the head holds `"vega": "6.4.6"`, `"vega-interpreter": "2.3.6"` and `"vega-lite": "6.5.0"`.
- **C2**: the difference of `package-lock.json` with the base holds only the 29 packages listed above, at those versions. Any other package that moved is named with its reason.
- **C3**: the lock at the head holds one copy of each Vega package: no path of the form `node_modules/vega…/node_modules/vega…` in `package-lock.json`.
- **C4**: after `npm ci`, the bundle built at the head (`out/bundle/vegaPreview.js`) is about 940 kB. A size near 1.4 MB means mixed versions.
- **C5**: the chart tests pass with no change to them: `vegaChart`, `vegaPreview`, `chartError`, `chartTooltip` and `chartActions` in `test/page/modules/`, `chartCsp`, `diagramFileExport` and `htmlExportRemote` in `test/page/`, `test/session/diagReq.chart.requirements.test.ts` and `test/core/render/chartRendering.test.ts`. They cover the drawing with no `eval` and no network, the hover box, the theme change and the HTML export. Tried on a copy: 79 tests passed.
- **C6**: `just check` passes on the rebased head.
- **C7**: `just audit` passes.
- **C8**: the pull request CI is green at the head commit, with its visual jobs, which run because `package.json` is in `scripts/visual-scope-paths.txt`. A chart picture that changes is shown in the pull request, not silently accepted.
- **C9**: the jobs in a real VS Code window are green on the branch (`gh workflow run ci.yml --ref <branch> -f heavy=true`), since a package that ships changes.

## Questions for the Site Manager

None blocks the work. Without an answer, this change stays at the versions of its title.

1. Should this change go straight to the releases of 2026-12-31, Vega 6.5.0 with vega-interpreter 2.3.7? They need `vega-lite` 6.6.0 with them, so that one copy of `vega-util` remains. Tried on a copy: the same 48 tests pass and the bundle is 945,870 bytes. Vega 6.5.0 is a minor release that changes behaviour: in an expression, `event` is read-only and no longer gives `event.target`, and `screen()` returns a plain copy. A later update would otherwise bring them.
2. "After 1.19.0": tag v1.19.0 is on `main` and its GitHub release is published, but the last Release VSIX run on `main` (53119946121, 2027-01-01) ended in failure. Does the merge of this change wait until that run is settled?
