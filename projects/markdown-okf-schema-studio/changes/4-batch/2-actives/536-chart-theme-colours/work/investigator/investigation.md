# Investigation CR-536: charts and diagrams take the theme's colours

Worktree `batch-11-CR-536` is at `e7e1ec1d` (CR-533, one commit above `0e7bcf5f`). That commit touches
only `pyproject.toml`, `uv.lock` and `requirements/tiers/log.md`: `git diff 0e7bcf5f HEAD -- src test skills`
is empty. Everything the spec says about `src/`, `test/` and `skills/` therefore holds as written.
Checks below were read from the worktree; nothing was compiled, built or run except the commands marked "ran".

## 1. The spec's claims against the worktree

Held (read in the files):

- `vegaChart.ts`: `vegaMarkColours` at 35-44; `range: { category: categories, ordinal: { scheme: "blues" } }`
  at line 109; `LIGHT_CATEGORIES`/`DARK_CATEGORIES` at 27-28; `ChartTheme` interface in this file.
- `chartTheme.ts` (38 lines): `chartThemeFrom(read, backgroundColor, fontSize)`, fallbacks `#1f1f1f`/`#e6e6e6`,
  accent `#2f6db5`/`#6aa7e8`, dark = luminance < 0.18, transparent counts as light.
- `mermaidPreview.ts`: theme variables 72-82, `themeKey` 83, `initialize` 87-94, `diagramKey(themeVariables, source)` 115,
  data-URL line 135, `showImage` 98-105 (CR-528 will touch it). `normalizeSvgForDataImage` 42-44.
- Mermaid 12.2.0, Vega 6.4.0, Vega-Lite 6.5.0 installed. File names in `mermaid.core/` all exist
  (`sankeyDiagram-SY24JHO5`, `diagram-CBK3MWTC`, `chunk-UHW7PFBP`, `chunk-DSNLSHJZ`, mindmap/timeline/kanban/`diagram-RJA3I4VV`).
  Sankey: inline `mix-blend-mode: multiply` at line 725, CSS at 789-790, `stop-color` at 729-730, `aria-roledescription`
  at `mermaid.core.mjs:883`. Treemap: `fill-opacity` 0.6 at 326, 0.3 at 410 as attributes. Mermaid base theme re-applies
  given variables (`chunk-DSNLSHJZ` `calculate()`, 552-564).
- `exportSnapshot.ts` has `localizeChartReferences` (59, called at 79).
- Entry harness (`test/page/modules/entryHarness.ts:104`) gives `getComputedStyle()` a `backgroundColor` read through the
  same `read` callback as `computedStyle("background-color")`, so `bodyBackground` works in the Mermaid entry test; a
  dark test sets `"background-color"` to `rgb(30, 30, 30)` in the callback.
- `DIAG-005/009/123/128` are all `req_lifecycle: proposed`: no approved SwRS changes, no owner agreement to record.
  (DIAG-001 and DIAG-006 are untouched.)

Moved or wrong (small):

1. "`chartConfig` (line 109)": `chartConfig` starts at line 53; line 109 is the `range:` line. The `categories` code
   to extract is line 54.
2. The mermaid stand-in in `mermaidPreviewEntry.test.ts` has `initialize: () => {}`: the new "themeCSS and cScale* are
   passed" tests need the stand-in to record its argument (a change to the existing harness, not only new cases).
3. DIAG-123 S1 and DIAG-128 S1 are prose GIVEN/WHEN/THEN paragraphs, **not tables**. The spec and the shared-files
   table speak of "rows" (CR-527 and CR-535 also add "rows" to DIAG-128 S1). Decide with CR-527/535 how to extend a
   prose scenario (a sentence per item, or turn it into a table once). DIAG-005 S1 and DIAG-009 S2 are prose or tables
   of their own; DIAG-005 S4 is a sentence listing four colours (`#f0f0f0, #1f1f1f, #808080, #ffffff`).
4. DIAG-005 has scenarios S1-S5 and a "Known issues" list but no S6/S7 yet: new S6 and S7 are added in the frontmatter
   `scenarios:` and as `### Scenario S6/S7` headings (ids are never reused). "Known issues into DIAG-005 S7 as a note" is
   the existing `### Known issues` bullet list or inside S7: pick one; the existing section is the natural place.

