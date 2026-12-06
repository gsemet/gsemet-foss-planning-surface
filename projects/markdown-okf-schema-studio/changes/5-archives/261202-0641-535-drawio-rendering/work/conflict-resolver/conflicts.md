# Conflicts: CR-535 rebased onto CR-536's head 1744f7e8

Rebase of 4e0fa11f, f8d8cf32, 43a29b4d (old head) finished; new head 5fe4ab77 (a1d1f87b, f5e783a8, 5fe4ab77). No merge commit.
Commit 1 (4e0fa11f) applied alone; conflicts came in the second commit; the third applied cleanly.

## f8d8cf32 "feat(render): draw draw.io diagrams natively in the preview"

- CHANGELOG.md: both entries kept (CR-532 scroll entry, then the CR-535 draw.io entry).
- requirements/tiers/swrs/diagrams/SwRS-MDOKFSTUDIO-DIAG-128.md, THEN line: CR-536's text kept (gradient, heatmap legend, Sankey) with the draw.io clause added after the Excalidraw clause.
- same file, Verification notes: Method from CR-535 (drawioExport and drawioPage tests added), Criteria from CR-536 (heatmap legend, Sankey).
- skills/.../SKILL.md, Diagrams row: CR-536's wording (theme colours for Mermaid) plus the `drawio` fence, `{drawio}` (`:page:`) and image link.
- same file, Images row: CR-536's Charts row kept; Images row has `.drawio.svg` and `.drawio.png` plain images.
- same file, limits: CR-536's "Diagrams:" line kept, and CR-535's Excalidraw + draw.io line kept.
- test/site/e2eGroups.test.ts: CR-536 line kept, count 538 -> 542, "plus 4 draw.io diagram scenarios (CR 535)" added.
- test/visual/scenarioDefinitions1.ts: both spreads kept (CHART_THEME_SCENARIOS, DRAWIO_SCENARIOS).
- test/visual/scenarioIds.ts: both sets of four ids kept. ID clash: CR-536 and CR-535 both took diagrams/v27 to v30. CR-536 (the base) keeps v27-v30; the draw.io scenarios are renamed v31-v34 (also in test/visual/drawioScenarios.ts). Not an SwRS ID clash; no SwRS ID clashed.

## Fast gate

Command as run: `just check-no-merge-commits 1744f7e8` (passed: 3 commits, no merge commit), then `just check` in the worktree: exit 0, no failing lines (node tests `ℹ fail 0`; only W2 "Broken cross-link" warnings of okfreq on quoted examples in requirements, not failures).
Not run: `just preflight` and the visual scenarios (ids renamed, screenshots not re-taken).
