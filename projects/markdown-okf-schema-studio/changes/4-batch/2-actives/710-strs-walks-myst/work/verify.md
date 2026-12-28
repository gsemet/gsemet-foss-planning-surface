# Verify CR-710: NOT VERIFIED
Head: 31a7bcad9e40ba7fb5b510ca72411588bcc0c6d2

Only the PR description fails. C1 to C15 and the owner's two answers hold.
Failed (3):
- "Description: Impacts": neither before/after images nor a "No visual change" line.
- "Description: acceptances": "The acceptances only read the page" is false.
- "Description: known gaps": one gap is not reproduced as worded, one of the coder's gaps is left out.

UNVERIFIED: none.

## Failed claims

### Description: Impacts
Judged at 31a7bca, body as posted (`gh pr view 848`, equal to `work/pr-body.md`).
- Impacts holds three sentences of text: no image, no "No visual change" line. The change is visible (grid card order, panels, shown text).
- `.agents/guidelines/pull-request.guidelines.md` lines 37-39: "Impacts holds the evidence of the change: the before/after the Verifier produced (screenshots ...), or one line "No visual change" with the reason ... the Verifier fails a body whose Impacts has neither."
- The images exist: `work/verifier/evidence/` (`grid-card-{base,head}.png`, `alert-in-context-{base,head}.png`, `context-tight-in-list-{base,head}.png`), with `before-after.md`.

### Description: acceptances
Judged at 31a7bca. As posted: "The acceptances only read the page, plus one test accessor for the previewed document and the maximize-editor command."
`grep -nE "\.click\(|showTextDocument|executeCommand|scrollIntoView" test/integration/acceptance/myst.acceptance.ts`:
```
254: ... getByRole("link", { name: "the install steps" }).scrollIntoViewIfNeeded()
257: ... .click()      273: ... locator(`${CONTENT} .okf-anchor`).click()      306: ... locator(links).nth(1).click()
288: vscode.window.showTextDocument(source, ...)
404, 418: executeCommand("workbench.action.toggleMaximizeEditorGroup")
```
The acceptances click and open the source editor, so they do not only read. Replacement: "The acceptances act on the page and the editor as a writer does (clicks, keys, undo); their only test accessor reads which document is previewed."

### Description: known gaps
Judged at 31a7bca.
1. As posted, under "As on the base branch": "a card holding an alert between context tags can turn the rest of the page into a code block".
   - Not reproduced: `work/scratch/verifier-ci/fuzzcard.js`, 2160 documents (card shapes x context tags x alerts x nesting) through `renderPreviewDocument`: "rendered 2160, hits 0, later heading inside <pre>: 0". Walk-bench probes `probe4.js` to `probe6.js`: the heading after the card always renders.
   - No coder report, inspector file, gate log or evidence file holds a document that does it.
   - What does happen (`probe6.js`, case `tags-around-card`): `<task>`, `:::{card} Title`, `> [!NOTE]`, `> ZZINSIDE`, `:::`, blank line, `</task>` shows the card as unresolved, the alert as raw `{note}` source and a stray `:::` code block; the next heading is normal. The base hides the alert there, so this is not "as on the base branch" either.
   - Replacement: "context tags around a card that holds an alert show the card as an unresolved directive, with the alert's source and a stray `:::` block". If the worded case exists, the PR needs a document that shows it.
2. Left out: `work/coder/r3.md`, "Known gaps": "a block of more than 512 tag lines that is no exact pair is left whole". Replacement, appended to the context-tags gap: "a block of more than 512 context-tag lines that is not one exact pair is left as before".

Other listed gaps spot-checked on the walk bench (`probe3.js` to `probe7.js`, head and base), the `<details>` literal `:::{note}` included (inside the collapsed element, `probe7.js`).

## Claims

Delta judged: `git diff c85abb2 31a7bca`, one commit: `requirements/tiers/log.md`, SwRS MYST-002 and MYST-003 rows, `test/core/render/mystScenarios.test.ts`. No `src/`, workflow, walk, acceptance or StRS change.

C1 holds, carried from c85abb2: the delta touches no StRS and no walk marker. Was: paths 184, without Tested 137 to 124, without Accepted 124 to 109; myst 3 to 16 tested, 1 to 16 accepted (`c1.py`).

C2 holds, carried from c85abb2: same reason. Was: 16 path rows on the ten built use case pages, each with a "Tested by" and an "Accepted by" file (`c2.py`, built locally).

C3 holds, carried from c85abb2: walks untouched. Was: Windows 16/16, 0 skipped; `visual-3` 46/46. Again 46/46, 0 skipped, in `visual-3` at 31a7bca.

C4 holds, carried from c85abb2: no `src/` or walk change. Was: spot breaks of `tabs.ts`, `warningBanner.ts`, `labelRename.ts`, `confLocator.ts`, `diagnostics.ts`, each failing its walk. The PR's 16-row table matches the coder's `out/c4-batch1.log` (16 tests, 16 fail) and `out/c4-batch2.log` (15 pass, 1 fail).

C5 holds, carried from c85abb2: walks untouched. `grep -nE "postMessage|Hook|controller|session\.|executeCommand|vscode\.|send\(" test/walks/myst.test.ts`: no match (run again at 31a7bca).

C6 holds, carried from c85abb2: walks untouched (local requests only, KaTeX fonts asserted, recorder proved).