## 2. Smallest change (files and entry points)

No question for the user. As the spec, in this order (each step compiles on its own):

1. `src/page/modules/chartTheme.ts`: receive `ChartTheme` (+ `background`), the two palettes, `chartCategories`, `rampLow`,
   `contrastRatio`, `labelColourOn`, the colour parser. Drop `import type ... from "./vegaChart"` (a type cycle today).
2. `src/page/modules/vegaChart.ts`: import them; `range.heatmap`/`ramp`; muted `path`/`shape`/`rule` in `vegaMarkColours`.
3. New `src/page/modules/mermaidTheme.ts`: `mermaidThemeCss`, `repaintMermaidSvg`, `recolourSankey`,
   `recolourTreemapLabels`, `rewriteDefaultFills`, `blendNormal`, `mapTableau`, `browserSvgXml`.
4. `src/page/modules/mermaidPreview.ts`: `cScale0-11`/`cScalePeer`/`cScaleLabel`, `themeCSS`, the repaint at line 135,
   key `{ ...themeVariables, themeCSS }`.
5. `mermaidCache.ts`: doc comment only. `themeTokens.test.ts`: add `textLink-foreground`.
6. Skill: `references/examples.md` section, `SKILL.md` lines 43, 44, 151 in place (158 newlines = 159 by
   `split("\n")`, limit 160, so no line may be added), `writingSkill.test.ts` `FAMILIES` + no-colour test.
7. Requirements, CHANGELOG `## Unreleased` line (names mindmap, timeline, kanban, radar), `requirements/tiers/log.md`.

Tests: `vegaChart.test.ts`, new `chartTheme.test.ts` (none exists today: `chartThemeFrom` is tested in `vegaChart.test.ts`),
new `mermaidTheme.test.ts`, `mermaidPreviewEntry.test.ts`, `chartCsp.test.ts`, `writingSkill.test.ts`.

## 3. Risks

Values derived from what changes (found by searching the old value or what is computed from it):

- **Cache keys.** `vegaPreview.ts` keys on `JSON.stringify(theme)`: the new `background` field changes every Vega key
  once, which is intended (a redraw at first load only). Mermaid key = `{...themeVariables, themeCSS}`; `initializedTheme`
  compares `themeKey`, which must be computed from the same object including `themeCSS` (today `themeKey` is
  `JSON.stringify(themeVariables)`, so the code line 83 changes too, not only line 115).
- **Palettes.** `LIGHT_CATEGORIES`/`DARK_CATEGORIES` are referenced only in `vegaChart.ts` (grep of `src`/`test`);
  the hex values `#2f6db5`/`#6aa7e8` also appear as fallbacks in `chartTheme.ts` and in DIAG-123 prose; check
  `grep -rn "2f6db5\|6aa7e8" src test requirements skills` at code time.
- **Mermaid colours that change for non-listed diagrams.** `cScale*` are also read by mindmap, timeline, kanban and radar
  (accepted in the spec). The visual scenarios that show such diagrams (find by grepping the fixtures for `mindmap`,
  `timeline`, `kanban`, `radar`, `treemap`, `sankey`) are not re-captured locally on Windows; CI baseline only.
- **Visual export scenario (3).** `test/visual/drawnContent.ts` waits only for `.myst-mermaid-diagram` states before reading
  the page for the export. The fixture also holds Vega charts: the wait must also cover `.myst-vega-diagram`, or the
  exported file may hold an undrawn chart and the heatmap assertion flakes. A small test-support change the spec does not name.
- **Visual assertions are Python.** `contentAssertions` (`scenarios.ts:37`) are selector/count/text checks only. Luminance
  of treemap rects, Tableau10 absence and heatmap endpoints need a new `capture_chart_theme.py` check enabled by a new
  scenario flag (as `rawCopyChecks` -> `capture_raw_copy.py`), wired in `capture.py`, plus `scenarios.ts` type. The Mermaid
  figure is an `<img src="data:image/svg+xml...">`: decode it in the page (`fetch(src)`/`atob`, or decodeURIComponent of the
  data URL) before reading its fills.
- **File-size ratchet** (`just check-limits`): test files max 1500 lines. `scenarioDefinitions1.ts` is 1461: add only an
  import and one spread line there (the new file carries the scenarios). `chartCsp.test.ts` is 657: room.
  `scenarioIds.ts` (1016 lines) holds a description per id: each new id needs its entry.
