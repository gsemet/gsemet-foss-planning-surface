Head: ba69af44acf494f035d557d1c960681f2903544b

Judged at ba69af44 (worktree head = PR #654 head, `gh pr view 654 --json headRefOid`).

1. Diagrams are drawn smaller by default, text readable at 14px, and shown at least 20 % smaller than main (970f3d09), in width and height.
   Command: `node scripts/node-test.mjs unit out/test/page/mermaidCompact.test.js out/test/page/mermaidLabelFit.test.js out/test/page/modules/mermaidPreviewEntry.test.js out/test/page/modules/mermaidTheme.test.js out/test/page/modules/mermaidCache.test.js out/test/page/modules/mermaidDisplaySize.test.js out/test/page/modules/mermaidAuthorSize.test.js out/test/core/preview/previewStyles.test.js` after `npm run compile`.
   Output: tests 134, pass 134, fail 0. Cases: "a diagram is drawn at 20px and its text reads at 14px once shown", "a diagram is shown at least 20 % smaller than on main (970f3d09) in width and in height", "Mermaid is initialized with the pinned label size and spacings of at most 60 % of its defaults", "the Mermaid measure element has the pinned size and no paragraph margin".
2. Node text centred in its shape (within 2px), in light and dark: "the text of every node is centred in its shape, within 2px, in both themes": pass (same run, real headless Chromium).
3. Edge labels without offset frame, page background, 4.5:1 contrast, no label cut, both themes: "an edge label is drawn whole on the page background, with no offset frame, in both themes", "the text of every edge label reaches a 4.5:1 contrast...", "no label is cut in the image...": pass (same run). Shadow/theme css: "Mermaid gets the page background as its edge label colour and a light shadow...", "the diagram style sheet draws an edge label whole... " pass.
4. Author size respected: 28px init font size drawn and shown at 28px with no label cut; `:width:` changes the shown width only (same drawing); same Mermaid configuration with and without width: pass (same run).
5. Drawing key holds spacings and shadow colour; theme change redraws: mermaidCache/previewEntry cases pass (same run).
6. Existing `mermaidLabelFit.test.js` ("every Mermaid label fits its box in the shown image") passes.
7. CI at the head (`gh pr checks 654`): static, static-windows, security, viewer-graph, visual, visual-2, visual-3, visual-4, report, visual-scope pass; heavy jobs skipped on PR (heavy run passed at 0b09e14 per brief; round 5 changed only the blank line in requirements/tiers/log.md: `git diff origin/main...HEAD -- requirements/tiers/log.md` shows the blank line before `### CR-572`).
   Not run by me: `just requirements-lint` (my rerun hit the 300s tool timeout and was stopped; its static job is green in CI, which includes it via `just check`).
8. Note: a plain `node --test` fails with "Cannot find module markdown-it/lib/common/utils.js" (markdown-it-dollarmath vs markdown-it 14): the project runner `scripts/node-test.mjs` registers the patch; not the CR's.

No screenshots captured; visual scenarios v39-v42 passed in CI visual jobs.

VERIFIED