C7 holds, carried from c85abb2: walks and fixtures untouched.

C8 holds, carried from c85abb2: walks untouched.

C9 holds, carried from c85abb2: the delta is requirement text and one unit test, nothing that the real VS Code jobs run. Run 52189800891 at c85abb2, success at attempt 2; `acceptance (myst)` 44 s, the 14 new steps and `myst-diagnostics` done.

C10 holds, carried from c85abb2: those three test sources are untouched.

C11 holds, 31a7bca. `python -I work/scratch/verifier-ci/c11.py .`: "SwRS files 30 status {'stable': 30} scenarios 162 without @tests_req 0 []", "whole-requirement markers []". `markers.py` base against head: "removed [] added []". The PR's table has 32 rows and matches the diff, as does its table of corrected markers. MYST-003 S2 is marked on "an admonition of no named kind is titled Admonition, and an unregistered directive name makes no panel".

C12 holds, 31a7bca. Run here because the delta changes what these two checks cover: `fnm exec -- just check-markers`: "17 companion file(s), 639 in-force SwRS marked, 12 files on the marker baseline", passed. `fnm exec -- just requirements-lint`: every step passed (0 projections would change; 108 StRS, 749 citations; two title-length warnings on EDIT-139/140, not from this CR). `git diff 1b846272 HEAD --stat -- 'scripts/*baseline*' .secrets.baseline`: empty. `just check` as a whole: `work/gates/check-before-push.log` at c85abb2.

C13 holds, 31a7bca. `gh pr checks 848` (run 52201643057): 18 pass, the rest skipped as on any PR; `static-unit` "check: unit passed (298.1 s)". `visual-3` 288 s here, 315 s at c85abb2, 303 s on the base; under 540 s. The PR gives the walk times.

C14 holds as amended by the owner's standing rule (small product fixes with a test), carried from c85abb2: the delta touches no `src/` and no StRS.

C15 holds, carried from c85abb2: MYST-001 StRS untouched; `requirements-lint` at 31a7bca still counts 749 citations, all valid.

Owner's answer, emphasize-lines: holds, 31a7bca. SwRS MYST-002 S2 now says `:emphasize-lines: 11`, "second line, shown as line 11". `probe3.js` with `{code}`, `{code-block}` and `{code-cell}`: lines 10, 11, 12, line 11 emphasized, the same on base and head. No behaviour change.

Owner's answer, requirement rows: holds, 31a7bca. SwRS MYST-003 S2 now states what the preview does: `probe3.js`, an `{admonition}` of no kind is titled Admonition and keeps its body; `{my-admonition}` gives one unresolved block with "Directive {my-admonition} is not available outside a full build.", no panel; same on base.

Product fixes by the real flow, carried from c85abb2: `src/` is unchanged (`work/verifier/evidence/before-after.md`).

## The look
No new image. The six images of `work/verifier/evidence/` were each opened at c85abb2: no username, home folder or path.

## Description pass: the rest
The body renders (9 sections, 5 tables, 3 folds, one diagram, no image). The title matches the diff. The posted body holds no local path. PR draft, mergeable, head 31a7bca.

Wording: Deliverables: "(StRS MYST-001 S1) are written" -> "are written"
Wording: Changes: "" -> "- Two requirement rows that contradicted the product are corrected, the behaviour unchanged: emphasized lines are given by the displayed numbers, and an unregistered directive name shows the \"not available outside a full build\" block."
Wording: Autonomous decisions: "- Two requirement rows that contradicted the product are corrected, the behaviour unchanged: emphasized lines are given by the displayed numbers (SwRS MYST-002 S2), and an unregistered directive name shows the \"not available outside a full build\" block (SwRS MYST-003 S2)." -> ""
Wording: Autonomous decisions: "SwRS GFM-015 states it in a new sentence and scenario S8" -> "the alert requirement states it in a new sentence and scenario"
Wording: Known gaps: "The new acceptance scenario SwRS GFM-015 S8 is proposed, not yet reviewed." -> "The requirement scenario added for that alert rule is proposed, not yet reviewed."
Wording: Test plan: "- [ ] Review" -> "- [x] Review: approved at c85abb2; the last requirement and test changes approved, committed as 31a7bca"
Wording: Test plan: "CI green at c85abb2, and the [run of the real VS Code jobs on the branch]" -> "CI green at 31a7bca, and the [run of the real VS Code jobs on the branch at c85abb2]"
Wording: Test plan: "`visual-3`: 303 s before, 315 s here" -> "`visual-3`: 303 s on the base, 315 s at c85abb2, 288 s at 31a7bca"
Wording: Test plan: "Local gates at c85abb2:" -> "Local gates at c85abb2 (since then only requirement text and one unit test changed):"
Wording: Test plan: "A search of the bench walks for posted messages, hooks and controller or session calls" -> "A search of the bench walks (`grep -nE \"postMessage|Hook|controller|session\\.|executeCommand|vscode\\.|send\\(\" test/walks/myst.test.ts`)"
Wording: Changes (walk breaks fold): "match `unknown-directive.md: Directive {autoclass}`" -> "match `unknown-directive.md:3: Directive {autoclass}`"
Wording: Changes (walk times fold): "Walk times (ms)" -> "Walk times (ms), local Windows run before the last review fixes"
