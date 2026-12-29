# CR-733 verification

Result: VERIFIED (the specification, at this head). The PR description was audited apart: fix it before ready.
Head: 78337cd495beb1a9d44e5a05b573e5eefb9fdc2e
open: none
Read also: "Product limits found" (2) and "PR description audit".

## Common proof

All judged at 78337cd. "Before" is 68d5de919fd3f5b1fc4f3d3c511b9c22f09c9450; diff judged: `68d5de919..78337cd`.

- CI, pull request run 52552957833 (head 78337cd): conclusion success. Job `visual` 162600041460 runs `test:breakout` with Chromium required: `tests 244, pass 244, fail 0, skipped 0`, 20 of them named `CR 733`, all passed. Job `static-unit` 162599833085: `check: unit passed (436.2 s)`. Job `static` 162599832087: `check: requirements-lint passed`, `check-no-merge-commits: passed`.
- CI, heavy run 52553164928 (head 78337cd): `completed success`, attempt 2, every job success (`release-check`, `toc-loop`, `tag-release`, `pages`, `release` skipped). Attempt 1 failed on `comment-anchors` (undo timeout) and `editing-011` (palette switch); neither has a diagram.
- Run here, one file at a time (`node scripts/node-test.mjs unit out/test/<file>`), all exit 0, 0 skipped: core/comments/plantUmlSources 17/17, plantUmlSourceCost 32/32, diagramTarget 23/23, session/plantUmlComments 3/3, session/diagramFileComments 12/12, page/plantUmlTieCost 5/5, core/render/cfmSpecExamples 133/133, core/render/writingSkill 17/17.
- My probes (`verifier/probe/`, logs `verifier/*.log`): real session and page, built-in engine, own sources. Six types, 67 drawn parts: 64 offered at the head (the 3 others are `return done` and two `[*]`), 0 at the base (no outline, no button). Save run: 156 comments saved over four logs, every diagram block byte-identical, 0 slice mismatch, 0 "target not found" badge. The `wrong N` and `RANK MISMATCH` words in the `save-head-*.log` files are a fault of my probe (it took the section number for the rank; `diagram="1"` is right, the markers hold one diagram).
- Gate: no long gate is defined (`$CHANTIER handoff CR-733`: "none in chantier.yaml"). Last local gate log `work/gates/pre-push-check.log` (at f812bf5) is `FAILED (unit)`; see C20.

## Claims