- **Boundaries** (`check-boundaries`): the Mermaid bundle importing `chartTheme.ts` must not import `vegaChart.ts`
  (even the type import goes away with the move). `mermaidTheme.ts` creates `DOMParser` lazily because the Node harness
  loads the bundle with no such global (the spec says so; the vm sandbox has none).
- **Unused exports** (`check-exports`): every new export must be used by another module of `src/`, `test/` or
  `scripts/`; `rampLow`, `contrastRatio`, `labelColourOn` used by tests count.
- **Marker rules**: at most 3 IDs per marker block; `@implements_req SwRS-...-DIAG-005` on the new file and on `labelColourOn`.
- **Restricted Mode scenario (4)** is the first `trusted: false` visual scenario. Whether it draws is checked only in CI;
  the spec's stop rule applies (report, do not widen Restricted Mode).
- **CR-528 conflict** at `mermaidPreview.ts` line 135/140 and the four-way `SKILL.md` line 43 merge: spec flags both.

## 4. Questions only the user can answer

None.

## 5. Evidence plan

Kind of change: user-visible rendering (colours of Vega and Mermaid figures), a new module, requirement and skill updates.
The project's rules (`AGENTS.md`, constitution 3 and 4, CONTRIBUTING "Windows" and "Static scenarios", the lifecycle
guideline "Early heavy CI") rank above this plan.

### What runs locally on this Windows machine, and what only in CI

State of the worktree today: `node_modules` and `.venv` present, no `out/` (a compile is needed), Chromium 1248 in the
Playwright cache, and `playwright-core` is 1.64.1 which pins chromium 1248: the Node `chartCsp` tests should find it.
Ran: `uv run --no-sync --group requirements okfreq validate requirements --check-links --project-root .` works here
(W2 warnings only, as CR-533's log entry says). `just`, `fnm`, `uv`, Node 24.22.2 are on `PATH`. I did not run any
test, compile or `just` recipe.

| Done-when row | Proof | Runs on Windows locally? |
| --- | --- | --- |
| 1 heatmap/ramp ends | `test/page/modules/vegaChart.test.ts` (unit, Node); visual 1-2 | unit yes; visual no (CI) |
| 2 muted path/shape/rule | `vegaChart.test.ts`; visual (tree) | unit yes; visual no |
| 3 cScale from palette, treemap not near-black | `mermaidPreviewEntry.test.ts` (Node vm harness); `chartCsp.test.ts` (Chromium); visual 2 | harness yes; `chartCsp` yes if Chromium starts (see below); visual no |
| 4 label contrast >= 4.5 | `test/page/modules/chartTheme.test.ts` (Node) | yes |
| 5 Sankey palette, no multiply, CSP clean | `mermaidTheme.test.ts` (Node stub); `chartCsp.test.ts` | yes (Chromium part as above) |
| 6 redraw / no redraw | `mermaidPreviewEntry.test.ts` | yes |
| 7 HTML export parity | `chartCsp.test.ts` (export snapshot in Chromium); visual 3 | `chartCsp` yes; visual no |
| 8 Restricted Mode | visual 4 | no (CI only) |
| 9 skill examples, no colour, no new SKILL.md line | `test/core/render/writingSkill.test.ts` (Node) | yes |
| 10 requirements | `just requirements-lint` / `just requirements-update` | yes (slow, see section 6) |
| 11 author colours win | `chartCsp.test.ts` (treemap `classDef`), `vegaChart.test.ts`, `mermaidTheme.test.ts` | yes |
| 12 no `!important` in `themeCSS` | `mermaidTheme.test.ts` | yes |
| 13 `just preflight` | on Windows: static stage only; heavy jobs in CI | static yes |

Chromium notes:

- `chartCsp.test.ts` lives in `test/page/`, so it is inside the `test:unit` glob and runs in `just unit` and `just check`.
  Each case does `t.skip("no Chromium can start here ...")` when the launch fails: **a skip is not a pass**. The coder must
  read the spec report for the new cases and see them "ok", not "skipped". Mermaid cases use `runtime: "mermaid"`
  (`--allow-file-access-from-files`, `chartPage.ts:201`).
- The visual stage (`just ci-visual`, `npm run test:visual` = `visual:render` + `capture.py`) is Linux/macOS in CI;
  CONTRIBUTING "Windows" and the lifecycle guideline say the visual and real-VS-Code stages show up only in CI. No local
  screenshots of the scenarios; the screenshots come from the heavy CI run.
- `npm run visual:render` (Node, renders the static pages and generates `gen-*` fixtures) could be tried on Windows to
  check that the new generated fixture builds from `references/examples.md` and that the scenario is registered; I did not
  run it, so treat it as "to try" rather than "works".

### Commands

Compile once, then targeted Node tests while coding (PowerShell or sh from the worktree; `fnm exec` as the justfile does):

```
just compile
fnm exec -- node scripts/node-test.mjs unit out/test/page/modules/vegaChart.test.js out/test/page/modules/chartTheme.test.js out/test/page/modules/mermaidTheme.test.js out/test/page/modules/mermaidPreviewEntry.test.js out/test/core/preview/themeTokens.test.js out/test/core/render/writingSkill.test.js
fnm exec -- node scripts/node-test.mjs unit out/test/page/chartCsp.test.js
```

(`scripts/node-test.mjs <suite> <patterns>` adds `--import ./scripts/register-myst-patches.mjs`; paths are the compiled
output of the `.test.ts` files; `unit` has no compile step of its own.)

Fast gate, the project's rule: **`just check`** (the lifecycle guideline names it as "the project's fast gate"; it runs
`format compile check-min-vscode check-boundaries check-limits check-exports check-markers check-settings clip-kit-test unit
contracts security release-tests release-notes-check requirements-lint`). On Windows it needs Git for Windows `sh`,
`bash`, `cygpath` on `PATH`.

