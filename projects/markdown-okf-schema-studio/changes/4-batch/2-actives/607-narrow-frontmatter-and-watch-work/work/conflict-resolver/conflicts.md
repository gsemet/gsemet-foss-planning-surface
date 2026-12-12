# CR-607 restack onto CR-605 (head 1096d327)

Rebase finished (3 commits, no merge). Conflicts all in the first commit (bdb0c75a, now af14214d).

## CHANGELOG.md
Both Unreleased lines kept: CR-605's security line (PR #700) first, then CR-607's perf line. No text changed.

## src/session/features/rendering.ts
- imports: kept CR-605's `ignoredLinkRoots` import; dropped `analyzeFrontmatter` (CR-607 replaces the inline call, no other use).
- showPreview: CR-607's `manager.frontmatter.analysisOf(...)` + `setState(..., analysis.result, ..., analysis.resolved)` replaces CR-605's inline `analyzeFrontmatter({...})` (CR-605's extra options bundleRootSource, projectRootSource, allowOutsideWorkspaceLinks, workspaceRoots are already in `FrontmatterController.optionsFor` and in its cache key). CR-605's `ignoredLinkRoots` / `settingsDiagnostics` / `statusDiagnostics` block kept, placed before the analysis call.

## Not conflicts, but broken by the combination (fixed in the working tree, UNCOMMITTED, for the owner of the CR to commit)
- test/session/restrictedSettings.test.ts: CR-605's stub preview lacked `dependencyWatch: { sync }` that CR-607's render now calls; added.
- requirements/tiers/log.md: the CR-607 entry followed CR-605's entry with no blank line before its heading (requirements-log check); one blank line added.
- Open point (not changed): `FrontmatterController.keyOf` does not include `rootSources.bundleRoot/projectRoot`, which CR-605 added to the analysis options; only matters if a root keeps its value while its settings level changes.

## Fast gate
`just check` (at the rebased head plus the two uncommitted fixes above): passed, 17 steps. Before the two fixes it failed on unit (2 tests of restrictedSettings.test.ts: "Cannot read properties of undefined (reading 'sync')") and on requirements-lint / release-tests (requirements-log line 23).
