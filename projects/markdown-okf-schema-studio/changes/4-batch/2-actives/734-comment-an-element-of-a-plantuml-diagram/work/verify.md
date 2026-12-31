# CR-734 verification: NOT VERIFIED

Head: 23e14bb659e2bebd0e4fd1a2c3c8f466e939fb7b

- FAILED C14: the real VS Code walk of DIAG-007 S3 fails at this head (heavy run 52972540848, job `acceptance (diagrams)`); see "C14".
- FAILED C17: that same step carries the base and `.mmd` assertions, so it does not pass; see "C17".
- UNVERIFIED C13 (heavy-green part only): the heavy run is red; the C13 scenario itself passed; see "C13".

The product behaviour is shown right in Chromium and in the C13 real window. The one defect found is in the CR's own test code.

## Proof, common

Judged SHA for every claim: 23e14bb (PR 922 head, `gh pr view 922 --json headRefOid`; unchanged at the end). Base: 1afa4b3.

- PR CI: `gh pr checks 922` at the head: every run job pass (checks, static*, security, embed, equality 1-4, visual*, viewer-graph, report); real VS Code jobs skipped. Run 52970678291: success.
- Unit results: artifacts of that run, `unit/tests-unit.xml` (Linux and Windows): 9718 cases, one `failure` element each, a `skipped type="todo"` test of CR 617, not this CR's. Page tests are skipped in the unit jobs (no Chromium).
- Page results: job `visual` log (164005733386): tests 261, pass 261, fail 0, skipped 0; every `CR 734` page test passed. `visual-3` (walks): 176 pass, 0 fail, 0 skipped.
- Before the first push: note `before first push at 23e14bb65: just check (run at 1b7ecba): every step passed but unit, 1 failure (visual scenario count), fixed; its targeted tests pass`; log `work/gates/just-check.log` (first line `check: format passed (0.4 s)`, ends `check: FAILED (unit)`).
- Own real flow: `verifier/probe.cjs` on builds of the head and of a detached base worktree (removed at the end). Logs `verifier/probe-after.log`, `probe-before.log`, `probe-after-dark.log`, `probe-before-dark.log`; images and pairs in `verifier/evidence/before-after.md`.
  - Head, light and dark: box and arrow of `parts.puml`: `outline=1`, `CommentButton=1`, `fileOpened=0`; stored `start="8:12" end="8:14"` (box) and `8:17`-`8:23` (arrow), the lines of the whole file; `highlights=4 each standing on its element`; `documentChanges=4 pumlUnchanged=true`; click beside every element: `filesOpened=1 {"file":"parts.puml"}`.
  - Base, light and dark: box and arrow of `parts.puml`: `outline=0 CommentButton=0 fileOpened=1`; the written diagram offers (control).
- Source diff read (`git diff 1afa4b3..23e14bb -- src`, 8 files): matches the specification.

## Claims

C1 VERIFIED. Unit XML, pass on Linux and Windows: `CR 734 C1: a comment on an element of a .puml file writes the markers and a target in the document alone, in one undo step` (the five forms, the six types, BOM forms; file bytes unchanged, one edit with its own undo step) and `CR 734 C1: Set target on an element of a .puml file writes the target alone, or nothing` (whole-diagram thread included).

C2 VERIFIED. Unit XML pass: `CR 734 C2: the element of a thread is found again in the .puml file as it is now, and its absence orphans nothing` (moved, deleted, restored, file gone, back, refused; no warning, no write) and `CR 734 C2: a .puml file past the include budget of a render leaves its element not found`.

C3 VERIFIED. Unit XML pass: both `CR 734 C3` session tests (moved element and moved block saved at the new place; changed text, id, end or lost file writes nothing with the shipped alert).

C4 VERIFIED. Unit XML pass `CR 734 C4: .puml and .mmd files count in one rank with the written diagrams, a lost one and a repeated one included`; `visual` log pass `CR 734 C4: the page counts .puml and .mmd files and written diagrams in one rank, a refused and a repeated file included`.

C5 VERIFIED. `visual` log pass `CR 734 C5: in a .puml file, a box, an arrow and a group of each type are outlined, commented and highlighted`; own probe for component box and arrow.

C6 VERIFIED. Unit XML pass: two `CR 734 C6` core tests and `CR 734 C6: on a CRLF .puml file ...`; `visual` log pass `CR 734 C6: lines above @startuml, a byte order mark, CRLF, no @startuml and several blocks keep the places of the file`; probe: three lines above `@startuml`, positions on line 8.

C7 VERIFIED. `visual` log pass `CR 734 C7: the include next to the .puml file is read, and what it or a macro may have made is not picked` (test read: decoy next to the document, the P1 and P7 cases, macro-brought elements).

C8 VERIFIED. `visual` log pass `CR 734 C8: two files of one text on one page each follow the include of their own folder`.

C9 VERIFIED. `visual` log pass `CR 734 C9: an included file that changes takes the highlight of Foo away and gives it back, and nothing is written`; unit XML pass `CR 734 C9: a changed include next to a .puml file, in another folder than the document, is told to the page and nothing is written`.