Long gate: **`just preflight`** (`clean format`, then `ci-static`; on Windows `ci-static` only, the other stages print
"skipped on Windows; CI runs them"). `ci-static` = `check-no-merge-commits <base>` + `just --unstable --fmt --check` +
`just check` + `just audit` (online npm audit) + `just sphinx-check` + `just requirements-report`.
The brief says no gate is configured in `chantier.yaml`: the long gate name is for the steering session to give.

Pre-push / early heavy CI (lifecycle guideline "Early heavy CI"): this CR's round-1 diff touches `test/visual/` and the
spec asks for visual scenarios, so the rule applies. In order: checkpoint commit of round 1 (explicit paths) -> rebase on the
base -> `just check` at the rebased head -> push without `just preflight` -> draft PR with a provisional body ->
**in its own command** `gh workflow run ci.yml --ref <branch> -f heavy=true` -> read the run with
`gh run list --workflow ci.yml --branch <branch> --event workflow_dispatch --json databaseId,headSha,status,conclusion`,
check `headSha` is the pushed head. CONTRIBUTING "Static scenarios that hold on CI": run a changed scenario three times,
alone and inside its group, before pushing; Linux fonts are wider than macOS ones (so leave margins). In this stack the
base is CR-533's branch: the PR targets the base `take` printed.

Visual runs when a Linux/macOS machine is available (not this one):
`npm run visual:render` then `uv run --no-sync --group docs python test/visual/capture.py --scenario <id>` (or `--group diagrams`,
`--workers 1` to debug).

### Before and after

