# CR-749 verification

Result: VERIFIED (C1 to C9)
Head: ed5058ef11872112c1cb3961bea1c80fd2d1d601
Base: 515fa1c0037a5f049f0d107667cb4830bf7dfa3e (claims judged at a896079 on base f2b88ee, carried: same tree, 5602738)
PR: https://github.com/gsemet/markdown-okf-schema-studio/pull/905 (draft); description not judged, only its four pictures (C8)
open: none

## Way out used

The CR changes what `vegaChart.test.ts`, `writingSkill.test.ts` and the visual scenarios `diagrams/v27` to `v30` cover, so I ran those targeted files (and `chartCsp.test.ts`, for C7), one at a time. No `just check`, no `just preflight`, no lint. Logs are in `work/verifier/`, each starting with the SHA it ran on.

## Method

- Head: `npm run visual:render`, then `capture.py --scenario diagrams/v27... v30 --workers 1` in the worktree (`head-capture.log`).
- Base: a detached worktree at f2b88ee in `out/verify-base`, with the head's three check files laid over it (`capture_chart_theme.py`, `vegaChart.test.ts`, `writingSkill.test.ts`); source and examples are the base's. Removed afterwards, with its `node_modules` junction; the head worktree is clean.
- The fixture `gen-chart-theme` is generated from the shipped `references/examples.md` of the tree it runs in (`test/visual/generatedFixtures.ts`, `chartThemeDocument`).

## Claims

C1: PASS carried from a896079: `git rev-parse a896079^{tree} ed5058e^{tree}` gives 5602738f050e2d1856c1ae24c91c4068d28d85c1 twice. `node scripts/node-test.mjs unit` on `vegaChart`, `chartCsp`, `writingSkill`: `tests 65, pass 65, fail 0` (`head-unit.log`); "a full Vega text mark with no colour is drawn in the page foreground and font, in light and dark" passes. On the base (`base-unit.log`, `tests 26, pass 24, fail 2`): that test fails, fill `'#000'`, expected `'#112233'`.

C2: PASS carried from a896079: `git rev-parse a896079^{tree} ed5058e^{tree}` gives 5602738f050e2d1856c1ae24c91c4068d28d85c1 twice. Same run: "the fill of a full Vega text mark and the config.text.fill of the spec win over the foreground" and "the default fill of text marks is in the full Vega config only" pass; the second asserts that the Vega-Lite and shared configs hold no `text.fill`.

C3: PASS carried from a896079: `git rev-parse a896079^{tree} ed5058e^{tree}` gives 5602738f050e2d1856c1ae24c91c4068d28d85c1 twice. `head-capture.log`: `passed:` v27, v28, v29, v30. The check requires all six tree labels to be filled with the page foreground at 4.5:1 or more. On the base (`base-capture.log`, four `failed:`): v28 labels `rgb(0, 0, 0)`, contrast 1.27, expected `#cccccc`; v27 labels black, expected `#3b3b3b`.

C4: PASS carried from a896079: `git rev-parse a896079^{tree} ed5058e^{tree}` gives 5602738f050e2d1856c1ae24c91c4068d28d85c1 twice. Same runs. The check requires 5 links, each from the parent node's centre to the child node's centre within 1 px: passes at the head. On the base, light and dark: every link ends at "no node", 20 to 124 px off.

C5: PASS carried from a896079: `git rev-parse a896079^{tree} ed5058e^{tree}` gives 5602738f050e2d1856c1ae24c91c4068d28d85c1 twice. Question 2 is yes (`02-answers.md`). The check samples 401 points of each link against each label box, and requires black treemap labels: passes at the head in both themes. On the base: "a tree link crosses the label of ['Core', 'Page']". The treemap labels are black on both, as intended. No label overlaps a node or another label in the pictures.

C6: PASS carried from a896079: `git rev-parse a896079^{tree} ed5058e^{tree}` gives 5602738f050e2d1856c1ae24c91c4068d28d85c1 twice. v29 passes: the exported file, opened with `java_script_enabled=False` (`capture_export_html.py:63`), goes through the same checks (`:82`). v30 (Restricted Mode: untrusted workspace, restricted reads) passes. Both fail on the base on the same three faults (`export:` lines for v29), so the checks do run there. The v30 picture is scrolled to the Mermaid figures: its proof for the tree is the measurement, not the picture.

C7: PASS carried from a896079: `git rev-parse a896079^{tree} ed5058e^{tree}` gives 5602738f050e2d1856c1ae24c91c4068d28d85c1 twice. 65/65 above; `chartCsp.test.ts` is unchanged in the diff; "the links and rules of a full Vega spec are muted" passes and `check_tree_links` is unchanged. In `git diff f2b88ee..HEAD`, `vegaChart.test.ts` removes no assertion (`sizesOf` now shares a helper). `writingSkill.test.ts` widens the colour pattern to flow maps and exempts one literal, `fill: {value: black}`, in the treemap example only, asserted to occur once: the exception the spec's section 3 asks for, not a weakening.

C8: PASS carried from a896079: `git rev-parse a896079^{tree} ed5058e^{tree}` gives 5602738f050e2d1856c1ae24c91c4068d28d85c1 twice. The four pictures of the PR body, downloaded from their URLs, are byte-identical (sha256) to `evidence/749-*.png`. `compare.py` against my own drawings: before light and dark against the base, after light and dark against the head, 0 pixels differ by more than 24 levels (of 2,072,000 and 1,872,000).

C9: PASS at ed5058e. `gh pr checks 905`: every job that ran passes; `gh pr view`: `headRefOid` ed5058ef11872112c1cb3961bea1c80fd2d1d601. Earlier, at a896079: `gh pr checks 905`: every job that ran passes (static, static-unit, static-windows, static-windows-unit, visual 1 to 4, equality 1 to 4, security, embed, viewer-graph, visual-scope, checks, report). Run 52538398280: `headSha` a896079f59151d25f7a29451dbe8ae9a2d35f709, `conclusion` success; `gh pr view`: `headRefOid` the same. Skipped by the project's PR rules: integration, acceptance, perf, stress, toc-loop, pages, gallery, release jobs. Not run by me: `just check`; the Driver's note "before first push at a896079" records one timing failure of 1084 in `release-tests`, and CI on the same commit is green.

## Images looked at

No username and no home folder in any of them.

- PR before light and dark: black tree labels (unreadable on dark), links away from the nodes and across "Core" and "Page".
- PR after light and dark (same files as `evidence/749-after-*`): labels in the text colour, parent labels above their node, links from node to node, treemap labels black as before.
- Head `v27`, `v28`: the same charts in the full page; the other charts and diagrams draw with no error.
- Head `v29` export (dark, JavaScript off): the tree as in the preview. Head `v30`: Sankey and Mermaid treemap, no error.
- `verifier/evidence/*.png`: my crops; they match the PR pictures pixel for pixel within the threshold above, so they show the same.

## Before and after

`work/verifier/evidence/before-after.md`.
