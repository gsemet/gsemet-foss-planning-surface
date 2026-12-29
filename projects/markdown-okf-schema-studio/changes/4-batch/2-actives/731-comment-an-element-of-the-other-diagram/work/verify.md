# CR-731 verification

Result: VERIFIED (delta pass after the stack restack)
Head: 980b9446dc761acd7a64c40af231b2ae1b44736c
open: none
Not re-run at this head: the real VS Code jobs (C12, carried) and the local `just check` (C17, CI ran its steps).
PR 881's body still names cee9df6; its description was not judged in this pass.

## Basis

New head 980b9446 (980b944) on base e6429330 (CR-741); previous VERIFIED head cee9df6 on base c83b861. Paths below are under `work/` unless they start with `src/`, `test/` or `docs/`.

- `git rev-parse HEAD`: 980b9446dc761acd7a64c40af231b2ae1b44736c; `git status --porcelain`: 0 lines. `gh pr view 881`: head 980b9446, draft, MERGEABLE.
- Interdiff (`verifier/range-diff-980b944.log`): resolutions in CHANGELOG.md (both sides kept), `test:breakout` and `test_workflows.py` (both sides, 40 test files, no duplicate, `diagramTypesInChromium` once), `requirements/tiers/log.md` (CR-731's 12 lines added), and the `standsOnElement` doc comment moved with the function from `documentComments.ts` to `src/core/comments/targetPlans.ts` (CR-728). No conflict marker. The other patch lines are those of cee9df6.
- New base under the CR (CR-728 reads comments off the host thread): `git grep` at 980b944 finds no caller of `readFlowchart` outside `readDiagram.ts` and its own module; host and page both read through `readDiagram`. No duplicate scenario id in the changed SwRS files.
- PR CI run 52453112462 at 980b944: success, every check pass or skipping (`verifier/ci-checks-980b944.log`, 18 pass, no other state). Job logs: `verifier/ci-980b944-*.log`.

## Claims

C1 PASS at 980b944. `ci-980b944-visual*.log`: "CR 731 C1: what is listed is what Mermaid draws, for the samples and the visual fixtures" passed.

C2 PASS at 980b944. `ci-980b944-static-unit.log`: "check: unit passed (381.9 s)". The test file is as judged at cee9df6.

C3 PASS at 980b944. Same unit step; tests unchanged.

C4 PASS at 980b944. Same unit step. My cost probe `verifier/cost.log` carried from cee9df6: the readers are unchanged by the restack.

C5 PASS at 980b944. `ci-980b944-visual*.log`: the three "CR 731 C5" tests passed (outlined, commented and highlighted; both drawings of a participant; alt message and interface link picked, the others not). The probes of the web Studio are carried from cee9df6: page code of the CR unchanged.

C6 PASS at 980b944. Unit step passed with `test/session/diagramCreate.test.ts`, on the new comment jobs of the base.

C11 PASS at 980b944. `ci-980b944-visual*.log`: "CR 731 C11: another diagram type, and a sequence diagram kept in a file, offer nothing" passed, visual jobs pass. The other kinds probed are carried from cee9df6: offer rules unchanged.

C12 PASS carried from cee9df6: the CR's test and picking code are unchanged by the restack; heavy run 52443287963 passed "real-input/comment-sequence-message". No heavy run exists at 980b944 (`gh run list`), and the new base moved comment reading to a worker (CR-728) under that path; C6 and C5 above cover it in Node and Chromium only.

C13 PASS carried from cee9df6: drawing and styles of the CR unchanged, visual jobs pass at 980b944. No image opened again.

C14 PASS at 980b944. Unit step passed (`cfmSpecExamples.test.ts`, `writingSkill.test.ts`); `git diff e6429330 980b9446 -- docs/cfm/0.1`: empty. CHANGELOG `## Unreleased` holds the CR's `feat` line beside the base's. Documentation patch otherwise as at cee9df6.

C15 PASS at 980b944. `ci-980b944-static.log`: "check: requirements-lint passed (122.0 s)", "check-requirement-ids: passed (0 ids added, 22 refs compared)". The StRS patch is as at cee9df6.

C16 PASS at 980b944. `ci-980b944-visual*.log`: "CR 696 C2" tests passed; unit and visual jobs pass; older test edits as judged at cee9df6.

C17 PASS at 980b944 on PR CI green at that commit (`ci-980b944-static.log` "check: passed", `ci-980b944-static-unit.log` "check: passed": together every step of `just check`). `just check` ran locally before the first push only (`gates/check-cee9df6b.log`); the restacked head was pushed after narrow runs (`conflict-resolver/conflicts.md`, `gates/restack-narrow-980b9446.txt`: 1250 pass, 0 fail, 1 todo).

C18 PASS at 980b944. Unit step passed with the "CR 731 C18" tests of `test/session/diagramCreate.test.ts`.

C19 PASS at 980b944. Unit step passed with `test/core/comments/elementSourcesCost.test.ts`.

C20 PASS carried from cee9df6: the statement in the PR's "Notes for review" and the Chromium behaviour are unchanged.

## Pictures looked at

Carried from cee9df6: ten pictures of `verifier/evidence/`, each opened once then, no user name or home folder. None is new or changed.
