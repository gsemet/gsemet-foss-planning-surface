# Verification of CR-605 (first pass)

Head: 11132448f9079618e3b686692fd62250979cec6e

Worktree clean at this head (`git status --short` empty). Unit logs: `work/verifier/unit.log`; local real-window log: `work/verifier/restricted-settings-local.log`.

## Claims

1. Evidence 1, manifest scopes. Judged 11132448. `npx tsc -p .` then `node scripts/node-test.mjs verify out/test/security/package-contract.test.js ...`: `the settings that start a program or widen the link roots are machine scoped, the two roots keep theirs` passes. Whole run: 106 tests, 103 pass, 0 fail, 3 skipped (the three POSIX-only process-group tests of processRunner.test.ts, skip reason "process groups are POSIX only", unrelated). PROVED.
2. Evidence 2/3, PATH lookup and relative jarPath. Judged 11132448. plantUmlRenderer.test.ts passes: `a bare java or plantuml is the one found on the PATH, or none is started, on every platform and read`, `the program is looked up in the environment and platform of the machine that runs it`, `a relative JAR path is always refused and no process is started`, `with restricted reads a relative executable path is refused...`; the win32 cases are in the file (lines 359-449). Session tests: `a relative jarPath on a page with a diagram: the JAR does not start and the diagram gets the error once in the status`, `a relative jarPath gives one error line while useJar is on, on any host`. PROVED (linux and win32 are simulated platforms in the unit tests, run on a Windows host).
3. Evidence 4/5, ignored values and root confinement. Judged 11132448. restrictedSettings.test.ts: workspace and workspaceFolder values of each of useJar, jarPath, allowOutsideWorkspaceLinks ignored and named in one status line; restrictedSettingsSession.test.ts: `with no port, useJar true starts the JAR, an outside link resolves and no status line shows`; linkRootConfinement.test.ts: bundleRoot and projectRoot outside ignored, inside used, user outside used. All pass. PROVED.
4. Evidence 7, environment. Judged 11132448. plantUmlEnvironment.test.ts passes (`inheritEnvironment` false asserted at line 68); processRunner.test.ts `a program started without the host's environment sees only the one it was given` passes: it is the real `node -e` spawn through createNodeProcessRunner (281 ms). PROVED.
5. Round 4 (commit 11132448, only the two test files, canary values built with `.join`). Judged 11132448. `git show 11132448 --stat`: 2 test files, +10/-7. Both tests pass in the run above. `gh pr checks 700`: `security pass` (job 150769115251, run 49016899166, headSha 11132448f9079618e3b686692fd62250979cec6e, event pull_request, conclusion success). Also static, static-windows, visual 1-4, embed, viewer-graph, report, checks pass; integration, acceptance, perf, stress skipping (PR). PROVED.
6. Evidence 6, real window `restricted-settings`. Judged 11132448.
   - Local, real VS Code window (Windows, `Code.exe`, `STUDIO_REAL_INPUT_SCENARIO=restricted-settings node out/test/integration/run-tests.js --trusted-only`): `STEP done: restricted-settings (2742 ms)`, exit 0. PASS locally.
   - CI heavy run 49015954822 (workflow_dispatch heavy=true, headSha 3a7d859f, the same product code as the head: 11132448 changes two unit test files only): job `integration (1)` FAILED: `STEP failed: restricted-settings (31373 ms): Timed out waiting for the status lines of the ignored settings.` (restrictedSettings.test.js:134). Other integration parts, acceptance, perf and stress passed.
   - No heavy run exists at 11132448 (`gh run list`: only the pull_request run 49016899166 and the 3a7d859 runs). The PR body does not mention this failure and the Driver's notes do not explain or accept it.
   - So the real-window evidence the specification asks for fails in CI on Linux at the same code and has not been shown green at the head. NOT PROVED.
7. Posted PR body (`gh pr view 700`). Not rendering faults found (sections, mermaid fence, details). It differs from `work/pr-body.md`: the posted body still says `Local gates at 34b9470 ...` without the canary note, `[ ] Review: approved at 34b9470 (carried from f117d09)` and `[ ] CI green` unchecked while CI is green at 11132448 (checkbox with recorded proof left unchecked: wording). The Known gaps do not name the failed real-window run (claim 6). No image in the PR; none captured by me (no username/home-folder risk).
8. Review/Driver note: `chantier log CR-605` shows `r4 inspector approved at 3a7d859f`, `committed as 11132448`; the Review box is unchecked, no fault.
9. Long gate: none passed at 11132448 (ship note: `no long gate passed at 1113244`); not run by me, handled by the Driver's hand-back.

## Wording

Wording: Test plan: "- [ ] Review: approved at `34b9470` (carried from `f117d09`)" -> "- [x] Review: approved at `1113244` (round 4 inspector; rounds 1-3 carried from `f117d09`)" (only once the Driver notes the approved pass)
Wording: Test plan: "- [ ] CI green" -> "- [x] CI green: `gh pr checks 700` at `1113244`: security, static, static-windows, visual 1-4, embed, viewer-graph pass; the real-window jobs are skipped on a pull request"
Wording: Known gaps: "" -> "- The real-window scenario `restricted-settings` timed out in the CI integration job (Linux) at `3a7d859`, and passes in a Windows window; ..." (replace with the outcome once fixed)

## Verdict

The unit, session, manifest, runner and security evidence is proved at the head. Evidence 6 (real window) failed in CI on Linux at the same product code and is not re-proven there at the head.

NOT VERIFIED
