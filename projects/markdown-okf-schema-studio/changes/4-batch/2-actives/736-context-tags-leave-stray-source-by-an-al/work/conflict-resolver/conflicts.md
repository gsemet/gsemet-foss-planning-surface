# CR-736 conflicts
rebase: done on origin/main fe8faaf1a, head 1c6a6a00f8bbd83d6593676adc912849bf3d4ee0, one commit ahead, tree clean
gate: `just check` not run (very low memory, the prompt forbids it); run instead, both passing:
`npx tsc -p .` exit 0; `node scripts/node-test.mjs unit --test-concurrency=2 "out/test/core/render/**/*.test.js" "out/test/core/comments/**/*.test.js"` exit 0 (1974 pass, 0 fail, 1 todo)
open: none

## CHANGELOG.md, `## Unreleased`
Both sides added lines at the top. Kept all three: CR-736's line first (newest), then main's CR-744 and CR-732 lines.

## src/core/render/mystContextTags.ts (no conflict)
fe8faaf1a does not touch this file, so nothing was merged in it: it is the CR's version unchanged.
Main's bounds are elsewhere (the parser tree-depth patch in `scripts/myst-patches.mjs`, `mystOpenRegion.ts`,
`mystUnclosedFences.ts`). The CR's one-reading pairing keeps its `MAX_TREE_DEPTH` limit and runs on the bounded tree.
The render tests above, which include both sides' bound tests, pass.

## Other files
`requirements/tiers/log.md`, MYST-005 and the four test files applied without conflict.
Not run: `just requirements-lint`, `just requirements-update`, `test/build`, `test/security`.

## Test log
`work/gates/conflict-render-comments-r6.txt`. The one marked failing line in it is the `todo` test of
`placementCheckCost.test.js` (CR 617); it does not count as a failure.
