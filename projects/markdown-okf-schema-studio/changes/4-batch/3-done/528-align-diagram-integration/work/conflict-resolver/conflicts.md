# Conflicts: rebase of c129516b onto CR-536 (1744f7e8)

Result: rebased, new commit 03aacaea (message unchanged). One follow-up edit is left uncommitted in the worktree (see the last section).

## Hunks

1. `requirements/tiers/swrs/diagrams/SwRS-MDOKFSTUDIO-DIAG-123.md`, `tested_in_files`: CR-536 adds `test/visual/capture_chart_theme.py` and `chartThemeScenarios.ts`, CR-528 adds `diagramFileScenarios.ts`. Kept all three, sorted. `just requirements-update` then reported 0 indexes and 0 projections to update.
2. `skills/writing-for-markdown-okf-schema-studio/SKILL.md`, Diagrams and Charts rows: took CR-528's file directive / image link / body / shared options wording and added CR-536's theme-colour advice (mermaid: takes the theme's colours, no `themeVariables`, no `classDef` colour, see examples.md; charts: leave colours out, the editor theme sets them, an own `config` sets sizes). CR-528's "own `config` sets sizes and colours" for charts dropped, as CR-536 says the theme sets colours.
3. `src/page/modules/mermaidPreview.ts`, imports: kept both (`sizeDrawnDiagram` from `./figureSizes`, `mermaidThemeCss`/`repaintMermaidSvg` from `./mermaidTheme`). The code body had merged cleanly (theme CSS and repaint from CR-536, `showImage` with `sizeDrawnDiagram` from CR-528).
4. `test/core/render/writingSkill.test.ts`, FAMILIES list: kept CR-536's "Vega chart (full grammar)", "Mermaid Sankey" and "Mermaid treemap" rows and CR-528's "Vega-Lite" regex (`myst-diagram-figure myst-vega-figure`).
5. `test/page/modules/mermaidPreviewEntry.test.ts`, end of file: kept both groups of tests (CR-536's theme-variable, treemap-CSS, redraw and `<br>` tests, then CR-528's alt/width tests), joined with a closing `});`.
6. `test/site/e2eGroups.test.ts`, scenario count: CR-536 and CR-528 both count 538 from CR-527. Sum: 538 + 4 (CR 536 chart theme) + 4 (CR 528 file scenarios) = 542. The message is CR-536's text plus ", plus 4 Mermaid, PlantUML and chart file scenarios (CR 528)". The test passes, so the count is right.
7. `test/visual/scenarioDefinitions1.ts`: kept `...CHART_THEME_SCENARIOS` then `...DIAGRAM_FILE_SCENARIOS`, `...DIAGRAM_FILE_ERROR_SCENARIOS`.
8. `test/visual/scenarioIds.ts`: both CRs took the ids `diagrams/v27` to `v30`. CR-536's four stay (it is the base). CR-528's four are renumbered `v31` to `v34` here and in `test/visual/diagramFileScenarios.ts` (the only other place that holds them); the descriptions are unchanged.

## Follow-up edit, not conflicted

CR-536 changed the HTML of the Mermaid and chart divs after CR-528's model (`class="myst-diagram myst-vega-diagram"`, `class="myst-diagram myst-mermaid-diagram"`), so `just check` failed in `test/core/render/writingSkill.test.ts` ("Vega chart (full grammar): the preview does not render the skill's example as expected"). The three regexes (Vega full grammar, Sankey, treemap) now expect the `myst-diagram ` class first. This edit is in the worktree, unstaged and uncommitted (3 lines): fold it into 03aacaea.

## Checks

- No `<<<<<<<` marker left in the tree (grep over the worktree, without node_modules, .git, out).
- `just requirements-update`: exit ok, 0 indexes and 0 projections updated (its W2 "Broken cross-link" lines are warnings on other SwRS files, not touched here).
- Fast gate: `just check` (run in the foreground, after the follow-up edit): exit 0, last line "use case diagrams: 96 StRS checked, all parse (Mermaid 12.2.0)". A first run, before the follow-up edit, failed on the writingSkill test only.
