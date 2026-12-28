# Verify CR-710: VERIFIED
Head: 7ec2700aef9289bf2d5ebaac1e5d9f96803c292c

Delta pass after the restacks (31a7bca on 1b84627, now 7ec2700 on 031d094). C1 to C15 and the owner's two answers hold.
open: none
UNVERIFIED: none.
Not run here: a heavy CI run at this head (C9 says what is carried). The PR description was not given, so not judged.

## Delta

`git range-diff 1b84627..31a7bca 031d094..7ec2700`: 3 commits to 3 commits. No `src/` hunk differs; the differences are conflict resolutions (ci.yml matrix, how-we-test, project.guidelines, log.md, package.json and test_workflows.py lists, mystFeatures marker, `test/walks/bench.ts`) and new context from the base. `work/conflict-resolver/conflicts.md` says no walk was run on the merged bench, so the walks and the MyST acceptance were run again here.

Gate: the long gate is the PR CI at this head (project completion gate). `gh pr checks 848` (run 52283562230, waited to the end): static, static-unit, static-windows, static-windows-unit, security, embed, viewer-graph, visual, visual-2, visual-3, visual-4, equality 1 to 4, report: pass; the real VS Code jobs skipped as on any PR. PR head 7ec2700, base 031d094, mergeable (`gh pr view 848`).

## Claims

C1 holds, 7ec2700. `python -I work/scratch/verifier-ci/c1git.py . 031d0945 7ec2700a` (markers read with git): 184 paths both sides; without Tested 26 to 13 (13 fewer), without Accepted 26 to 11 (15 fewer); myst 16 paths, tested 3 to 16 (16 in `test/walks/`), accepted 1 to 16; no marker lost.

C2 holds, carried from c85abb2: the StRS and walk patches are unchanged and C1 finds both markers for the 16 paths at 7ec2700. Was: 16 path rows on the ten built use case pages, each with a "Tested by" and an "Accepted by" file.

C3 holds, 7ec2700. Windows: `STUDIO_REQUIRE_CHROMIUM=1`, `node scripts/node-test.mjs walks out/test/walks/myst.test.js` after compile and bundle: tests 16, pass 16, fail 0, skipped 0, 53 s (`work/scratch/verifier-ci/walks-7ec2700.log`). CI `visual-3`: tests 157, pass 157, fail 0, skipped 0; the 16 MyST walk names each found passed (`visual3-7ec2700.log`).

C4 holds, carried from c85abb2: `test/walks/myst.test.ts` and the `src/` patches are unchanged. Was: spot breaks of `tabs.ts`, `warningBanner.ts`, `labelRename.ts`, `confLocator.ts`, `diagnostics.ts`, each failing its walk.

C5 holds, 7ec2700. `git grep -nE "postMessage|Hook|controller|session\.|executeCommand|vscode\.|send\(" -- test/walks/myst.test.ts`: no match (exit 1).

C6 holds, 7ec2700: the MYST-003 S1 walk ("formulas are typeset with the fonts of the extension, and the page asks for nothing outside it") passed on the bench, and `myst-003-s1-formulas` in real VS Code (runs of C3 and C9). Font names and the recorder proof carried from c85abb2: walk sources unchanged.

C7 holds. Bench, 7ec2700: the MYST-004 S1 walk passed; `git status --porcelain` empty after the runs. Integration half carried from c85abb2: `mystDiagnostics.test.ts` and its fixtures have the same patch, and the base changed neither them nor `diagnostics.ts` or `confLocator.ts`.

C8 holds, 7ec2700. The restack replaced the bench's `documentChanges` with the base's (applied edits of the shown document). The MYST-005 S2 walk, which asserts 1, passed here and in `visual-3`; `myst-005-s2-label-rename` (one undo) passed in real VS Code.

C9 holds. `acceptance (myst)`, 7ec2700, Windows: `node out/test/integration/run-tests.js --acceptance-only --group myst`: 14 "STEP done" lines, "ACCEPTANCE passed: myst.acceptance (trusted) in 108 s" (`acc-myst-7ec2700.log`). The base's `support.ts` change only adds an optional argument. The three parts of `integration` carried from c85abb2 (run 52189800891, success at attempt 2): the completed test's sources are unchanged; no heavy run exists at 7ec2700.

C10 holds, 7ec2700. `git diff 031d0945 HEAD`: `mystDiagnostics.test.ts` and `mystBlocksWindow.ts` (the marker only) as before; `markers.py` shows the same marker moves in `scenarioDefinitions1.ts` and `2.ts`; `visual` to `visual-4` pass.

C11 holds, 7ec2700. `c11.py .`: SwRS files 30, scenarios 162, without @tests_req 0, no whole-requirement marker. `markers.py . 031d0945`: scenarios 162 to 162, removed none, added none. GFM-015 has one S8 (no id collision with the base).

C12 holds, 7ec2700. CI `static`: "check: check-markers passed (7.9 s)", "check: requirements-lint passed (151.0 s)", "ci-static: passed"; `static-unit`: "check: unit passed (323.0 s)"; `security` pass. `git diff --stat 031d0945 HEAD -- scripts .secrets.baseline`: empty.

C13 holds, 7ec2700. Every job that ran is green (above). `visual-3` 6m32s (392 s), under 540 s with the base's walk files; the slowest visual job is `visual`, 7m8s.

C14 holds as amended by the owner's standing rule (small product fixes with a test), 7ec2700. `git diff --stat 031d0945 HEAD -- src requirements/tiers/strs`: the eight product-fix files and MYST-001 StRS only; no `acceptance_exemption` line in the StRS diff.

C15 holds, carried from c85abb2: the MYST-001 StRS patch is unchanged; `requirements-lint` passed in CI at 7ec2700. Was: 749 citations, all valid.

Owner's answer, emphasize-lines: holds, carried from 31a7bca: MYST-002 row and renderer patch unchanged, `static-unit` passes at 7ec2700.

Owner's answer, requirement rows: holds, carried from 31a7bca: MYST-003 row unchanged; the base's one normalizer change removes the bibliography rule, and the unknown-directive walk passed at 7ec2700.

Product fixes by the real flow, carried from c85abb2: the `src/` patches are unchanged.

## Notes (no verdict effect)

- Spec section 1 asks to reuse a bench act another change added. The base now has `changeFile`; the CR's `saveFile` stays beside it. It adds what `changeFile` lacks (the `conf.py` watch of `activation.ts`), so the need is not met by the base alone; folding that line into `changeFile` would remove the overlap.
- The description was last judged VERIFIED at 31a7bca (`verify-description.md`); its CI, run and timing lines name earlier heads.

## The look
No new image. The six images of `work/verifier/evidence/` were each opened at c85abb2: no username, home folder or path (carried).
