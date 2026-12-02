# Conflicts, CR-536 rebase on the base (CR-533 branch, now with CR-527)

Command: `git -C <worktree> rebase --onto chantier/batch-11/cr-533-move-the-requirements-tooling-to-okf-sch efcacbf8`
Result: rebased, 5 own commits replayed, no merge commit; new head 566ab5b9 (7ad983eb feat, c7cd465e skill, 4e7e3f4d test, b33f3f06 requirements, 566ab5b9 changelog). Not pushed.

## Conflicted hunks

1. `skills/writing-for-markdown-okf-schema-studio/SKILL.md`, Diagrams row: one row holding CR-527's list (`mermaid`, `plantuml`, `{uml}`, `excalidraw` fence, `{excalidraw}`, `![alt](file.excalidraw)`, options) plus CR-536's Mermaid theme text and the pointer to `references/examples.md`.
2. Same file, Charts row: CR-536's text (leave colours out, the theme sets them, own `config` sets sizes); CR-527 had not changed this row (it auto-merged apart from the Images row).
3. Same file, Images row: CR-527's text kept (`.excalidraw.svg` and `.excalidraw.png` are plain images).
4. Same file, Limits: CR-536's `Diagrams:` bullet (PlantUML limit, `sankey-beta` ASCII-only, fixed colours) replaces CR-527's PlantUML line (same sentence, included); CR-527's `Excalidraw:` bullet kept. SKILL.md is 160 lines by `split("\n")` (limit 160).
5. `test/site/e2eGroups.test.ts`, scenario count: CR-527's message extended with "plus 4 chart theme scenarios (CR 536)", count 534 + 4 = 538.
6. `test/visual/scenarioDefinitions1.ts`: both `...EXCALIDRAW_SCENARIOS` and `...CHART_THEME_SCENARIOS` kept (both imports kept).
7. `test/visual/scenarioIds.ts` and `test/visual/chartThemeScenarios.ts`: CR-527 took `diagrams/v23`..`v26` (Excalidraw), so this CR's four ids were renumbered `v27`..`v30` (`v27-chart-theme-light-900`, `v28-chart-theme-dark-900`, `v29-chart-theme-export-html-dark-900`, `v30-chart-theme-restricted-light-900`). No other tracked file referenced the old ids.
8. `requirements/tiers/swrs/diagrams/SwRS-MDOKFSTUDIO-DIAG-128.md`, S1 THEN and Verification notes: CR-527's Excalidraw wording and Method line kept; CR-536's heatmap legend gradient and Sankey repaint added to the THEN line and to the Criteria line.

Auto-merged with no conflict, checked: `references/examples.md` (CR-536's section "Charts and diagrams in theme colours" intact), `test/core/render/writingSkill.test.ts` (FAMILIES union), `CHANGELOG.md`, `requirements/tiers/log.md` (both entries kept), `src/page/modules/mermaidPreview.ts` (CR-536 only; no overlap with CR-527's Excalidraw files).
No coverage regeneration was needed (`okfreq update-coverage --check`: 0 files would change). No BOM or CRLF introduced.

## Fast gate

Command as run: `just check` in the worktree.
First run: failed at `tsc` (`src/page/modules/excalidrawPreview.ts(11,38): TS2307 Cannot find module '@excalidraw/excalidraw'`): node_modules predated the base's new dependency. Ran `just dev` (exit 0), then `just check` again.
Result: exit 0. Unit 5747 tests, 0 fail; the other suites in the run (56, 116) 0 fail; requirements lint, coverage and use-case diagram checks pass. Working tree clean afterwards.
`just check-no-merge-commits` was not run by me.
