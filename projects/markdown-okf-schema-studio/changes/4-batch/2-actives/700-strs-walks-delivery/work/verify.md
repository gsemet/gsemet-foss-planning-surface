# CR-700 verification: VERIFIED

Head: 788afd91d90dcca31fe66b7f3e1c7a5dc46e0e03
open: none

## Context

- PR #841: `gh pr view 841` gives head 788afd91, draft, MERGEABLE; 18 checks SUCCESS, 10 SKIPPED. Base origin/main 10012941.
- Heavy run 52094088039 (dispatch) at 788afd91: success, with `acceptance (rendering-core)`, integration 1-3, stress 1-2, perf.
- Gate: `work/check-r3.log`, first line `check: format passed (0.4 s)`, last line `check: passed`; `handoff CR-700`: `before first push at 788afd9: just check: pass`. Not re-run.
- The walks and two temporary breaks were run here although CI is green: the CR adds these checks.
- `<repo>` = CR worktree, `<work>` = this folder. `just dev` had run in `<repo>`. Logs: `<work>/scratch/`. Judged SHA of every claim: 788afd91.
- Build: `npm run compile`, `bundle`, `bundle:web-host`, `just requirements-chunks`: exit 0; `git status` clean.

## Claims

C1: VERIFIED at 788afd91. Both columns for the 10 delivery paths.
`python -I <work>/verifier/count_paths.py <repo> 788afd91`: `delivery StRS 7, paths 10, tested 10, accepted 10` (no "tested" file under test/integration/); `all scopes: paths 184, without Tested by 158, without Accepted by 143`; `acceptance_exemption: true: none`.
Same on 10012941: `tested 0, accepted 7`; `without Tested by 168, without Accepted by 146`. Down by 10 and by 3.

C2: VERIFIED at 788afd91. Site built from the requirement chunks, pages read with `python -I <work>/verifier/site_columns.py <site>`: `paths on the pages: 10, with both columns filled: 10`, one file under each column for each path of DELIV-001 to 007.

C3: VERIFIED at 788afd91. The posted PR body has one row and one assertion per step: 27 rows for the 27 Main path steps of the seven StRS. Walk code read against spec sections 1 to 5.

C4: VERIFIED at 788afd91. The PR names a break and a failed assertion per walk. Rerun here, none committed (`git status` clean after each):
- Closed thread, `node <work>/verifier/probe-closed-thread.js <repo>`: base 1001294 plugin `reply: ACCEPTED`, `file: CHANGED (167 -> 299 characters)`; head `reply: REFUSED (409) The thread is resolved. Copilot replies only to an open thread.`, `file: UNCHANGED (167 -> 167)` (`verifier/evidence/closed-thread-*.txt`). The head's DELIV-007 S2 walk against the base plugin fails: `Missing expected rejection`, exit 1.
- Release walk, `needs.perf.result` removed from both tag conditions of ci.yml: `1 failed`, a red perf ran `Tag a committed version bump` (`verifier/evidence/c4-release-break.txt`).
- Writing skill walk in real VS Code, broken Mermaid example appended to SKILL.md, `npm run test:acceptance -- --group rendering-core`: exit 1, `SKILL.md example 5: the page shows a failure`.
- Limit: the breaks of the bench, site, specification and other canvas walks were not rerun (plan asks for spot checks); they are the PR's statement. Three of their assertion texts were found in the walk files.

C5: VERIFIED at 788afd91, with `STUDIO_REQUIRE_CHROMIUM=1`.
`npm run test:walks`: 10 pass, 0 fail, 0 skipped. The two site tests (viewer-graph): 22 pass, 0 skipped, both site walks among them. `npm run test:embed`: 31 tests, 30 pass, 1 skipped (a WebKit sandbox test, not a walk), the six canvas walks pass.
CI: `visual-3` job 161080858147 10/10, 0 skipped; `viewer-graph` job 161079466147 60/60, 0 skipped; `embed` job 161079465985 30 pass, 1 skipped (webkit), six canvas walks pass. `visual-3` holds the bench walk, per the series correction in 02-answers.md.

