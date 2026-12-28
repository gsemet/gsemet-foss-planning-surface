# CR-717 verification, full pass at the committed local head (not pushed)

Result: VERIFIED. No claim failed; five are UNVERIFIED, all for want of a push or a heavy run.
Head: 5265e89c5aaaf2e14734324fe2dacb9991b45e65

- UNVERIFIED: C1 (`just check` at this head)
- UNVERIFIED: C10 (pictures attached to the PR)
- UNVERIFIED: C11 (security scan and sizes)
- UNVERIFIED: C12 (`static-windows-unit` at this head)
- UNVERIFIED: C13 (heavy CI at this head)

Before the push: the head does not contain today's `origin/main` (68d0e104) and needs a rebase.

## How this was judged

- Worktree clean, `git rev-parse HEAD` = 5265e89c. `git merge-base --is-ancestor origin/main HEAD`: exit 1.
- `gh pr view 858`: OPEN, draft, head c35968c2 (older than this head). CI results below from c35968c are STALE.
- Gate: `chantier handoff CR-717`: rounds 7 of 7, r7 approved at 001904c8 and committed as 5265e89c; no long
  gate in `chantier.yaml`. No `before first push` pass at 5265e89c exists in the CR folder.
- Targeted tests were run here (way out: the CR changes what these checks cover), after
  `npm run compile && npm run bundle`. For each file `<t>`:
  `node --import ./scripts/register-myst-patches.mjs --test --test-reporter=spec out/test/<t>.test.js`.
  Log: `work/gates/verifier-targeted-5265e89c.txt` (ends with the SHA and `wait-end exit=0`).
  `just check`, the security scan and the whole visual campaign were not run.

## C1 `just check`, both major versions, no `mermaidAPI` or `themeCSS`

C1 UNVERIFIED (the `just check` part). SHA 5265e89c.

- Proven: `grep -rnE "mermaidAPI|themeCSS" src/` prints nothing, exit 1.
- Proven: `package-lock.json` holds `mermaid 13.0.0` and `@vscode/test-electron 4.0.0`; `package.json` asks
  `^13.0.0` and `^4.0.0`.
- Not proven: `just check` at this head. It is the Driver's run before the first push. The last pass,
  `work/gates/r6-just-check.txt` (first line `check: format passed (1.7 s)`, then `check: passed`), ran before
  the round 7 source change (`mermaidSequenceNotes.ts`). `work/coder/r7.md` says round 7 did not run it.

## C2 the elements Studio lists are those Mermaid 13 draws

C2 VERIFIED. SHA 5265e89c.

`page/flowchartElementsInChromium`: tests 2, pass 2, fail 0. It reads names from each drawn SVG (`data-id` of
`g.node`, `g.cluster`, `g.edge`) and `deepEqual`s them with what `readFlowchart` lists, for the samples and at
least 8 visual fixtures.

## C3 picking and stored threads on the elements

C3 VERIFIED. SHA 5265e89c.

- `page/diagramElementsInChromium`: 4 pass, 0 fail. Stored threads with the names used before the upgrade
  (`B`, `L_B_C_0`, `subGraph0`, `two`; unchanged by the CR) are highlighted where the element is drawn.
