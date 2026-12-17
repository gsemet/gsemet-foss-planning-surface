# Verify CR-656 description (PR 694), pass 2 (failed items only)
Result: VERIFIED
Head: 633560677f5e48a9d6a868e582dad03b9bfbd2ea
open: none
Wording: 0

## Blast radius / Changes re-checked at 6335606
Command: `gh pr view 694 --repo gsemet/chantier --json body,headRefOid` (head 633560677f...). Posted Blast radius names the Graph's hover-lighting code and the legend export; Changes has the batch-graph.js / batch-graph-view.js `legend()` bullet. Command: `git diff origin/main...HEAD -- views/batch-graph.js views/batch-graph-view.js`: lightEdges refactor with `touches`/`headLit` (heads naming both ends lit) and `export function legend` - the text matches. Test-plan wording "as the design" fix also applied (no "mock" in the Test plan). Revert claim still true.

## Posted text equals work/pr-body.md (proved at 6335606)
Command: `gh pr view 694 --repo gsemet/chantier --json body,headRefOid`; diff with pr-body.md. Output: head 633560677f5e48a9d6a868e582dad03b9bfbd2ea; the only difference is a trailing blank line. Renders: sections, fold (details), no image.

## FAILED: Blast radius says "shared code touched is a card variant, a one-line head-lighting rule and the tab and zoom lists"
Command: `git diff origin/main...HEAD -- views/batch-graph.js views/batch-graph-view.js`. Output: batch-graph.js `lightEdges` is refactored (about 18 lines: new `touches` and `headLit` helpers, a `:not(.head)` selector, the base selector folded into a constant), and `batch-graph-view.js` exports `legend`. Neither is in "Changes" or in Blast radius; "The existing Graph tab is unchanged" is true for behaviour only. Also unmentioned: the four existing tests edited (test_board_design, test_board_graph_arrows, test_board_pan_web, test_board_timeline_web). Fix: name the Graph's hover refactor and the `legend` export in Changes and Blast radius (the revert claim stays true).

## Passed
Deliverables match the diff (tab, layout modules, 144 px cards, arrows, zoom with z=, DESIGN.md, docs/chantier-web.md). Decisions match the spec's. Known gap stated (docs image not committed; the screenshot step and recipe exist, proved in verify.md). Test plan boxes have SHA proof: scenario pass at 6335606 (gate log 20261218-001550), CI at 6335606 and review in `log`, evidence and VERIFIED in verify.md. No STALE mark, no UNVERIFIED claim, no image. Review: `r2 approved at 72f1ff6, committed as 63356067` in the log.

Wording: Blast radius: "shared code touched is a card variant, a one-line head-lighting rule and the tab and zoom lists" -> "shared code touched is a card variant, the Graph's hover-lighting code (refactored so the DAG's heads share it), the Graph legend's export and the tab and zoom lists"
Wording: Test plan: "as the approved mock" -> "as the design mock in `DESIGN.md`" (the mock is an undefined term; use the real reference or "the design")