C6: VERIFIED at 788afd91. My count of complete `markdown` blocks in the shipped skill: 28 (SKILL.md 4, examples.md 21, svg.md 3). Both walks print `28 complete examples read from the installed writing skill` (bench: local and visual-3; VS Code: acceptance job of run 52094088039). `installWritingSkill` copies the marketplace plugin's `skills/` to a temporary folder and the walks read only that copy. The spec's "27" was the count of its day.

C7: VERIFIED at 788afd91. Run 52094088039, `acceptance (rendering-core)` job 161079464648: success, job 105 s, `just ci-acceptance` step 70 s. The PR gives the link and 105 s.

C8: VERIFIED at 788afd91. `pytest test/build/test_release_walk.py`: 1 passed; `git status --short` empty after. Artifacts of PR run 52094090274, `check/release-tests.log` of `static` and `static-windows`: `integration|acceptance|stress|perf red: the tag is refused`, then `all green: v0.3.0 tags the version commit` a0e22542 (Linux) and ea8f8e47 (Windows), 1025 passed each.

C9: VERIFIED at 788afd91. `test:embed` prints `plugin 1.18.0 installed in studio-canvas-walk-XXXX/plugin` for each canvas walk (version of plugin.json); the walk asserts that the installed `build/host.cjs` is the module loaded. Compiled walk files have no `/src/` require; requiring every module the compiled walk requires loads 184 `out/src/` modules (shared Chromium helper), none of `copilotCanvas`.

C10: VERIFIED at 788afd91. Image `verifier/evidence/c10-deliv-005-s1-788afd9.png`, from the DELIV-005 S1 walk run here, opened: front matter properties table with the schema error on `status`, heading, image, included paragraph, diagram (cut at the lower edge, readable). Look: no user name, login or home folder visible. The PR body carries no image.

C11: VERIFIED at 788afd91. Removed lines of `test/embed/copilotCanvas.test.ts` compared with the new walks: each former assertion has a successor, as the PR table says. The status of the model object is now read through the served draft and the plugin's `reply` action; the runtime failure is now made by overwriting the installed runtime asset.

C12: VERIFIED at 788afd91. `python -I <work>/verifier/count_scenarios.py <repo> <rev>`:
c1884361 (spec): 48 behaviours, 185 scenarios, 6 without `@tests_req`. 10012941: the same 6 without. 788afd91: 51 behaviours with scenarios, 198, `without a @tests_req 0`. DELIV-049 (added after the spec) declares no scenario list and has 12 behaviour-level markers. The PR lists six corrected markers; they match the diff.

C13: VERIFIED at 788afd91. `check-r3.log`: `check-markers passed`, `requirements-lint passed`, `check: passed`. `git diff --stat origin/main...HEAD` (39 files) holds no baseline file (`.secrets.baseline`, `scripts/marker-baseline.json`, `scripts/file-size-baseline.json`). Forge `static` and `static-windows` jobs green at the head.

C14: VERIFIED at 788afd91. PR CI green. Job durations from the forge match the PR table: before (run 52079187726, main 9bdf633) visual 387, visual-3 291, static 331, static-windows 401, viewer-graph 338, embed 155 s; after (run 52094090274) 376, 280, 242, 298, 370, 157 s. Artifact 11,853,707 and 11,867,548 bytes, both match; the downloaded `embed` artifact holds no `package/copilot-plugin` folder.

C15: VERIFIED at 788afd91, as amended by the owner's Q1. `git diff --name-only origin/main...HEAD` filtered on `src/`, `skills/`, `com.github.copilot/`: only `src/node-services/copilotCanvas/document.ts` (the reply refusal, 3 lines, with a unit test and a changelog line). No StRS has `acceptance_exemption: true` (count_paths output).

C16: VERIFIED at 788afd91. `git diff origin/main...HEAD -- requirements/guidelines/project.guidelines.md`, "Benches": DELIV-002 to 007 carry both markers on one test (walks-delivery-Q1 for 002 to 004, walks-trust-Q2 for 005 to 007, as spec section 7 words it); job results and bare remote "for DELIV-002 only" (Q2); copy for the install and SDK stand-in "for DELIV-001 and DELIV-005 to 007 only" (Q3). The PR's list of substitutes holds only these.