C10 VERIFIED. `visual` log pass, three `CR 734 C10` tests (click table, no comment offered, save in flight). `git diff --stat ... test/page/diagramFileClick.test.ts`: empty (cases kept); unit XML: its 4 cases, 0 fail, 0 skipped.

C11 VERIFIED. `visual` log pass, four `CR 734 C11` page tests (Restricted default; JAR and command stand-in picking box, arrow and group, blank lines included; no element information; `useJar` in Restricted Mode); unit XML pass `CR 734 C11: with useJar on, a host that cannot start programs draws with the built-in engine ...`. A real JAR or command is not checked (P3); `docs/user/plantuml.md` says the comments are checked with the built-in engine only, in a `.puml` file too. The PR's sentence is not judged in this pass.

C12 VERIFIED. `visual` log pass, two `CR 734 C12` tests (kinds not offered, 500 and 501 arrows; no copy or HTML export holds an overlay).

C13 UNVERIFIED (heavy-green part). The scenario is there and passed: job `integration (2)` (164011787918) log `passed: real-input/comment-plantuml-file (2297 ms)`; test read: mouse pick, file not opened and bytes kept, target in the document, one undo removes, highlight follows the moved component. "Heavy CI green before the PR is ready" is not met: run 52972540848 has a failed job (C14).

C14 FAILED. The walk part passes (`visual-3` log: `a click on an element of a .puml file offers a comment and a click beside it opens the file`). The acceptance part fails in real VS Code:
- `gh run view 52972540848 --json jobs`: `completed failure acceptance (diagrams)` (164011788212), head 23e14bb.
- Its log: `STEP failed: diag-007-s3-diagram-click (12153 ms): Error: Timed out waiting for the page runtime to set its edit mode ... Last read: no current frame`, at `setEditMode` called from `opensWhatADiagramComesFrom (.../diagrams.acceptance.js:529:5)`.
- Cause, by reading: `test/integration/acceptance/diagrams.acceptance.ts:560` `await setEditMode(page, false);` stands after the `withFixturePreview(...)` block of line 536, whose `finally` closes all editors (`support.ts` `withPreviewOf`). No preview is left to read, so the wait times out; this is not a flake, and the line is new in this CR.
- So the `.puml` part (`opensWhatAPlantUmlFileComesFrom`, line 561) has never run in a real window. A fix needs a new heavy run.
- Acceptance output of the other diagram paths in the same job passed (diag-003 to diag-008 steps `STEP done`, but diag-007-s3).

C15 VERIFIED. Job `visual-4` log: `review-annotations/v81-plantuml-file-element-light-900` and `v82-...-dark-900` passed. Images opened (`evidence/ci-v81-...`, `ci-v82-...`, `after-*-highlighted.png`): box highlighted alike in the written diagram and the file's, light and dark; the file's arrow picked with its outline and the button.

C16 VERIFIED. Unit XML pass: three `CR-732: ... diagram file ...` worker-host tests, which the diff extends to `.puml` (Node worker, web worker with host file queries, no worker: same results for listing, save and retarget), and `CR 734 C16: listing and planning on a .puml file read no file it includes`.

C17 FAILED. PR CI tests pass, and the changed assertions of existing tests read: `plantUmlSources` (`fileDiagram` of a `.puml` file now true), `plantUmlPickInChromium` (`.puml` leaves the "offers nothing" list, a click picks), `diagramPickInChromium` (other-kind fixture `flow.puml` becomes `flow.drawio`), `plantUmlDrawnByHostInChromium` (a regex became a position check that implies it for fences, while parametrising the test); counts and lists in `e2eGroups`, `realInputNames`, `test_workflows.py`. But the path test `diag-007-s3-diagram-click`, which holds the base and `.mmd` assertions, fails at this head (C14). The PR's reasons for each assertion are not judged in this pass.

C18 VERIFIED. Unit XML: `cfmSpecExamples` 137 cases, 0 failed; `writingSkill` 17, 0 failed. `git diff --stat ... -- docs/cfm`: only `docs/cfm/0.2/index.md`, nothing in `0.1/`.

C19 VERIFIED. Job `static` (164005605811) log: `check: requirements-lint passed (121.9 s)`, `check-requirement-ids: passed`, `ci-static: passed`. `git diff ... -- requirements/tiers/strs`: only the two alt texts of StRS-DIAG-007; StRS-REVIEW-002 unchanged. `git grep` counts: each changed SwRS (DIAG-012, DIAG-036, EMBED-011, REVIEW-087 to 091) has source and test markers.

C20 VERIFIED. Green PR CI at the pushed commit 23e14bb (see "Proof, common"), the completion gate's second form; the local `just check` before the push ran at 1b7ecba with one unit failure, fixed. Long gate: none in the project's rules.

## Looks

Images opened once each: the eight probe images and two CI images kept in `verifier/evidence/`. No username, no home folder in any.

## Other notes

- At the last read of the heavy run, `visual` was still running and every other job that ran had passed but `acceptance (diagrams)`; not waited for, not rerun.
- `host-web/webStudio.ts` `refresh()` now tells the page to read PlantUML includes again (CHANGELOG fix line); test `refresh tells the page to read the files its PlantUML diagrams include again` is in the diff with its SwRS-EMBED-011 marker.
