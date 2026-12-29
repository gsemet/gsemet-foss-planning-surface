# CR-731 verification

Result: VERIFIED
Head: cee9df6b3b6bcf3db0ce8f6125f14f677a3c98d1
open: none
Left for the opener of PR 881: push the pictures of `verifier/evidence/` and link them in Impacts (C13).

## Basis

All claims judged at SHA cee9df6b3b6bcf3db0ce8f6125f14f677a3c98d1 (cee9df6). Full pass. Paths below are under `work/` unless they start with `test/` or `docs/`.

- `git rev-parse HEAD`: cee9df6b3b6bcf3db0ce8f6125f14f677a3c98d1; `git status --porcelain`: 0 lines. `git log origin/main..HEAD`: one commit.
- `gh pr view 881`: OPEN, draft, head cee9df6, every check SUCCESS or SKIPPED (rechecked 2026-12-29 04:29 UTC). PR CI run 52443201323: success.
- Heavy run 52443287963 at cee9df6, attempt 2: success, rendering-core and toolbar-navigation included.
- Before first push at cee9df6: `just check`: pass, `gates/check-cee9df6b.log` (first line `check: format passed (0.4 s)`, last `check: passed`). `chantier handoff CR-731`: no long gate configured.
- My probes (`verifier/`): `probe.js` (real flow in the web Studio), `extra.js`, `kinds.js`, `cost.js`, `before.js`, `shots.js`, each with its log. CI logs saved as `verifier/ci-*.log`.

## Claims

C1 PASS. `ci-visual-162231259925.log`: "CR 731 C1: what is listed is what Mermaid draws, for the samples and the visual fixtures" passed. Read in `test/page/diagramTypesInChromium.test.ts`: deep equality of listed and drawn boxes, arrows, groups but Never-an-element and the outer namespace; fails on a sample that lists none; samples hold `bar ()-- foo` and `foo2 --() bar2`. The flowchart tests of the same run passed (185 pass, 0 fail, 0 skipped).

C2 PASS. `ci-static-unit.log`: "check: unit passed (383.6 s)". Read `test/core/comments/elementSources.test.ts`: element, id, ends, text and positions per form and type; front matter, comments, non-element statements; other type and unreadable give none; Never-an-element not listed; [*], choice, fork, join transitions and the interface link listed; an interface-only name has no box, a declared class has one. The known gap of the PR (a few composite state statements split over two lines give no element) is within the spec rule that a source not read in full gives none.

C3 PASS. Same run and file: per type, renamed label, id or end (with and without label), deleted element, repeated same text, reworded lone element found, reworded among several not found.

C4 PASS. `test/core/comments/elementSourcesCost.test.ts` (17 hostile shapes, characters read, ratio at most 1.1) passed in the unit run. `node cost.js <worktree>` (`cost.log`), 34 more shapes from about 10k to 40k and more characters: all linear (ratio about 4 or less for 4 times the size; largest 17.7 ms for 150,900 characters).

C5 PASS. `node probe.js` (`probe-light.log`, `saved-document-light.md`): box, arrow, arrow label, group per type outlined on hover and pick, Comment saved the target, highlight shown, 27 threads; the box quotes the source; a message inside `alt` and the interface link picked; each drawing of a participant picks, 2 outlines and 2 highlights. Offered nothing: sequence note, alt frame and title tab, activation bar, lifeline, transparent box, class note, state end point, choice point, note and note link. Class note link and interface circle: only the surrounding namespace. State start point, fork and join bars: only the arrow within reach. Concurrent region: only the composite state. CI: the three "CR 731 C5" tests passed (1.5 CSS px, button and shortcut, both drawings open the thread).

C6 PASS. `ci-static-unit.log`; read in `test/session/diagramCreate.test.ts`: "CR 731 C6" create and Set target per type and kind: diagram unchanged, only the target changes on Set target (one applied edit), a refused one leaves the document byte for byte with the shipped alert; one undo step on create is asserted by the file's first test. Probe: "diagram fences byte-identical to the original: true (5 fences)".

