# CR-733 verification (delta pass after the rebase onto main)

Result: VERIFIED at this head (specification and posted description); CI at this head is not read.
Head: b1374aa773381a9d29c82b93e256438fb1828593
open: C20 UNVERIFIED: CI at b1374aa not yet read (queued); the Driver reads it.
Wording: 3 items, under "PR description".

## Common proof (delta)

- Judged at b1374aa, base 9108e58; earlier full pass at 78337cd, base 68d5de9. Claims below say which proof is new and which is carried.
- `git range-diff 68d5de919..78337cd49 9108e58b3..b1374aa77`: commits 2 and 3 `=`; commit 1 differs only by the `CHANGELOG.md` resolution and the pinned scenario count. The patch's `src/` is unchanged; only the code around it moved (`git diff 68d5de919..9108e58b3 -- src`: context tags, unclosed fences, crafted-document bounds, Vega labels, editor rules, paths).
- `npm run compile`: exit 0. `npm run bundle:web-host`: exit 0.
- Run here, one file at a time with `node scripts/node-test.mjs <suite> out/test/<file>.test.js`, all exit 0, 0 fail, 0 skipped:
  - unit: core/comments/plantUmlSources 17/17, plantUmlSourceCost 32/32, diagramTarget 23/23, inFilePlacement 37/37; session/plantUmlComments 3/3, diagramFileComments 12/12, commentWorkerHosts 31/31; page/plantUmlTieCost 5/5; core/render/cfmSpecExamples 133/133, writingSkill 17/17, diagramKindsNested 10/10; site/e2eGroups 4/4.
  - breakout (Chromium): page/plantUmlPickInChromium 8/8, plantUmlTiesInChromium 9/9, plantUmlDrawnByHostInChromium 3/3, diagramTypesInChromium 5/5, diagramPickInChromium 19/19, diagramElementsInChromium 4/4, flowchartElementsInChromium 2/2.
- Probe of the real flow (real session and page, built-in engine; `verifier/probe/`, logs `verifier/*-b1374aa-*.log`):
  - new set `move`, next to what main now reads differently: a diagram between `<context>` tags written under a paragraph, one after a context block, one between horizontal rules, one after a Vega-Lite chart, one with `!include` before an unclosed fence. 18 drawn parts: 17 offered (the 18th is `Foo`, written by the include only, as C21 asks). 15 comments saved, 0 slice mismatch, every diagram block byte-identical, 0 badge.
  - sets `six` (60 saved) and `outer` (18 saved): the logs differ from the 78337cd ones by the timestamps only. The `wrong N` and `RANK MISMATCH` words are the same probe fault as before (section number taken for the rank).
- CI: `gh pr checks 906` at b1374aa: every job pending or skipped; heavy run 52836096092: `queued`. Not waited for.
- No full suite, no `just check` run here. No security finding.

## Claims

C1: VERIFIED at b1374aa: plantUmlPick/Ties/DrawnByHost 20/20 (the `CR 733` Chromium tests); probe `six` offers as at 78337cd.
C2: VERIFIED at b1374aa: plantUmlSources 17/17, plantUmlSourceCost 32/32.
C3: VERIFIED at b1374aa: plantUmlSources 17/17.
C4: VERIFIED at b1374aa: plantUmlSourceCost 32/32, plantUmlTieCost 5/5.
C5: VERIFIED at b1374aa: plantUmlPickInChromium 8/8; probe outline, button and highlight.
C6: VERIFIED at b1374aa: the Chromium files above, plantUmlSources.
C7: VERIFIED at b1374aa: the Chromium files above.
C8: VERIFIED at b1374aa: the Chromium files above.
C9: VERIFIED at b1374aa: session/plantUmlComments 3/3.
C11: VERIFIED at b1374aa: diagramFileComments 12/12, diagramTarget 23/23, probe (chart before a commented diagram: `diagram="1"` in its markers).
C13: VERIFIED at b1374aa: plantUmlDrawnByHostInChromium 3/3 (test programs; no real JAR, as the specification states).
C14: VERIFIED at b1374aa: the Chromium files above (edit mode, `.puml`, included content, other types).
C15: VERIFIED, carried from 78337cd: the scenario passed in real VS Code (heavy run 52553164928, `real-input/comment-plantuml`); the patch's `src/` and `test/integration/` are unchanged by the rebase. Not yet run at b1374aa.
C16: VERIFIED, carried from 78337cd: rendering code unchanged; the six posted pictures are byte-identical to the ones looked at then.
C17: VERIFIED at b1374aa: cfmSpecExamples 133/133, writingSkill 17/17.
C18: VERIFIED, carried from 78337cd: the patch's requirement files are unchanged; only `requirements/tiers/log.md` was auto-merged with main's entry.
C19: VERIFIED at b1374aa: the Mermaid types, flowchart, `.mmd` and `CR 733` files above all pass on the head rebased onto main, which holds the `.mmd` change.
C20: UNVERIFIED: CI at b1374aa not yet read. At 78337cd both CI runs were green; `just check` before the first push failed on one new timing test (Driver's note at f812bf5).
C21: VERIFIED at b1374aa: the Chromium files above; probe `move` (`Foo` of the include not offered).
C22: VERIFIED at b1374aa: plantUmlSources; probe `outer` as at 78337cd.
C23: VERIFIED at b1374aa: plantUmlSources and the Chromium files above.
C25: VERIFIED at b1374aa: plantUmlDrawnByHostInChromium 3/3.
C26: VERIFIED at b1374aa: session/plantUmlComments 3/3.
C27: VERIFIED at b1374aa: plantUmlTiesInChromium 9/9.
C28: VERIFIED at b1374aa: the Chromium files above.
C29: VERIFIED at b1374aa: plantUmlSources 17/17.
C30: VERIFIED, carried from 78337cd: the user pages are unchanged by the rebase.

## Product limits

The two limits of the 78337cd pass (a box first written in a false branch is not offered; a link written in a false branch and drawn by a macro or include is offered) are now both in the PR's Known gaps.

## PR description (https://github.com/gsemet/markdown-okf-schema-studio/pull/906, as posted, checked at b1374aa)

Passes. Head b1374aa, base `main`, draft, `MERGEABLE`. The six pictures answer 200 and are byte-identical to `verifier/evidence/` (the look of 78337cd holds; not reopened). The claims match the diff; "Review: diff approved at b1374aa" matches the Driver's note; "CI green" is unchecked; #891 is `MERGED` and main holds its change. No `issue:` line in the CR.

Wording items, none blocking:

Wording: Test plan: "- [x] Local gates:" -> "- [ ] Local gates:"
Wording: Test plan: "it was not repeated after the rebases" -> "it did not pass as a whole and was not repeated after the rebases"
Wording: Test plan: "the real VS Code scenario passed in the heavy CI run at 78337cd" -> "the real VS Code scenario passed in the heavy CI run at 78337cd, before the rebases onto main, which did not change it"