- `page/diagramPickInChromium`: 15 pass, 0 fail. Outline where drawn at three zooms and with `:width:`, click
  and shortcut (on an arrow's label too) write the comment.
- "Fails if only the type errors are fixed": `node work/scratch/verifier-final/oldnames_probe.js`, log
  `work/gates/verifier-c3-oldnames-5265e89c.txt`. In a Mermaid 13 flowchart the Mermaid 12 lookups of
  `origin/main` find 0 of 3 boxes, 0 subgraphs, 0 arrows, 0 arrow labels; `data-id` finds 3, 1, 2, 1.

## C4 labels fit at 20px and at an author's 28px

C4 VERIFIED. SHA 5265e89c.

`page/mermaidLabelFit`: 1 pass (light and dark, the SVG on its own; it `deepEqual`s the six labels found, so
finding none fails). `page/mermaidCompact`: 12 pass, including "a diagram that sets its font size to 28px is
drawn and shown at 28px ... with no label cut" and "no label is cut in the image, in both themes".

## C5 the results of 3.3, and author colours

C5 VERIFIED. SHA 5265e89c.

`page/modules/mermaidTheme` 9 pass (treemap tints 0.25 and 0.2, label colours). `page/mermaidCompact` 12 pass
(edge label background, 4.5:1 contrast, borders at most 1px, light shadow). `chartCsp` with
`--test-name-pattern="Mermaid"`: 3 pass (Sankey palette, treemap labels and tints, `classDef` colours kept).

## C6 ELK, hand drawn look and math by their plugin

C6 VERIFIED. SHA 5265e89c.

- `page/mermaidPlugins`: 3 pass. Each of `layout: elk`, `flowchart-elk`, `look: handDrawn`, `$$` differs
  from the plain drawing (`test/shared/mermaidPluginDrawings.ts`).
- The warnings, which that test does not read: `node work/scratch/verifier-final/warnings_probe.js`, log
  `work/gates/verifier-c6-warnings-5265e89c.txt`. Registered as the page registers them, `warnings` is `[]`
  for all four. Control with nothing registered: `ELK_NOT_INSTALLED` (twice), `LOOK_REMOVED`,
  `MATH_NOT_RENDERED`.
- Not covered: the spec's host table repeats C6 on the embed package (job `embed`). Not run at this head;
  green at c35968c only (STALE).

## C7 no policy violation, no network request

C7 VERIFIED. SHA 5265e89c.

`page/mermaidPlugins`, "a diagram of each type draws with no violation of the page's policy and no network
request": pass. A search of `test/visual/` finds the types flowchart, graph, sequence, state, treemap and
sankey; the test draws all of them.

## C8 a broken diagram is reported at its true line

C8 VERIFIED. SHA 5265e89c.

`build/checkUseCaseDiagrams`: tests 9, pass 8, fail 0, skipped 1. "the reported line is the true file line
after comment lines and a directive" passes. The skip ("no requirements chunks here") is another test.

## C9 the error box of a broken diagram

C9 VERIFIED. SHA 5265e89c.

`page/diagramFileErrors` 3 pass (Mermaid's message under "Show the parser error").
`page/modules/mermaidError` 4 pass (same command; "Unable to render Mermaid diagram" in one box).
`src/page/modules/mermaidError.ts` holds both strings word for word. `page/mermaidTextLimit` 1 pass.

## C10 pictures in light, dark, cream and high contrast

C10 UNVERIFIED (attachment only). SHA 5265e89c.

- Proven: captured at this head and the differences listed in `work/verifier/pictures.md`: 24
  `verifier/evidence/*-final.png` (before ef8600c1, Mermaid 12.4.1; after 5265e89c) and 19
  `ci-*-head.png` of the visual scenarios. `npm run visual:render`, then `capture.py` with 19 `--scenario`:
  `"status": "passed", "scenario_count": 19, "screenshot_count": 19` (`work/gates/verifier-visual-5265e89c.txt`).
- Not proven: attached to the PR. The head is not pushed.

Look at each image (all opened): no username and no home folder in any form; the only paths are made-up
relative ones (`diagram-files/gone.mmd`). No text cut or outside its picture.

The five earlier regressions:

1. Sequence note text spilling out of its box: fixed (four themes).
2. Gantt dark, done-task label unreadable: fixed.
3. High contrast, labels no longer following forced colours: remains, now on purpose. The CSS sets
   `forced-color-adjust: none` on the picture and `CHANGELOG.md` says it looks as without forced colours.
   Chromium emulation only.
4. ER dark, optional circle filled white: fixed.
5. Mindmap underline under each node: fixed.

For the owner's eye, no claim fails on them: gantt text is about 10 % smaller (the chart is scaled to the
column; date axis about 6 px); sequence loop title wraps to two lines; mindmap layout is now a tree; pie dark
contrast is low before and after.

## C11 security scan and sizes

C11 UNVERIFIED. SHA 5265e89c.

`just security-scan` not run (the Driver's or CI's, and the owner asked for no heavy runs). Job `security`
green at c35968c, run 52275189307: STALE. Sizes not measured again at this head; `work/pr-body.md` gives
earlier figures. The PR description is not judged.

## C12 `static-windows-unit` and its unit step time

C12 UNVERIFIED. SHA 5265e89c (no CI run: not pushed).

STALE, at c35968c: run 52275059217 success, unit step 466 s; run 52275189307 success, unit step 290 s.
Reference: 274 s of run 52115401433.

## C13 heavy CI with test-electron 4 and perf under the maximums

C13 UNVERIFIED. SHA 5265e89c (no CI run: not pushed).

STALE: run 52275189307 (`workflow_dispatch`, c35968c) success for integration (1 to 3), acceptance, perf and
stress (1 and 2).

## C14 CHANGELOG

C14 VERIFIED. SHA 5265e89c.

`grep -n "Mermaid 13" CHANGELOG.md`: line 5, under `## Unreleased`, "Studio draws Mermaid diagrams with
Mermaid 13 (it was Mermaid 12)".
