# CR-717 rebase onto CR-714 (7f437c17)

- Rebase: complete; 8cd37ab9 and 431a21f9 on 7f437c17. Not pushed.
- Uncommitted, to commit before the push: 4 files (see "Edits after the rebase").
- Fast gate: `just check` (on the rebased head with those edits): exit 0, `check: passed`, 18 steps passed, no failing line.
- Other checks, all exit 0: `just compile`, `requirements-update`, `requirements-lint` (2 title-length warnings, EDIT-139 and EDIT-140), `requirements-ids-check`.
- Diagram, theme and preview tests: pass after the fixes below. Walks: 55 pass, 1 skipped (no PlantUML JAR).
- Not run: the acceptance test edited below (it needs a real VS Code window; it compiles only).
- open: none

## Conflicted hunks

### CHANGELOG.md (both commits)

- Commit 1: kept both sides, newest first: the CR-717 entry, then the base's CR-710, CR-707, CR-705 and CR-704 entries.
- Commit 2: its rewritten CR-717 entry (forced colours) replaces the commit 1 line; the base entries stay. One CR-717 line remains.

### test/page/mermaidCompact.test.ts

- Kept the base's two new tests (SwRS-MDOKFSTUDIO-DIAG-001#S6, SwRS-MDOKFSTUDIO-DIAG-002#S5).
- Dropped the DIAG-002#S8 test "a label is measured with no paragraph margin", which CR-717 deletes: Mermaid 13 has no measure element. Other S8 tests remain in the file.

### test/page/modules/mermaidPreviewEntry.test.ts

- Imports: kept both, `THEME_SWITCHING` (base) and `MERMAID_PLUGIN_STAND_INS` (CR-717).

## Auto-merged, checked

- src/page/modules/mermaidPreview.ts: CR-704's `watchPreviewTheme` (motion.ts) with CR-717's Mermaid 13 drawing; no change needed.

## Edits after the rebase (uncommitted)

- requirements/tiers/log.md: one blank line added by `just requirements-update` (the merged log was out of form).
- test/shared/mermaidEdgeLabelContrast.ts: a wrapped SVG label now joins its lines with a space (the base's DIAG-002#S5 map test read "+federation").
- test/walks/diagrams.test.ts: the base expected Mermaid 12's error wording; now `/^Error at line 2, column \d+/u`.
- test/integration/acceptance/diagrams.acceptance.ts: the same wording change.
