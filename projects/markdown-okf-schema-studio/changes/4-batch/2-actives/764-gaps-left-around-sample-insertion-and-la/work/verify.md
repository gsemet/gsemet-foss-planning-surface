# CR-764 verification

Result: VERIFIED
Head: 0c27cae6a393894d72d8c3556937043feb068d3d
open: none (CI green, part of C13, not yet observed: 1 check passed, 15 pending, none failed)
Failed: none. UNVERIFIED: none (no real VS Code window tried; the specification asks for none).
Second normal pass: delta 330db09..0c27cae judged, the rest carried from 330db09.

## How it was proven

Delta (7 files): Code block (`codeFence`) and a new `{code-block}` directive, nothing selected, now lengthen the enclosing fences.
`out/` is built at this head (commit 15:20:03, build 15:21:26). No `just check` and no suite run here.
Probe at 0c27cae: `node --import ./scripts/register-myst-patches.mjs scratch/verify/probe3.js .`, output `verifier/evidence/probe3-delta.txt`
(11 documents, both actions; the previous two source files compiled beside it for comparison, then removed, `git status` clean).
Head: 20 of 22 keep `After.` a paragraph. Backtick `{note}` (caret after text, on a blank line, empty body, nested, after a list): lengthened, whole.
`:::`, `~~~`, a longer outer fence and no directive: same text as before. At 330db09, 10 of the 22 FAIL that check.
2 FAIL at head, directive inside a list item: the new fence is written without the indent. Same breakage at 330db09; named in the PR's Known gaps.
Directive in a quote: the new fence still has no quote mark (same Known gap).
Targeted tests at 0c27cae (`node scripts/node-test.mjs cr764` on sampleInsertion, codeBlockDirective, editActions): 247 tests, 247 pass
(`verifier/evidence/tests-delta-head.log`).

Earlier passes at 330db09 (base 25884c7ae): registry probes `probe.js` and `probe2.js` (96 checks, 7 FAIL at head, none a failed claim; 58 FAIL on the base),
outputs `verifier/evidence/probe{,2}-{head,base}.txt`; targeted tests 459/459 at head (`tests-head.log`), 14 new tests fail on the base (`tests-base.log`).

## Claims

C1 pass. carried from 330db09: `sampleBlocks.ts` and the insert helpers unchanged. The three rows give the stated place for all 18 sample actions; the six other look-alike forms stay text. Base: wrong 18/18.

C2 pass. carried from 330db09: `tableEditActions.ts` unchanged. HTML table and Table with caption, 1 and 2 columns, leave `(x)=` and `# Head` alone, `x` on the `<h1>`. Base: fails.

C3 pass. carried from 330db09: `tableEditActions.ts` unchanged. The table ends before `# Head`, `> quote`, closing `:::`; `plain text` stays a row. Owner decision 3: 73 lines agree with the rendered table.

C4 pass. carried from 330db09: `fastMystToHtml.ts` unchanged. Both footnote shapes show the section and "a note" with 0 to 4 blocks after. Base: missing.

C5 pass. carried from 330db09: same file unchanged. `id="x"` exactly once, inside its list item, quote, directive or footnote, with 0 to 5 blocks after.

C6 pass. carried from 330db09: the delta does not touch `test/core/render/fastMystToHtml.test.ts`, unchanged from the base.

C7 pass. carried from 330db09: `sampleBlocks.ts` unchanged. Three rows at the stated place for 18 actions; `a` stays on the same element.

C8 pass. carried from 330db09: same file unchanged. Five rows and the `more` shape at the stated place; `x` keeps the following block (footnote and `(x)=` in the item: EDIT-094 exception).

C9 pass. carried from 330db09: `editActionHelpers.ts` unchanged. The four rows give the stated text, every sample action keeps the directive whole.
The exception noted then (Code block, nothing selected, in a backtick `{note}`) is fixed at 0c27cae (probe3, and the two new tests).

C10 pass. carried from 330db09: the helpers and sample actions are unchanged. One edit per action, the sample's word selected.

C11 pass. Judged at 0c27cae: `git diff 330db09 0c27cae -- test` only adds lines (two new tests); 247/247 in the targeted run. The removed assertions against the base are those judged at 330db09 (the stated change and owner decision 4).

C12 pass. Judged at 0c27cae: `git diff --stat 25884c7ae 0c27cae` lists no `src/core/mapping` or `test/core/mapping` file; `rawCopy*` passed at 330db09.

C13 pass on the Driver's notes. carried from 330db09: "before first push at 330db09: just check: pass (security step rerun after npm ci for the base's new lock, 225 pass)"; its unit step ran on the previous lock.
At 0c27cae no `just check` ran; `work/coder/r4.md` records targeted tests (304 pass), `just requirements-lint`, limits and exports passing on the fix before its commit.
`gh pr checks 937` at 0c27cae: visual-scope pass, 15 pending, 6 skipped, none failed. The "CI green" part is still to be observed.

## Images

None: no visual change, the claims are about produced text and rendered HTML.
