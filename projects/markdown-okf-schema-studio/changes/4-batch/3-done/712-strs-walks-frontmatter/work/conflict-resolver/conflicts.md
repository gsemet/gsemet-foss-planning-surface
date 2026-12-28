# CR-712 rebase onto 7f437c17 (CR-717 chain)

Result: rebased, 6 commits kept, messages identical, head d80329928a61db6137cdf4f94ee8ec6c959d00bb, tree clean, not pushed.
Fast gate: the rules name none. Run on the final head: `npm run compile && node --test out/test/site/howWeTest.test.js` -> pass (13/13); `uv run --no-sync --group requirements python scripts/requirements_log.py --check requirements/tiers/log.md` -> passed.
Not run: `just check`, walks, acceptance, any other test (low memory). The merged walk bench is only type-checked.
open: "test/walks/bench.ts: replaceInEditor" (the CR's "exactly once" guard is not kept).

## f6bbf409 (now fb2c3139), CHANGELOG.md
- Kept the base's CR-713 and CR-708 lines, then the CR-712 line.

## f7913dec (now d45bf5fb), docs/how-we-test.md and requirements/guidelines/project.guidelines.md
- Both group lists merged; `frontmatter-schema` placed after `diagrams` (order of test/shared/e2eGroups.ts), its paragraph likewise.
- "Groups with acceptance files:" stays one line.

## f7913dec, test/integration/acceptance/support.ts
- `withFixturePreview` keeps the base's `written` argument and calls the CR's new `withPreviewOf` with the merged files.

## f7913dec, test/walks/bench.ts
- Imports, `WalkSetup` (`withheld`, `realPrograms`, `onDisk`, `watched`, one `settings`) and `HostRecord` (`programs`, `shown`): union.
- Settings: the base's mutable map (covers the CR's preset settings). Processes: the base's runner.
- One temporary folder for `onDisk` or `realPrograms`, workspace in its `workspace` subfolder, `realpathSync.native`, removed at close. The base used the temporary folder itself as the workspace for `realPrograms`.
- Files, paths and `schemaFiles`: the CR's on-disk variant; the base's disk `stat` for programs only when not `onDisk`.
- One `Watched` type and one `tellWatchers` helper, used by the base's `changeFile` and the CR's watched `saveFile`. `changeFile` now also writes to disk under `onDisk`.
- `showDocument`: records `shown` with its line (CR) and, for a `.md`, makes it the active editor (base). The CR's walk that reads `shown` opens a `.py`.
- The base's `openPreview`/`reopen` structure, with the CR's watched `saveFile` in it.

## test/walks/bench.ts: replaceInEditor
- Kept the base's: replaces every occurrence, asserts at least one. The CR's asserted exactly one.
- Its three calls in test/walks/frontmatter.test.ts act the same when the text occurs once; that guard is gone.
- `typeInEditor(text, line?)` of the base covers the CR's `typeInEditor(text)`.

## 6d15ea31 (now dab3ba1b), .github/workflows/ci.yml
- Matrix: the base's list plus `frontmatter-schema` after `diagrams`.
- The CR's temporary ceiling (job 30, test step 20) applied to every shard; the base's diagrams-only steps kept.

## e1277d26 (now d8032992), .github/workflows/ci.yml
- Restored the base's measured limits and comment (job 12 for diagrams, else 5; test step 7, else 4). The CR's 5 and 3 predate the diagrams shard; a silent merge would have given diagrams 5 minutes.
- Net CI change of the branch: the matrix entry only.

## Fix in the right commit (d45bf5fb)
- requirements/tiers/log.md auto-merged without the blank line before the CR-712 heading; added. The entry sits below CR-714's, no longer first under the date.
