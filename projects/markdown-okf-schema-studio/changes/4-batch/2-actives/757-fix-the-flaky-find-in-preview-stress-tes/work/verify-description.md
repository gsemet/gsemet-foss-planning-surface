# CR-757 description check (PR 925 as posted)
Result: VERIFIED.
Head: 9201ec01b7abe15e5d090b837926a15ccd6a2c6f
open: none
Wording: 1 (below).

Judged at 9201ec01b7abe15e5d090b837926a15ccd6a2c6f, body read at 19:17 UTC (PR updated 19:16:28Z). Description only: no window test, no heavy run, no suite.

## Posted text and head

`gh pr view 925 --json headRefOid,isDraft,files`: head 9201ec01b, draft, one file `test/integration/findInPreview.test.ts` (+98 -64). The posted body differs from `pr-body.md` by one trailing blank line only.

## Renders

`gh api repos/gsemet/markdown-okf-schema-studio/pulls/925 -H "Accept: application/vnd.github.full+json" --jq .body_html`: six headings, the three-column table, both lists and the six checkboxes render. No image, no fold.

## Matches the diff

`git diff 8f5a28fa3 9201ec01b`, read whole: `waitFor` rethrows anything not matching `REPLACED_FRAME`; `onLiveFrame` behind `click`, `fill`, `clickTitle` and the reads outside a wait; `setEditMode` called from the three former toggle steps; `htmlAssignments` added to `pageState`; no `src/` change. The new "edit mode is still on" assertion keeps the old failure of the unconditional last click: no separate mention owed.

## Stated facts

- "failed now and then with Frame was detached": `verifier/evidence/ci-errors.txt`, runs 53008891218 and 53014319638.
- "blocks a release tag": `.github/workflows/ci.yml` line 1227, `tag-release` refuses a version change unless `stress` succeeded.
- "replace its frame just after a preview opens": `scratch/ci/run-53014319638-stress1.log` lines 1551-1554, a new webview takes the focus 522 ms before the failure; line 1506, `locator.click: Frame was detached`. Why it is replaced is not proven, and the body says so.
- "kept a frame from one step to the next", "rethrew that error": the removed `let frame` and `live` parameters in the diff; counter-proof in `verifier/evidence/exercise.txt`.
- Table and "No scenario, round, assertion or timeout is skipped or removed": `verify.md`, same SHA (`compare.txt`, `exercise.txt`).
- "just check passed": `gates/just-check.log` ends `check: passed`; `log CR-757`: `before first push at 9201ec01b: just check: pass`.
- "Review: approved, committed as 9201ec0": `log CR-757`, 18:52:44Z `r2 inspector approved at 2ea73b866, committed as 9201ec01b`; 19:05:09Z rebase move approved at 9201ec01b.
- "CI green at 9201ec0": `gh pr checks 925`: checks, embed, security, static, static-unit, static-windows, static-windows-unit, viewer-graph, visual-scope pass; the rest skipping, `stress` included.
- "Requirements", "Changelog": test-only diff; `compare.txt`, markers identical.
- Unchecked first box: states why.

## Gaps and decisions

The one `UNVERIFIED` claim of `verify.md` (real VS Code window) is under Known gaps. No image, so no before and after pair. No `issue:` line in `01-intent.md`. No agent decision in `log CR-757` to list. No `STALE` mark.

## Wording

The Known gaps sentence says such a replacement always ends red. An effect the host keeps (stored edit mode, a replaced document) survives a new page, so it only can; and the `onLiveFrame` comment states that a resent input may let the run pass.

Wording: Test plan: "A replacement between an input the old page already took and its effect would still end red." -> "A replacement between an input the old page already took and its effect can still end red; an input sent again on the fresh page can also let the run pass."
