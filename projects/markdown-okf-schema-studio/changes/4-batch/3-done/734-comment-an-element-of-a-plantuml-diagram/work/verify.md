# CR-734 verification: VERIFIED

Head: 9f0ce51bfe4d69cdacf5ca2bf4d565b2027680a6

- open: none
- C13: heavy run 52994796051 ended `failure` on `acceptance (lifecycle-sync)` only (and `report`, `checks` that follow it). Judged not the CR's: main shows the same failure. No green heavy run exists at this head.
- C20: `just check` ran at 40d536d47, not again on the rebased head 9f0ce51; PR CI is green at 9f0ce51.

## Proof, common

Third pass. `gh pr view 922 --json headRefOid` = 9f0ce51 (same at the end; `git status --short` empty). Base 403fc525b (`git ls-remote` of the CR-751 branch).

- Delta: `git range-diff 1afa4b3..294980d 403fc525b..9f0ce51`: the feat commit rebased over CR-753 (conflicts in `CHANGELOG.md`, `package.json`, `test_workflows.py`, `run.ts`, `realInputNames.ts`, imports of `diagramHit.ts`: both sides kept), the test commit unchanged, one new commit 9f0ce51 (`.puml` page tests to `visual-2`). The range-diff changes no `assert` line.
- PR CI: `gh pr checks 922`, run 52992454325: every run job passes; `visual` 11m24s of 12m, `visual-2` 9m4s; real VS Code jobs skipped.
- Heavy run 52994796051 (`workflow_dispatch`, head 9f0ce51), completed: `gh run view --json jobs`: 36 jobs success, 3 failure (`acceptance (lifecycle-sync)`, `report`, `checks`). Nothing cancelled or rerun by me.
- Logs and artifacts read: `scratch/verifier-9f0ce51/` (`heavy-jobs.txt`, job logs, `e2e-visual-4/`). No window opened.
- "Carried" proofs are those of 23e14bb (PR run 52970678291, `verifier/`) unless said otherwise.

## Claims

C1 VERIFIED. carried from 23e14bb: the rebase moved no comment source or session test; `static-unit` passes at 9f0ce51.

C2 VERIFIED. carried from 23e14bb: same reason.

C3 VERIFIED. carried from 23e14bb: same reason.

C4 VERIFIED. carried from 23e14bb: no source of it moved. Page test now in `visual-2`: `visual-2.log` at 9f0ce51 `✔ CR 734 C4`.

C5 VERIFIED. carried from 23e14bb: no source of it moved. `visual-2.log` at 9f0ce51 `✔ CR 734 C5`.

C6 VERIFIED. carried from 23e14bb: no source of it moved. `visual-2.log` `✔ CR 734 C6`.

C7 VERIFIED. carried from 23e14bb: no source of it moved. `visual-2.log` `✔ CR 734 C7`.

C8 VERIFIED. carried from 23e14bb: no source of it moved. `visual-2.log` `✔ CR 734 C8`.

C9 VERIFIED. carried from 23e14bb: no source of it moved. `visual-2.log` `✔ CR 734 C9`.

C10 VERIFIED. Judged at 9f0ce51, the click table beside CR-753's text edit.
- `visual-2.log`: the three `CR 734 C10` tests pass (picks or opens a thread with Ctrl/Cmd; no comment offered; save in flight). `visual.log`: the `.mmd` click tests and `CR 753 C5: no field on a box or a labelled arrow of a PlantUML diagram` pass (`pass 259, fail 0`).
- Code at 9f0ce51: `diagramHit.ts` `source()` returns nothing for a PlantUML or file diagram, so `diagramTextEdit.ts` `pressAt` never takes a `.puml` press or click. `diagramPick.ts` `press` is unchanged by CR-734.
- Read from code, not tested: with a Mermaid text field open, a press on a `.puml` element closes the field, picks nothing (`holdsPick`), and the link opens the file. This is the "no comment offered" row, and REVIEW-091 lists the field there.

C11 VERIFIED. carried from 23e14bb: no source of it moved. At 9f0ce51 `visual.log` three and `visual-2.log` one `CR 734 C11` tests pass. A real JAR or command is not checked (P3).

C12 VERIFIED. carried from 23e14bb: no source of it moved. `visual-2.log` two `CR 734 C12` tests pass.

