# Verification of CR-577, second round (a move: dec000d7 to 22efc480, kind: conflict)

Head: 22efc480943fae8c2bb4f57f5992072a1d609336
Earlier judgment: `work/verify-r1.md` (VERIFIED at dec000d7). Its claims not re-run here (performance, base-side failures of the new tests, the single-loop table, the PR-body items other than those below) are carried from dec000d7: the move is a rebase onto origin/main dc6771aa, and `git log origin/main..HEAD` is the same three commits (9ff3534a, 776ff19a, 22efc480) on the new base.
Base of this round's before and after: a detached worktree of mine at dc6771aa (`node_modules` a junction to the CR worktree's, junction removed first, worktree removed after). Scripts: `work/verifier/{render-compare,defects}.mjs` (unchanged); raw output `work/verifier/evidence/r2-*` (home folder and user name scrubbed). The CR worktree is clean (`git status --short` empty) at the head.

## (a) New tests pass at the head: PROVEN at 22efc480

`npx tsc -p .` (no output), then `node scripts/node-test.mjs unit out/test/security/trustReq.pageBuild.requirements.test.js out/test/core/render/chartData.test.js out/test/core/render/contextTagDepth.test.js out/test/security/svgSanitizer.test.js`: tests 48, pass 48, fail 0, cancelled 0, skipped 0 (`evidence/r2-new-tests-at-head.txt`). It includes the two TRUST-012#S6 tests from main and the CR's "a 20,000-deep svg fence and a 20,000-deep context tag block build a page with the depth marker and no foreign script" (37 s). That matches the conflict resolver's count (48/48) and the resolved file keeps both sides.
Failing at the old base: carried from dec000d7 (verify-r1.md section 1); the conflict touched only the test file's tail, not the source.
`just check`: not mine. See the PR body section below for the missing note at this head.

## (b) Same page, base dc6771aa vs head 22efc480: PROVEN on the documents below

`render-compare.mjs` unchanged (real flow `renderPreviewDocument` then `buildPreviewWebviewHtml`, nonce and root normalised, diagnostics compared too), run on both trees, groups svg, ctx, chart, fixtures and the extra cases raw-table, svg-script-deep, rows-data-url, rows-data-url-read (`evidence/r2-base-*`, `evidence/r2-head-*`).
- `cmp` of every html and diag.json pair: 60 byte-identical, 2 differ: `fixtures/charts-doc.html` and `fixtures/readme.html`. Both are identical once the worktree folder name in the `file:` paths is made equal (`sed` of `batch-13-CR-577` and `verify577-base2` to `X`, `diff` empty): the same cause as in round 1.
- Covered: svg fences nested 10, 254, 255, 300; context tags nested 3, 50, 254, 255, 256; the six chart cases (yaml-anchor, json-csv-json, yaml-data-url, inline-values, missing-file, vega) and the `.vl.json` images; `docs/user/charts.md`, `README.md`, nine repository svg files as fences; raw `<table>` blocks (plain, in `<div>`, in `<ctx-x>`); the svg with `<script>` and an id reference at depth 150; the two rows files (`data: {url}` field unread and read).
- Owner-accepted differences (rows holding `data: {url}`): the two `rows-data-url*` cases were identical here too, since the page inlines them in the webview, not the host; their direct calls are in (c).

## (c) Defect cases still return at the head: PROVEN at 22efc480

`defects.mjs`, one case per process, `timeout 15` (`evidence/r2-defects-head.txt`), all rc 0:
- `parseChartSource("a: &a\n b: *a\n c: *a\n")`: ok:false "A chart specification cannot contain itself: a YAML alias points back into its own anchor." (4 ms).
- `chartDataUrls` on cyclic specs (two cases): `["x.csv"]` in 0 ms. `inlineChartFiles` with the self-naming `a.json`: returned, 0 ms.
- Rows kept as data: unread `other.json` returned as written (no throw); read `o.json` field kept as `{"url":"o.json"}`; author-written inline `values` holding `data: {url}` still inlined (`{"values":[1,2]}`).
- `sanitizeSvg` 1,000 / 2,000 / 20,000 nested `<g>`: returned (10, 11, 39 ms).
- `repairGroupedContextTagHtml` 10 / 1,000 / 2,000 / 4,000 / 20,000: 10, 256, 256, 256, 256 parses; 37, 293, 488, 786, 4,133 ms.
- Real flow at the head (`evidence/r2-head-deep.txt`): 2,000 and 20,000 nested svg render a 2741-char page with one `truncated-depth` warning; 4,000 nested context tags render in 1.6 s with two `truncated-depth` warnings; the self-naming `a.json` chart renders (272 ms); the five single-loop and multi-loop chart pages render (3 to 276 ms, no diagnostics, the chart message is drawn in the webview, as in round 1).
The base side of these (hang, `RangeError`) is carried from dec000d7 (verify-r1.md section 4); the source of those files was not changed by the move.

## Performance

Skipped, as asked: the known gap stays (verify-r1.md section 5; the PR body's Known gaps says it).

## The posted PR body (`gh pr view 656 --json body,headRefOid`, headRefOid is 22efc480943fae8c2bb4f57f5992072a1d609336)

Checks at the head (`gh pr checks 656`, run 48323375836): checks, report, security, static, static-windows, viewer-graph, visual, visual-2, visual-3, visual-4, visual-scope pass; integration, acceptance, gallery, pages, perf, release, release-check, stress, tag-release skipping (a PR runs only the simulated jobs). So "CI green" holds at 22efc48.
The body already carries the round-1 wordings (the single-loop "drew" clause, the `mystNode.ts`/`mystTables.ts` bullet, the Impacts rewording, the Known gaps item): PROVEN as written. Still stale, three lines naming dec000d:
- Wording: "- [x] Local gates: `just check` passes at 22efc48". NOT PROVEN yet: the facts hold only `before push at dec000d7: just check: pass`, and the conflict resolver wrote "just check not run" (a fast gate, 48/48 tests, at 22efc480). The Driver must run `just check` at 22efc48 and note `before push at 22efc48: just check: pass` before this line is true; until then the line should read "`just check` passes at dec000d, and the resolved rebase onto dc6771aa was checked with the four test files (48 pass)".
- Wording: "- [x] Review: approved, each round, up to dec000d" becomes "- [x] Review: approved, each round, up to dec000d; the move to 22efc48 (a rebase onto dc6771aa) verified by the Verifier". The Inspector's approval is dec000d's content; the move is covered by this note.
- Wording: "- [x] CI green at 22efc48 (the jobs a pull request runs)". PROVEN (list above).

## Background tasks

None started; the base worktree's junction and the worktree were removed (`git worktree list` shows no verify577-base2).

## Verdict

At 22efc480 the new tests pass (48/48), every compared document renders byte-identical to dc6771aa (the two fixtures differ only by worktree folder name), and every defect case returns. The only open point is the PR body's three dec000d lines, given above as Wording; the `just check` line needs a Driver run at the new head. A body line is not a behaviour defect.

VERIFIED
