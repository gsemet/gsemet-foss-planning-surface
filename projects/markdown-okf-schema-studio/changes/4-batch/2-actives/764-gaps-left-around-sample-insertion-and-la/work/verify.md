# CR-764 verification

Result: VERIFIED
Head: 330db0976f25390240eb99ef0674f2caeabb460c
open: none
Failed: none. UNVERIFIED: none (no real VS Code window tried; the specification asks for none).
CI at this head is not finished: static, visual-scope and embed pass, the rest is pending (C13).

## How it was proven

All claims judged at 330db09. `out/` is the build of `just check` at this head (commit 14:47:30, build 14:47:47).
Base: 25884c7ae (`git diff e1b587186 25884c7ae` touches none of the four changed source files).
Base copy: head sources with `fastMystToHtml.ts`, `editActionHelpers.ts`, `sampleBlocks.ts`, `tableEditActions.ts` of the base,
compiled with `tsc --noCheck` into `out/verify-base`, removed afterwards (`git status` clean).
Probes call the registry actions (18 sample actions) and `renderMyst`, run with `--import scripts/register-myst-patches.mjs`:
`node scratch/verify/probe.js <built root>` and `probe2.js`; outputs `verifier/evidence/probe{,2}-{head,base}.txt`.
Probe: 96 checks, 7 FAIL at head, all explained below (none is a failed claim); 58 FAIL on the base.

Targeted tests (the CR adds tests; asked by the dispatch; `node scripts/node-test.mjs`, concurrency 1), run on the
dependencies installed after the rebase:
head: sampleInsertion, nestedTargets, fastMystToHtml, page table tests, editActions, rawCopy: 459 tests, 459 pass (`evidence/tests-head.log`).
base: sampleInsertion and nestedTargets: 51 tests, 14 fail, all 14 the new ones, each an AssertionError (`evidence/tests-base.log`).

## Claims

C1 pass. Head: the three rows give the stated place for all 18 actions (offsets 16, 17, 6); the six other forms under a list item and a quote: 18/18.
Under a table: 16/18 "wrong" are the probe's expectation, the other 2 (HTML table, Table with caption) act on the table itself: `probe2-head.txt`
shows the line kept as a row, as in the preview (2 rows), for all six forms on 1 and 2 columns. Controls (100 characters, punctuation, 3-space indent) still label.
Base: the three rows are wrong for 18/18.

C2 pass. HTML table and Table with caption, 1 and 2 columns, `(x)=` + `# Head`: only the table is converted or wrapped, the two lines unchanged, `x` is on the `<h1>` Head. Base: fails.

C3 pass. Same two actions end before `# Head`, `> quote`, closing `:::` (the `:::{note}` gets 4 colons for the caption); `plain text` stays a row in preview and result, 1 and 2 columns. Base: fails.
Owner decision 3: 73 lines of the verifier's list (48 end the table in the preview), 1 and 2 columns, HTML table, Table with caption, Convert, Column alignment: all agree with the rendered table.
Lines: the `LINES` array of `scratch/verify/probe.js` (`(x)=`, headings, `>`, `%`, `+++`, fences, `:::`, rules, list markers, HTML blocks, math environments, indented code, and look-alikes that stay rows).
Convert and Column alignment refuse a short plain row under 2 columns (listed in the PR's Known gaps). SwRS TABLE-016 and TABLE-022 are updated.

C4 pass. Both footnote shapes show the section and "a note" with 0 to 4 blocks after. Base: missing with 2 blocks.

C5 pass. List item, quote, directive, footnote: `id="x"` exactly once and inside that block with 0 to 5 blocks after (a heading among them). Base: fails for list item, quote, footnote.

C6 pass. `git diff origin/main...HEAD -- test/core/render/fastMystToHtml.test.ts` is empty; the file passes in the head run.

C7 pass. Three rows: stated place for 18 actions; the element holding `a` and what follows it are the same before and after (`probe2-head.txt`). Base: `a` moves onto the sample.

C8 pass. Five rows (row 2 also) and the `more` shape: stated place for 18 actions; `x` keeps the following block. Base: wrong place for the five rows.
Settled, not a failure: with the footnote and `(x)=` both indented into the item, the sample goes between them (EDIT-094 exception, as the spec's row 2 places it).

C9 pass. Four rows give the stated text exactly; in the preview the sample is inside the directive and `After.` is a paragraph. Also every sample action in `:::{note}`, `~~~{note}`, nested `::::` and a backtick note keeps the directive whole. Base: first three rows wrong.
One exception seen, outside this claim: the Code block button with nothing selected in a backtick `{note}` (`codeFence`, not one of the insert helpers of gap 7) still gives
"```{note}\nbody\n\n```\n\n```\n```", which closes the note. Same text on the base; it is the C9+ FAIL line of the probe. For the Driver: an inbox item; the PR's Known gaps only names wrapping a selection.

C10 pass. One edit per action, the sample's word selected. Directive in a list item and in a quote: the real actions put the sample after the whole list or quote, so nothing needs lengthening, and `After.` stays a paragraph.
Table with caption in `:::{note}`, also inside a list item: fences get 4 colons, `Caption` selected. In a quoted directive only `withLongerFences` direct is reachable (new test), since quoted tables are not converted (Known gap).

C11 pass. Removed assertion lines in the test diff: the `(label)=` rows for `htmlTable` and `tableCaption` (the one stated change), the two backtick `{note}` rows (owner decision 4, covered again by the new test "in a backtick directive..."), and a message in `apply`. Targeted run: 459/459.
Full unit suite: `before first push` note and `work/gates/check.log`, `unit passed (592.6 s)`.

C12 pass. No diff in `src/core/mapping` or `test/core/mapping`; the `rawCopy*` tests pass in the head run.

C13 pass on the Driver's note, as asked. `$CHANTIER log`: "before first push at 330db09: just check: pass (security step rerun after npm ci for the base's new lock, 225 pass)".
`work/gates/check.log` (first line "check: format passed (0.3 s)"): every step passed, `requirements-lint passed`, security FAILED; `work/gates/security.log`: 225 pass, 0 fail.
Limit: the unit step of that log ran before `npm ci` (log 14:57, install 14:58), so on the previous lock; CI `static-unit` covers it and was pending.
CI read with `gh pr checks 937` before this file: pass: static, visual-scope, embed. Pending: static-unit, static-windows, static-windows-unit, security, viewer-graph, visual 1 to 4, equality 1 to 4. None failed. The "CI green" part is still to be observed.

## Images

None: no visual change, the claims are about produced text and rendered HTML.
