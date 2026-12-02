# Conflicts: CR-532 rebase onto chantier/batch-11/cr-533-move-the-requirements-tooling-to-okf-sch (ee04d963)

Paused at commit 2/3 (73925911, now 8d3204cd). Commits 1 and 3 applied without conflict. Old head a11aef25, new head 814dfd1c.

## CHANGELOG.md (Unreleased)
Additive. Kept both: the CR-527 entry (base side) first, then the CR-532 entry. The CR-531 entry above is unchanged.

## requirements/tiers/log.md
Additive. Kept both: the section order is CR-533, CR-531, CR-527 (base side), then CR-532, then CR-526 (unchanged). A blank line separates the sections.

Generated blocks: `just requirements-update` rerun after the rebase: 0 indexes and 0 projections updated, tree unchanged.

## Fast gate
- `just check`: NOT usable. node_modules has cross-spawn 7.1.2 (matches the lock), but `@excalidraw/excalidraw` (CR-527's dependency, in package-lock.json) is not installed here, so `compile` fails: `src/page/modules/excalidrawPreview.ts(11,38): error TS2307: Cannot find module '@excalidraw/excalidraw'`. No `npm ci` run, as ordered.
- Run instead: `just requirements-lint`: pass (98 StRS, 641 SwRS citations valid, 96 use case diagrams parse; only the known W2 warnings).
- Run instead: `just check-no-merge-commits chantier/batch-11/cr-533-move-the-requirements-tooling-to-okf-sch`: passed (3 commits, no merge commit).