- Before (capture on the CR's base, then after): the four visual scenarios' screenshots (light, dark, HTML export dark,
  Restricted Mode light) from the CI visual jobs (artifacts), plus the decoded SVG data of a dark-theme treemap and a Sankey
  from `chartCsp` (fills: near-black today, palette after; Tableau10 colours today, palette after). The "before" for the dark
  treemap and Sankey can come from running the new `chartCsp` cases against the base: they must fail there (constitution 3:
  a test that fails on the previous code).
- Command output: `node scripts/node-test.mjs` spec lines of the new tests ok, `just check` ending without failure,
  `just requirements-lint` ending with the `main paths:` and `use case diagrams:` lines and no new failure.

Cannot be shown on this machine: the visual scenarios (screenshots and their assertions, including the Restricted Mode
draw under `trusted: false`), the Linux font metrics, and any real-VS-Code window. They come from the heavy CI run on the branch.
Not covered by any listed test either: an author `nodeColors` identical to a Tableau10 colour (Known issue, documented only);
the light-theme look of mindmap/timeline/kanban/radar (the spec says "inferred", only the visual captures show it).

## 6. Requirement updates, step by step (DIAG-005, 009, 123, 128)

Rules: constitution 1, `requirements.guidelines.md`, `project.guidelines.md` "During a change" / "Marker placement".
All four are `proposed`, so they are edited in place; none is `approved`. Run okfreq as
`uv run --no-sync --group requirements okfreq` (the `just` recipes do), never a global install. Generated fields are never hand-edited.

1. **Authored text, by hand** (SwRS files under `requirements/tiers/swrs/diagrams/`):
   - `SwRS-MDOKFSTUDIO-DIAG-005.md`: S4 (the added fallbacks `#2f6db5/#6aa7e8`, `#ffffff/#1e1e1e`, `#1f1f1f/#e6e6e6`; today it
     lists `#f0f0f0, #1f1f1f, #808080, #ffffff`); new `### Scenario S6` (palette diagrams) and `### Scenario S7` (Sankey);
     add the two entries `- id: S6` / `- id: S7` with titles to the frontmatter `scenarios:`; known issues of the spec in
     "Known issues". Optional: refresh the `description`/normative sentence if the new behaviour no longer fits it.
   - `...DIAG-123.md`: S1 (a prose scenario; add the ramp and the muted `path`/`shape`/`rule` there).
   - `...DIAG-009.md`: S2 ("theme colours" -> also the chart palette and the diagram CSS) and the normative sentence if needed.
   - `...DIAG-128.md`: S1 (heatmap legend gradient, repainted Sankey), keeping CR-527/535's additions (merge at rebase).
2. **Markers** (same commit as the code, rule: markers move with the code):
   - `// @implements_req SwRS-MDOKFSTUDIO-DIAG-005` on `mermaidTheme.ts` (its top-level functions) and on `labelColourOn`;
     `chartTheme.ts` functions that serve DIAG-123 (`rampLow`, `chartCategories`) carry `@implements_req SwRS-...-DIAG-123`
     (`chartThemeFrom` already does). `mermaidPreview.ts` keeps its DIAG-005/009 markers (lines 71, 107).
   - `@tests_req SwRS-MDOKFSTUDIO-DIAG-005#S6` / `#S7` in `mermaidTheme.test.ts`, `chartTheme.test.ts`, `mermaidPreviewEntry.test.ts`;
     `#S1`/`#S2` in `chartCsp.test.ts` for DIAG-123/128; `#S2` for DIAG-009. A `#S6`/`#S7` marker is valid only once the scenario
     is declared in the frontmatter.
   - At most 3 IDs per marker block (`just check-markers`).
3. **Generated fields**: `implemented_in_files` / `tested_in_files` come from the markers; do not edit them. Run
   `just requirements-update` (= `okfreq update-coverage requirements`, then `okfreq lint requirements --prose --check-links --project-root .`)
   and commit what it rewrites (the SwRS files, and the StRS/index files it regenerates: the OKF `status`, `verified` and
   `### Links` blocks). Use explicit paths from `git status` afterwards.
4. **Log**: a dated entry in `requirements/tiers/log.md`: heading `## 2026-12-01`-style (`## YYYY-MM-DD`, newest first, one per date;
   today's date already exists as `## 2026-12-01` from CR-533: **add a `### <topic> (CR-536)` sub-heading under that date, not a
   second date heading**), "Reason:" line, Changed/Added bullets, saying that all four are `proposed` and no approved requirement changed.
5. **Check as CI does** before the PR leaves draft: `just requirements-lint` (= `okfreq validate requirements --check-links --project-root .`,
   `okfreq lint requirements --check --check-links --project-root .`, `okfreq update-coverage requirements --check`,
   `scripts/check_main_paths.py requirements`, `npm run check:diagrams`). The PR body's Tests section lists the IDs with their source
   and test files. Timing: `okfreq update-coverage requirements --check` ran here on the unchanged worktree and ended with "0 files would change",
   but took more than 2 minutes on Windows; run it as a background command, not in a short timeout.
6. Coverage of StRS: DIAG-001 and DIAG-006 stay unchanged. If `okfreq update-coverage` rewrites a StRS file (coverage fields) that is
   generated output, keep it; if it rewrites an approved StRS beyond generated fields, stop and report.
