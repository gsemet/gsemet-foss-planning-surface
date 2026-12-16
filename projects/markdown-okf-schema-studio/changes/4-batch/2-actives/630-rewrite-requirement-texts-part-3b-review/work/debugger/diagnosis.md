# CR-630 unit step: diagnosis (head 6dea2b48)

Short answer: not a defect of the base chain, and nothing for CR-630 to fix.

1. placementCheckCost "CR 617: the same create costs the same ..." and editEqualityInChromium
   ("aria-owns of a radio group is stale ...") are `todo:` tests (the report prints them with a
   warning sign and lists them under "failing tests"). They are expected-failing known issues:
   the summary of the unit step reads `pass 7252, fail 1, todo 15`. They do not fail the step.
   Source: test/core/comments/placementCheckCost.test.ts (todo: "the chunks after the comment are
   cut again ..."), same for the CR 614 lot 0 radio-group cases.
2. The "fail" reproduced alone (renderReq.codeBlocks: `Cannot find module ...
   markdown-it/lib/common/utils.js imported from markdown-it-dollarmath`) comes from running
   `node --test out/test/...` WITHOUT the load hook. markdown-it 14.3.3 ships only .mjs files in
   lib/common; scripts/myst-patches.mjs rewrites the import in memory, and scripts/node-test.mjs
   preloads it (`--import ./scripts/register-myst-patches.mjs`). With the hook the file passes
   (5/5, also 12 in parallel, and with the render + comments folders: fail 0, todo 1).
   Exact command: `node scripts/node-test.mjs unit "out/test/core/render/renderReq.codeBlocks.requirements.test.js"`
   (or `fnm exec -- npm run test:unit` for all).
3. The single real failure of the full run (same test, "label Python colours the string": block
   got `shiki language-Python` with no colour span) did NOT reproduce alone (3 runs, 12 parallel).
   Likely a race with `just check` itself: out/src/core/render/highlight.js and the test file
   were rewritten at 22:34:10, while unit.log started right after; the parallel steps (compile,
   check-types, check-browser...) emit into out/. Not proven. Rerun `just check` (or the unit step
   alone, nothing else running) to confirm.
4. The diff 7531b8a5..6dea2b48 in src/ and test/ is only `@implements_req`/`@tests_req` marker
   and comment lines; package-lock.json and package.json are identical, so no dependency change.
   No base worktree was created (the card forbids creating a worktree); the equivalence is by diff.
