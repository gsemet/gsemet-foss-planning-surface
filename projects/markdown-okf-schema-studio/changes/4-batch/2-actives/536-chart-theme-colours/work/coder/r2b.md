# CR-536, round 2, part 2b: visual scenarios (`diagrams` group)

Part 2a (SwRS, skill, changelog, unit tests) is untouched. Nothing is committed. Files are UTF-8, no BOM, LF.

## What changed (all in the worktree, uncommitted)

- `test/visual/generatedFixtures.ts`: fixture `gen-chart-theme`, built at build time from the five examples of
  `skills/writing-for-markdown-okf-schema-studio/references/examples.md`, section "Charts and diagrams in theme
  colours" (so the skill and the fixture cannot drift). It throws if the section or a block is missing, or if the
  count is not 5. Exports `chartThemeDocument` and `CHART_THEME_EXAMPLE_COUNT`.
- `test/visual/drawnContent.ts`: waits for Vega diagrams too (`.myst-mermaid-diagram, .myst-vega-diagram`) and
  rewrites Vega gradient references to local `url(#id)` in the captured export content.
- `test/visual/capture_chart_theme.py` (new): the Python checks behind the new flag `chartThemeChecks`:
  heatmap legend ramp endpoints, Vega treemap Tableau10 colours and tree luminance, Mermaid figure decoded from its
  `<img src="data:image/svg+xml...">` (treemap near-black and Sankey checks), and the export variant
  `check_chart_theme_export`. Markers: DIAG-123#S1, DIAG-005#S6, DIAG-005#S7, DIAG-128#S1.
- `test/visual/capture.py`: runs `check_chart_theme`. `test/visual/capture_export_html.py`: one branch for the flag
  (skips the fixture-87 checks, runs the export check). `test/visual/scenarios.ts`: `chartThemeChecks?: true`.
- `test/visual/chartThemeScenarios.ts` (new): four scenarios on `gen-chart-theme`, ids `diagrams/v23` light,
  `v24` dark, `v25` HTML export dark (`exportHtml: true`), `v26` Restricted Mode light
  (`render: { trusted: false, restrictedReads: true }`). Each has markers and a description.
- `test/visual/scenarioDefinitions1.ts`: one import and one spread only (1463 lines). `test/visual/scenarioIds.ts`:
  one `LOCKS_BY_ID` description per new id.
- `test/site/e2eGroups.test.ts`: scenario count 530 -> 534. `test/site/renderOptions.test.ts`: new test of
  `chartThemeDocument` (five fences in order, no colour word in the fixture).

The ids v23-v26 are the next free after v22; the Driver renumbers them at rebase if needed.

## Restricted Mode

Mermaid and Vega both draw under `trusted: false` (scenario v26 passes with its checks). No open point, and Restricted
Mode was not widened.

## Commands and results

- `npm run visual:render` + the capture of the four scenarios (`capture.py`, the four ids): passed,
  `{"status": "passed", "scenario_count": 4, "screenshot_count": 4}`. First run failed with "unintended identical
  PNGs" (v23 vs v26, v24 vs v25); fixed by making v25 and v26 viewport-only (`fullPage: false`) and scrolling v26 to
  the Mermaid figures; the re-run passed. I looked at the v24 and v26 screenshots: charts in the theme colours, no
  username or home folder shown.
- Mutation check: I changed the thresholds of `capture_chart_theme.py` temporarily; the preview and export checks
  failed as expected; the file was then restored byte for byte (`cmp`).
- `uv run --no-sync --group docs python -m py_compile` on the three Python files: pass.
- `just compile`: pass.
- `just check-boundaries check-limits check-exports check-markers`: pass (boundaries 415 modules; limits 1412 files,
  0 on the baseline; exports none unused; markers 462 in-force SwRS marked, 12 files on the baseline).
- `node --test out/test/site/renderOptions.test.js out/test/site/e2eGroups.test.js`: 10 of 10 pass.
- `git ls-files --eol`: modified files are `i/lf w/lf`; the two new files are `w/lf`.

## Not run, or failing for a reason outside this change

- `just check`, `just preflight`, the CI heavy run (`ci-visual`, `ci-acceptance`): not run.
- `node --test` on `writingSkill.test.js`, `chartCsp.test.js`, `chartTheme.test.js`, `mermaidTheme.test.js` (part 2a
  tests): 19 of 38 fail here, all with `RenderError: Cannot find module
  '...node_modules\markdown-it\lib\common\utils.js' imported from
  '...node_modules\markdown-it-dollarmath\dist\index.js'` (one more: "the browser was launched before the setup
  failed", a consequence). The installed markdown-it is 14.3.3, as in `package-lock.json` (unchanged here), and ships
  `.mjs` files only, so `markdown-it-dollarmath` cannot load it. This is a worktree dependency problem, not a change
  of this part; the capture of the four scenarios renders pages through the bundle and was not affected. These
  tests are therefore not proven green locally and need the CI run (or a clean `just dev`).

## Hand-over

Nothing is left in this part. For the Driver: renumber v23-v26 if the base moved, and read the CI heavy run for the
diagrams group. The dependency failure above should be re-checked after a clean install.