C1: VERIFIED. CI `visual`: "CR 733 C1: what is listed is what the engine draws, for the samples of every type" and "... for the visual fixtures" passed. Probe: listing equals drawing on my six types and on autonumber, activate/destroy, generics and a source with no `@startuml`.
C2: VERIFIED. plantUmlSources 17/17 (the C2 tests per type, other types, `object`, unreadable, 500/501 arrows in plantUmlSourceCost).
C3: VERIFIED. plantUmlSources "C3: a thread finds its element again by its id or ends, then its text" and "... read in a fence and a directive, and none in a diagram file" passed.
C4: VERIFIED. plantUmlSourceCost 32/32 (19 "characters read per character" shapes, 9 time-growth shapes).
C5: VERIFIED. CI `visual`: the four `CR 733 C5` tests passed (outline where drawn, button and shortcut, highlight, both participant drawings, `alt`/note/start point offer nothing, a highlighted element opens its thread with no new comment offered). Probe: outline, button, box quoting the source, highlight on each type.
C6: VERIFIED. CI: "CR 733 C6, C21, C28" passed; plantUmlSources C6. Probe `macros`: what a procedure, a definition and a `$variable` make offers nothing, `Own` and `Kept` and their links are offered. One case outside the claim's diagram: limit 2 below.
C7: VERIFIED. CI: both `CR 733 C7` tests passed. Probe (`c7.js`, preview dark): `newpage`, two `@startuml` blocks, `!theme`, `scale`, `title`; a participant first written after `newpage` is not offered (the PR's known gap).
C8: VERIFIED. CI: "CR 733 C8, C23, C27" passed. Probe `parallel`: each link quotes its own line; `parallelinc`: with an include adding a link, none is offered.
C9: VERIFIED. session/plantUmlComments C9 (create and Set target, each type) passed.
C11: VERIFIED. session/diagramFileComments "CR 733 C11" passed, diagramTarget 23/23, CI "C11: the page counts Mermaid and PlantUML diagrams and a diagram file in one rank".
C13: VERIFIED. CI: "C13, C25: on a drawing of a JAR or of a plantuml command, a box, an arrow and a group are picked" and "C13: a drawing with no element information offers no element" passed (test programs). A real JAR or `plantuml` command is not checked, as the specification states; PR and user page say so.
C14: VERIFIED. CI: the three `CR 733 C14` tests passed (other types, failed diagram, `.puml`, included content, edit mode, old side of a comparison, copy and HTML export). Probe: an object diagram offers nothing.
C15: VERIFIED. Heavy CI green (above). The scenario ran in real VS Code: job `integration (2)` 162600585807 (run 52553164928), `2026-12-29T15:39:45Z passed: real-input/comment-plantuml (3845 ms)` (log in `work/scratch/ci-verify/`).
C16: VERIFIED as pictures; attaching them to the PR is not done yet (the step after this pass). `evidence/c16/` (12: six types, light and dark, highlight and picked arrow) match CI's renders at 78337cd (v69 light, v78 dark) and the look of Mermaid's (v59, v60): same outline, button and highlight.
C17: VERIFIED. cfmSpecExamples 133/133, writingSkill 17/17; `git diff 68d5de919..HEAD -- docs/cfm/0.1` is empty.
C18: VERIFIED. CI `static` requirements-lint passed. The StRS diff changes the two approved sentences (word for word the specification's) and `approved_at` only. SwRS REVIEW-084, 087 to 092 each have `@implements_req` in `src/` and `@tests_req` in `test/`.
C19: VERIFIED. Head stacked on the `.mmd` change (68d5de919); every CI test job passed there. One existing assertion changed (diagramTarget: a PlantUML diagram now lists participant B) and the PR says why. Other edits of existing tests are lists, counts and moved helpers.
C20: VERIFIED by green CI at 78337cd (pull request and heavy runs; `static` and `static-unit` run every step of `just check`). The local `just check` before the first push, at f812bf5, failed on one new timing test (handoff note) and was not repeated at 78337cd; the PR says so.
C21: VERIFIED. CI "C6, C21, C28" passed. Probe: `Foo` from the include offers nothing, `Bar` and the arrow are offered.
C22: VERIFIED. plantUmlSources C22 passed. Probe `outer`: `[-> A`, `A ->]`, `?-> A`, `A -> A` and the reversed forms each quote their own message, stored ends `[`, `]`, `?`; `return`, with and without text, offers nothing.
C23: VERIFIED. CI "C8, C23, C27", plantUmlSources "C23, C27" passed. Probe: choice, fork, join, end, `[*]`, ports and link circles offer nothing, their arrows are offered, a declared `() x` is a box.
C25: VERIFIED. CI: "C13, C25" and "C25: with Foo on another line of the included file, the drawing of a JAR offers nothing for it" passed (test program in the JAR's place).
C26: VERIFIED. session/plantUmlComments C26 (each type: moved element followed, changed one refused) passed.
C27: VERIFIED. CI "C27: the relation an association class cuts is tied to nothing" passed. Probe: diamond offers nothing and its links are offered; `shop` of `shop.cart` nothing, `shop.cart` offered; both halves and the association nothing, `A`, `B`, `C` offered.
C28: VERIFIED. CI "C6, C21, C28" passed. Probe: same line number in the include, `Foo` nothing; another line number, `Foo` offered.
C29: VERIFIED. plantUmlSources C29 passed; `PLANTUML_INCLUDE_LINE` (`src/core/render/plantUmlIncludeLine.ts`) is imported by both `plantUmlIncludes.ts` and `src/core/comments/plantUmlLines.ts`.
C30: VERIFIED. Read at the head: `docs/user/review-comments.md` ("With your own PlantUML JAR": built-in engine only, a click can land on a neighbouring element) and `docs/user/plantuml.md` (built-in engine only); review-comments.md and `docs/cfm/0.2/index.md` name the three P8 cases.

## Product limits found (not claim failures, not in the PR's known gaps)

Both follow the specification's written rules; the owner may want them listed.

1. False negative, safe side. Source `!ifdef DEBUG` / `class Foo` / `!endif` / `class Bar` / `class Foo` / `Foo --> Bar` (DEBUG not defined): box `Foo` is drawn and written in the diagram but not offered; `Bar` and the arrow are. Log `verifier/c7-head.log`, `deadbranch`.
2. Comment tied to a line that draws nothing. A link written inside a false `!if`/`!ifdef` branch while a macro or an `!include` draws a link between the same ends (1 written = 1 drawn): the drawn link, which the diagram's live text does not write, is offered, and the stored `start`/`end` are those of the line in the dead branch. Seen twice: `falsebranch` (`class A`, `class B`, `!ifdef DEBUG`, `A --> B`, `!endif`, `!include wiring.puml` that draws `A --> B`; stored 5:3-5:5) and `conditional` (same with a procedure and `!if $legacy`; stored 9:3-9:5). Logs `verifier/save-head-outer.log`, `save-head-marks.log`; sources `verifier/probe/docs.js`.

No security finding (no hang, crash or bypass seen).

## Pictures

- Before and after: `work/verifier/evidence/before-after.md` (16 pictures), which names the 6 to attach with their captions.
- The look: my 16, the coder's `evidence/c16/` (12) and `evidence/c5/` (6), and CI's v59, v60, v69, v78 were each opened: no username, no home folder. The c5 pictures show highlights on a box, an arrow and a group, as the head does.

## PR description audit (https://github.com/gsemet/markdown-okf-schema-studio/pull/906, as posted)

Not part of the verdict above (a full pass does not judge it); posted body equals `work/pr-body.md`. It would not pass the closing check as it is:

- Differs from fact: "the real VS Code scenario has not run yet" (Test plan) and "The real VS Code scenario has not run." (Known gaps). It ran and passed (C15).
- Impacts has no picture ("Pictures, light and dark, follow the verification.") for a visible change.
- Unchecked "CI green" although green at 78337cd; "Stacked on ... (#891)" is out of date (#891 is merged into its base branch).
- The rest matches the diff: types and elements, non-targets, the two approved sentences, the changed assertion, the recorded decisions. The "10 lines or more" engine gap is recorded as confirmed in `work/coder/r1.md` and covered by the C7 test.
- State of the PR, not of the body: draft, base `main`, `mergeable: CONFLICTING`. `main` (fe8faaf1a) does not contain 68d5de919, so a rebase is needed; the head will move and this verdict is for 78337cd only.

Wording: Test plan: "the real VS Code scenario has not run yet" -> "the real VS Code scenario passed in the heavy CI run at 78337cd"
Wording: Known gaps: "- The real VS Code scenario has not run." -> ""
Wording: Test plan: "- [ ] CI green" -> "- [x] CI green: pull request checks and heavy run 52553164928 at 78337cd"
Wording: Impacts: "Pictures, light and dark, follow the verification." -> "the six pictures of before-after.md with their captions"
Wording: Internal references: "Stacked on the pull request for diagrams kept in `.mmd` files (#891)." -> "Built on the pull request for diagrams kept in `.mmd` files (#891), merged into its base branch."
Wording: Known gaps: "" -> "- A link written in a false `!if` or `!ifdef` branch and drawn by a macro or an include between the same ends is offered, and its comment points at the line in the branch. A box first written in such a branch is not offered."