C11 PASS. `node extra.js` (`extra.log`): 0 offered for `seq.mmd`, `cls.mmd`, `sta.mmd`, `er.mmd`, pie, mindmap, gantt, journey, gitGraph, requirement, block and a failed diagram (inline sequence control: 38 of 59); edit mode: 0. `node kinds.js` (`kinds.log`): PlantUML, Vega-Lite, Excalidraw, Draw.io all rendered, 49 clicks each, 0 offered (control 10). Copy and HTML export (`extra-b.log`): unchanged by a pick and, `<style>` apart, hold no overlay attribute. `ci-visual-162231259925.log` passed, for flowchart file, included content, old side, edit mode, failed diagram and read-only Studio: "a failed diagram, a diagram file, included content...", "comments off by the setting...", "the old side of a comparison card offers nothing", "a box on an element keeps its text..., and nothing is offered outside reading", "CR 731 C11: ...".

C12 PASS. `ci-int-162239959322.log` (integration (2), heavy run 52443287963): "passed: real-input/comment-sequence-message (3670 ms)". Read `test/integration/realInput/diagramPick.ts` and `run.ts`: hover outline, mouse comment saved with `element="arrow" from="A" to="B"`, source unchanged, one highlight, one undo restores.

C13 PASS on the pictures; posting them is pending. `verifier/evidence/before-after.md`: after sheets light and dark show a highlighted and a picked element per type beside a flowchart, same look; before sheets on c83b8613 (`before.log`: Comment 1 on flowchart, 0 on the four types). CI `ci-visual-162231259992.log`: v59 to v66 passed. PR 881's body holds no picture yet; its description was not judged (full pass).

C14 PASS. `cfmSpecExamples.test.ts` and `writingSkill.test.ts` run in the passing unit step. `git diff c83b8613 -- docs/cfm/0.1`: empty. `docs/cfm/0.2/index.md`, `docs/user/review-comments.md`, the writing skill, `skills/review/SKILL.md` (`wc -l`: 160), glossary and CHANGELOG updated; a grep for "flowchart" found no text saying only flowchart elements can be commented.

C15 PASS. `ci-static.log`: "check: requirements-lint passed (195.1 s)", check-requirement-ids passed. StRS diff: exactly the two StRS-MDOKFSTUDIO-REVIEW-002 texts, word for word as the spec, plus approval stamps and generated link titles. The 15 changed SwRS each have source and test markers.

C16 PASS. Shipped flowchart tests passed (unit and visual CI, 0 skipped). Diff of the older tests: the refused type became mindmap (`diagramTarget.test.ts`, `diagramCreate.test.ts`) or pie (`diagramPickInChromium.test.ts`, `flowchartElementsInChromium.test.ts`); the PR says why. Other edits weaken no assertion (helper reader, optional id/from/to comparison, pinned CSS size and hash for a comment word, scenario count).

C17 PASS. `just check` passed before the push (`gates/check-cee9df6b.log`), PR CI green at the same commit.

C18 PASS. `ci-static-unit.log`; read "CR 731 C18" in `test/session/diagramCreate.test.ts`: per type, a moved element is saved at its new place; changed text, id or end is a conflict that writes nothing, with the shipped alert and the typed text kept.

C19 PASS. `elementSourcesCost.test.ts` passed; my own run (`cost.log`): for sequence, class, state and ER, 500 arrows list elements (502 in all), 501 list none.

C20 PASS. PR 881, "Notes for review": Chromium with the locked Mermaid ties a sequence `box` frame and an ER `subgraph` to their source, so both can be picked. Probe confirms: both picked and saved (`saved-document-light.md`).

## Pictures looked at

Ten pictures of `verifier/evidence/`, each opened once: no user name or home folder, only the made-up user; light and dark really differ; highlight and pick look as on the flowchart. In dark, the light labels of a `box Aqua` sequence diagram read poorly on cyan, the same on the base: not this CR's.
