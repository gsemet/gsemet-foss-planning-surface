# CR-681 verification: VERIFIED (C1 to C6 and the host table)

Head: 0e201c1dc97e35ebc63f70c798f25329f7b12fbe
open: none
Note: C6 rests on CI at this head; the one local `just check` did not pass as a whole (6 tests, detail under C6).
Note: `static-windows-unit` failed on its first attempt, cause not proven (detail under C6).

## Claims

All judged at 0e201c1dc97e35ebc63f70c798f25329f7b12fbe (PR 805, remote `main` = ab2b3c5, its parent, so CI's merge commit has the head's tree). Local runs: Windows, Node 24.22.2. Paths below are relative to `work/`; home folder and host name are replaced in the evidence files.

C1: VERIFIED. The new case is red on the previous runner because of the warning, green at head.

- Setup: `git show <origin/main|head>:scripts/node-test*.mjs` into `scratch/verifier/c1/{before,after}/scripts/`; the head's `test/build/testFileLimit.test.ts` built with esbuild beside each.
- Command, for each: `node --test-reporter=spec --test-name-pattern="no warning of too many listeners" <copy>/out/test/build/testFileLimit.test.js`.
- before: exit 1, `fail 1`; the failing assertion is `doesNotMatch` `/MaxListenersExceededWarning/u`, actual `MaxListenersExceededWarning: Possible EventEmitter memory leak detected. 11 end listeners added to [TestsStream]` (`verifier/evidence/c1-before.log`).
- after: exit 0, `pass 1`, `fail 0` (`c1-after.log`).
- Same two results with `NODE_NO_WARNINGS=1 NODE_OPTIONS=--no-warnings` in the parent: the case does remove them (`c1-*-hidden-warnings-env.log`).

C2: VERIFIED. No `MaxListenersExceededWarning` from real suite commands, stdout and stderr together.

- `npm run test:clip-kit > verifier/evidence/c2-clip-kit.log 2>&1`: exit 0, `tests 70`, `pass 70`, `grep -c MaxListeners` = 0.
- `unit`, CI run 51815456782, artifacts `reports-static-unit-attempt-1` (Linux, job 160201407932) and `reports-static-windows-unit-attempt-2` (Windows, job 160201371752), `check/unit.log` (`scripts/run-steps.sh:170` writes it with `2>&1`): `tests 8282`, `pass 7838`, `fail 0`, `skipped 443`, `todo 1` on both.
- `grep -rn MaxListeners` over every log of the four static artifacts: one hit only, the requirement's text inside `requirements-report.json`.
- Control: main's run 51792722651 (ab2b3c5), the same two `unit.log`, line 6: `MaxListenersExceededWarning ... 11 end listeners added to [TestsStream]`; `tests 8281`, `pass 7837`. So the search finds it where it is, and head has one test more.
- Not run here: `just unit` (CI's check, per the brief).

C3: VERIFIED. Output of the runner before and after differs only by the warning and the times.

- `node verifier/c3-compare.mjs scratch/verifier/c1 scratch/verifier/c3 verifier/evidence` (`verifier/evidence/c3-summary.log`): runs the real base and head `node-test.mjs` on the same files, plain and `FORCE_COLOR=1`, stdout and stderr together; removes the two warning lines from the base output and normalises durations, JUnit `time`/`timestamp` and the node PID.
- spec set (passing, failing, skipped, diagnostic), edge set (nested suites, subtests, todo, a file that does not load, a file that calls `process.exit(3)`), console set (stdout and stderr writes), large set (6000 tests, 1200 failures, 15611 lines): all 8 runs, same exit status, warning before and not after, output identical, JUnit identical. `sets that differ beyond warning and times: 0`.
- Logs and XML of the first three sets: `verifier/evidence/c3-{spec,edge,console}-*`.

C4: VERIFIED. The existing cases pass with no assertion changed; the Linux signal line came through the new reporter.

- `git diff origin/main...head -- test/build/testFileLimit.test.ts`: the only removed lines are the return type and `return` of `runSuite` (adds `root`); the rest is the new case.
- JUnit of both `unit` artifacts above: the six cases of the file, the new one included, have no `<failure>` and no `<skipped>`.
- Linux (`static-unit`): `a test file that a signal ends is named with the signal`, `time="0.213684"`, ran and passed. There the platform is not `win32`, so it asserts `node-test: ... killed.test.mjs was ended by the signal SIGKILL` on the output of the real `scripts/node-test.mjs`, whose only stdout reporter at head is `node-test-spec.mjs`.
- Windows (`static-windows-unit`): passes; `the signal reporter names a file ended by a signal` passes too.
- Besides, on Windows, a made `SIGKILL` event through the head's `node-test-spec.mjs` prints the line and the final failing list (`c3-signal-event.log`).

C5: VERIFIED. No listener limit change and no option that hides warnings.

- `git diff origin/main...head | grep -E "^\+.*(setMaxListeners|defaultMaxListeners|no-warnings|disable-warning|NODE_NO_WARNINGS|emitWarning|on\(.warning)"`: one line, `variables: { NODE_NO_WARNINGS: undefined, NODE_OPTIONS: undefined }` in the new case, which removes them (C1 shows it).
- `git grep` of the same names over `scripts`, `justfile`, `package.json`, `.github`, `test/build` at head: that line only.
- 6 files: `scripts/node-test{,-spec,-signals}.mjs`, the test, `SwRS-...-DELIV-048.md` (verification notes and `implemented_in_files`; statement and scenarios unchanged), `requirements/tiers/log.md`. Nothing under `src/`.

C6: VERIFIED, by the forge's check list at the head plus the pre-push record.

- `gh pr checks 805`: every job not skipped passes, among them `static` (160201373864), `static-windows` (160201374729), `static-unit`, `static-windows-unit` (attempt 2), `security` (160201412451), `checks`.
- `static` log: `check-requirement-ids: passed (0 ids added, 12 refs compared)`, `requirements-lint passed`, `release-tests passed`, `security passed`, `check: passed`, `ci-static: passed`.
- `before first push at 0e201c1: just check` (`just-check.log`): FAILED (`release-tests`, `unit`); all 16 other steps passed, `check-secrets` among them (the one step the static jobs do not run).
- Its failures: `unit` `fail 5` (studioLine, commentRestyle, drawioClick, drawioPage, restrictedSettingsSession; `placementCheckCost` is also listed, a todo), `release-tests` 1 (`test_watch_refuses_a_missing_file_before_any_wait`). Re-runs read: `unit-rerun.log` 45 tests, 1 fail (studioLine), then `studioLine-1..3.log` 8/8; `review-rerun.log` 64 passed. No failing file is in the diff; all pass in CI at this head.
- So `just check` never passed as one local run; the project's rule accepts green CI at the same commit (AGENTS.md, "Completion gate").
- Flake: `static-windows-unit` attempt 1 stopped about 10 s into `unit`, exit 1, no totals; passed on one re-run. `debugger/diagnosis.md` infers an end from outside; the cause is not proven, and I have not proven it either. That `unit.log` carries no warning, and the large C3 set showed no truncation.

Host table: Windows C1 = local run above and `static-windows-unit` (new case passed); Linux C1 = `static-unit` (new case passed); Linux signal line = C4; Windows signal line not applicable.

No image captured or judged: test tooling, no visual change.
