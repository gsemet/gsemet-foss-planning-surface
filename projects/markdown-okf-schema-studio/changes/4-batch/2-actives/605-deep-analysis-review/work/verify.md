# Verification of CR-605 (second pass, after round 5 and the rebase)

Head: 1096d327285db89e11a5a139ee668332cf2abce9

Worktree clean at this head (`git status --short` empty). Logs: `work/verifier/unit-1096d32.log`, `work/verifier/restricted-settings-local-1096d32.log`, `work/verifier/integration1-49019669827.log`.

## Claims

1. Evidence 6, real window `restricted-settings`, local. Judged 1096d327. `npx tsc -p .` then `STUDIO_REAL_INPUT_SCENARIO=restricted-settings node out/test/integration/run-tests.js --trusted-only` (real VS Code window, Windows): `STEP done: restricted-settings (6631 ms)`, exit 0. The compiled test holds the round 5 `outsideRoot` (3 matches in `out/test/integration/restrictedSettings.test.js`). PROVED.
2. Evidence 6, CI on Linux. Judged 1096d327. Heavy run 49019669827 (`gh run view`: headSha `1096d327285db89e11a5a139ee668332cf2abce9`, conclusion success); job `integration (1)` (150782793244, success). Its log, `gh run view 49019669827 --job 150782793244 --log`: `STEP start: restricted-settings` then `STEP done: restricted-settings (2000 ms)` (the earlier failure, `Timed out waiting for the status lines`, is gone; no `STEP failed` in the log). integration (2), (3), acceptance (trust-security), perf, stress (1) and (2), static, static-windows (after the rerun of the unrelated `test_review_skill` watch timing flake, red on no line of this CR), security, visual 1-4, embed, viewer-graph, report: success. PROVED.
3. Round 5 is test-only. Judged 1096d327. `git diff 11132448 1096d327 -- test/integration/restrictedSettings.test.ts`: `outside` now under its own folder (`/var/tmp`, or `os.tmpdir()` on win32), an assertion that it lies outside every workspace folder and the tested folder, and its removal at the end; the test keeps its meaning, nothing skipped. PROVED.
4. Evidences 1, 2, 3, 4, 5, 7 re-run at the head. Judged 1096d327. `node scripts/node-test.mjs verify` on package-contract, plantUmlRenderer, plantUmlEnvironment, linkRootConfinement, processRunner, restrictedSettings (core and session) and restrictedSettingsSession tests: `tests 93, pass 90, fail 0, skipped 3` (the three POSIX-only process-group tests, unrelated). They cover the manifest scopes, PATH lookup, relative `jarPath`, ignored workspace/folder values and the diagnostics, root confinement, the no-port host, the allowlisted environment and the real `node -e` spawn. PROVED.
5. Rebase touched `CHANGELOG.md` and `requirements/tiers/log.md`. Judged 1096d327. `git diff 11132448 1096d327 --stat`: both files +7 and +9 lines only (the bundled origin/main entries). `CHANGELOG.md` line 14 holds the CR-605 entry (TRUST-102, DIAG-145); `requirements/tiers/log.md` is intact. PROVED.
6. PR checks. Judged 1096d327. `gh pr checks 700`: checks, embed, report, security, static, static-windows, viewer-graph, visual 1-4, visual-scope pass; heavy-only jobs skipped on the pull request (run in claim 2). PROVED.
7. Review and gates. `chantier log CR-605`: `move 11132448..1096d327 (conflict) inspector approved at 1096d327285db89e11a5a139ee668332cf2abce9`, and earlier `r5 inspector approved at 11132448`, `committed as 98e4b84d`: the Review box of `work/pr-body.md` is backed. `just check` 6785 pass (Local gates box): the Driver's note "fast gate just check pass at the working tree (resolver)"; I did not re-run the whole suite, only the claim 4 cases. Long gate: none passed at this head and none configured (handoff: `none in chantier.yaml`); left to the Driver's hand-back.
8. `work/pr-body.md` boxes against recorded facts. Local gates at `1096d32`, Review at `1096d32`, CI green (checks list and heavy run 49019669827): each backed by claims 2, 6, 7. Sections render (summary, mermaid fence, details). No image. Known gaps carry no failed claim. PASS.
9. Posted PR body (`gh pr view 700`) is STALE against `work/pr-body.md`: it still says `Local gates at 34b9470` (not in this head's history, the ship record notes it), `- [ ] Review: approved at 34b9470 (carried from f117d09)` and `- [ ] CI green`, and lacks the canary note. The Driver must post `work/pr-body.md` before ready. Not a product fault; recorded as Wording below and in the verdict note.

## Wording

Wording: Test plan: "- [x] Local gates at `34b9470`: `just check` pass (unit 6785 pass, 0 fail), `just requirements-ids-check origin/main` pass" -> "- [x] Local gates at `1096d32`: `just check` pass (unit 6785 pass, 0 fail), `just requirements-ids-check origin/main` pass; the test canary values are built at run time so the security scan does not read them as credentials"
Wording: Test plan: "- [ ] Review: approved at `34b9470` (carried from `f117d09`)" -> "- [x] Review: approved at `1096d32` (round 5 inspector and conflict-move inspector; rounds 1-4 carried)"
Wording: Test plan: "- [ ] CI green" -> "- [x] CI green: `gh pr checks 700` at `1096d32`, `security`, `static`, `static-windows`, `visual` 1-4, `embed`, `viewer-graph` pass; heavy run 49019669827 at `1096d32` (integration 1-3, acceptance, perf, stress) pass"

## Verdict

Evidence 6 is re-proved at the head, in a local real window and in the CI Linux integration (1) job; the other evidence items hold at this head; `work/pr-body.md` is consistent with the record. Only the posted description lags (wording).

VERIFIED