C13 VERIFIED. Judged at 9f0ce51.
- Scenario: `integration (2)` job 164086116808: checkout `9f0ce51bf...`, `passed: real-input/comment-plantuml-file (2580 ms)` (also `comment-plantuml`, `comment-diagram-file`, `diagram-text-edit`).
- Heavy run 52994796051: `visual` success (16:00:20Z to 16:10:03Z, under 12 min), `visual-2/3/4`, `equality` 1-4, `integration` 1-3, `stress`, `perf`, static, security, embed, viewer-graph success; every acceptance group success but `lifecycle-sync`.
- Not green: job 164086117119 `STEP failed: work-003-s1-typing: Timed out waiting for the text editor to hold the keyboard`. `report` (164093110519: `lifecycle-sync: its manifest status is failed`) and `checks` fail from it alone.
- Not the CR's: the CR touches no lifecycle-sync test (`git diff --stat 403fc525b 9f0ce51`). Main at f341e193c, an ancestor of the base, failed the same job with the same message (run 52261775744, job 161617402683, step `work-002-s2-refresh`); the same step `work-003-s1-typing` failed on the CR-717 branch at efc0202ff (job 162029220515). The job passed in this CR's heavy run at 23e14bb and on main at c8d52b250.
- So the spec's "heavy CI green before the PR is ready" is met for the CR's part, not as a green run: the run's conclusion stays `failure` unless that job is run again.

C14 VERIFIED. Judged at 9f0ce51. `acceptance (diagrams)` job 164086116989: `STEP done: diag-007-s3-diagram-click (4370 ms)`, `ci-acceptance: passed`. `visual-3.log`: `✔ a click on an element of a .puml file offers a comment and a click beside it opens the file`.

C15 VERIFIED. Judged at 9f0ce51. `visual-4.log`: `passed: review-annotations/v81-plantuml-file-element-light-900` and `v82-...-dark-900`. `sha256sum` of both CI pictures equals that of `verifier/evidence/ci-v81-*` and `ci-v82-*`. The PR body's six image links answer HTTP 200 (`curl -I`).

C16 VERIFIED. carried from 23e14bb: no source or unit test of it moved; `static-unit` passes at 9f0ce51.

C17 VERIFIED. Judged at 9f0ce51. `visual` 259/259, `visual-2` 12/12, `visual-3` 176/176, `static-unit` pass; the heavy run's `integration`, `visual*`, `equality` and `acceptance (diagrams)` pass. The assertions the new commit changes (`test_workflows.py`, `visualScope.test.ts`) state the CI layout, not what a `.puml` file offers.

C18 VERIFIED. carried from 23e14bb: no spec or skill file moved; `git diff --stat 403fc525b 9f0ce51 -- docs/cfm/0.1` is empty; `static-unit` passes at 9f0ce51.

C19 VERIFIED. Judged at 9f0ce51. `static.log`: `requirements-lint passed`. `git diff --stat 403fc525b 9f0ce51 -- requirements/tiers/strs/review` is empty. The newly changed DELIV-035 (S5) has source markers in `scripts/` and `@tests_req SwRS-MDOKFSTUDIO-DELIV-035#S5` in `test_workflows.py`; `log.md` has its dated entry.

C20 VERIFIED. Judged at 9f0ce51.
- `gh pr checks 922`: every run job passes at 9f0ce51, `checks` included (it failed at 294980d: `visual` over 12 min).
- `$CHANTIER log CR-734`: `before push at 40d536d47: just check: pass`. 9f0ce51 is its rebase with conflicts, pushed without a new `just check` (`conflict-resolver/conflicts.md`: targeted checks only, memory low); the move was inspector approved. The green PR CI at the same commit is the project's completion gate.
- Long gate: none in the project's rules.
- `visual` keeps a thin margin: 11m24s of 12m in PR CI (9m43s in the heavy run).

## Looks

The images of 23e14bb in `verifier/evidence/` still stand: no change to what they show, and the two CI pictures are byte-identical at 9f0ce51. The new CI v81 and v82 opened: no username, no home folder.

## Other notes

- The PR description is not judged in this pass. `ship` at 9f0ce51 flagged `pr-body.md` lines that still name 294980d and 23e14bb (the `visual` "Known gaps" text is out of date).
