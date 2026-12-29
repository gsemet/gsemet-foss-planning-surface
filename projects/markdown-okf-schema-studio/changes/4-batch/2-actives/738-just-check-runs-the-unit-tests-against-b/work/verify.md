# CR-738 verification: VERIFIED

Head: d306f80f62f04ceeda2888fd366ec702f4665e53

Failed: none.
open: "C11, one single run": no `just check` at this head ended `check: passed`. Every step passed, `release-tests` in a run of its own; CI is green.
Not judged here: the PR's wording (C8, C9 ask it to state figures), which is the closing's description check.

## Method

PR #894 head `d306f80f` = worktree head, one commit on `origin/main` `c83b8613` (`git merge-base`); no file of `src/` in the diff.
My runs: the real `unit` recipe of the worktree's justfile through `work/verifier/run-unit.sh`. Its `STUDIO_NPM` stand-in
(`npm-standin.sh`) sends the two builds to the real npm and runs only `studioInChromium.test.js` (4 tests) instead of the
whole suite. "Base recipe" is `git show c83b8613:justfile` run on the same worktree (`verifier/justfile.base`).
Windows 11, Chromium installed, `just compile` run first. Logs: `work/verifier/evidence/<name>.txt`, all at `d306f80f`.
"Line removed": `if (isEmbeddedPage(rt.context)) runEditCommand(command);` of `hostEditKey`, `src/page/features/textControls.ts`.
Every source edit was restored with `git checkout --`; `git status --porcelain` is empty at the end.

## Claims (all judged at d306f80f)

C1: proven. The fault reproduces with the base recipe. Web host built with the line removed (run c), source restored, base recipe (`d-base-stale`):
`tests 4, pass 0, fail 4, skipped 0`, `just exit 1`. Ran the base `unit` recipe, not a whole `just check`.

C2: proven. Same stale web host, head recipe (`e-head-stale`): `run bundle` exit 0, `run bundle:web-host` exit 0, then
`tests 4, pass 4, fail 0, skipped 0`, `just exit 0`. Real `just check` at this head (before first push, `out/reports/check/unit.log`,
09:17, after the 09:01 commit): the recipe line, both bundle script headers, the four Studio tests pass,
`tests 9265, pass 9220, fail 0, skipped 29`, no "out/embed/host/ is not built" line.

C3: proven. Current web host (`a-head-current`: 4 pass), line removed, nothing built by hand.
Base recipe (`b-base-falsepass`): `pass 4, fail 0`, `just exit 0` (the false pass).
Head recipe (`c-head-c3`): both builds, then `pass 0, fail 4`, `error: recipe unit failed`, `just exit 1`.

C4: proven. The four new tests alone (`pytest test/build/test_check_runner.py -k "unit_rebuilds or builds_nothing or failed_build"`;
run by me because the CR adds these checks). Head (`j-pytest-head`): `4 passed`. Base recipe put in place of the justfile
(`k-pytest-base-recipe`): `3 failed, 1 passed` (the order test and both failing-build cases).

C5: proven. A syntax error appended to `src/page/main.ts` (`h-head-bundle-fails`): `run bundle` exit 1, no later call,
`just exit 1`. The same appended to `src/host-web/index.ts` (`i-head-webhost-fails`): `run bundle` exit 0,
`run bundle:web-host` exit 1, no `run test:unit` call, `just exit 1`.

C6: proven. I downloaded `reports-static-unit-attempt-1` and `reports-static-windows-unit-attempt-1` of run 52480512815
(headSha `d306f80f`, success). Each `check/unit.log`: the recipe line `if [ -d out/embed/host ]; then ... fi`, then only
`> markdown-okf-schema-studio@1.18.0 test:unit`; 0 lines `@1.18.0 bundle`; 61 lines "out/embed/host/ is not built".
Only these two CI jobs run the `unit` recipe (`ci.yml`: `just ci-static unit` and `windows-unit`).

C7: proven, one line per row.
- Windows, stale: rebuilt, 4 pass, 0 skipped (`e-head-stale`).
- Windows, current: rebuilt again, 4 pass (`f-head-second`).
- Windows, absent: folder moved aside; only `run test:unit`, folder still absent after, 4 skipped with "out/embed/host/ is not built"
  (`g-head-absent`); folder then put back.
- Linux CI, absent: `static-unit`, nothing built, `tests 8921, pass 8407, fail 0, skipped 513` (artifact, C6).
- Windows CI, absent: `static-windows-unit`, nothing built, same counts (artifact, C6).

C8: proven for the added time. My runs a, c, e, f: `bundle` 2.9 to 3.1 s, `bundle:web-host` 2.8 to 3.1 s, so about 6 s with the
folder; the base recipe makes the `test:unit` call only (b, d), and nothing is added without the folder (g).
Whole-suite `unit` times are not mine: `work/gates/unit-with-host.txt` of the round (`bundle: 3.7 s`, `bundle:web-host: 3.2 s`,
`test:unit: 927.4 s`), and 430.8 s without the folder (`evidence/local-runs.md`).

C9: proven as a fact: time added to CI is zero (C6 lines). The PR's statement is left to the description check.

C10: proven by CI at this head (merge of `d306f80f` into `c83b8613`). Jobs `static` and `static-windows`:
`check: check-markers passed` (7.2 s, 10.6 s), `check: passed`; `static` also `check: requirements-lint passed (134.9 s)`.
Diff: S8 in SwRS-MDOKFSTUDIO-DELIV-024, `@tests_req ...#S8` on the new tests, entry of 2026-12-29 in `requirements/tiers/log.md`.

C11: met by parts, with one gap. CI: `gh pr checks 894` at `d306f80f`: every job that ran passes (heavy jobs skipped on a PR);
`release-tests passed` in `static` (98.6 s) and `static-windows` (217.5 s).
Local, from the round's logs (note "before first push at d306f80f"): `work/check.log` ends `check: FAILED (release-tests)`, the
18 other steps `passed`; its release-tests log stops at 62% with no failing test and no summary. `work/gates/release-tests.txt`,
that step alone: `1042 passed`, `wait-end exit=0`. Cause of the stop unknown. I found no link to this CR: no step of `check`
reads the worktree's `out/bundle` or `out/embed/page` while `unit` rewrites them (searched `test/`, `justfile`).
UNVERIFIED: a single `just check` run ending `check: passed` at this head (not run: my pass forbids it; low memory).

C12: proven. Head: `test_unit_builds_nothing_without_a_web_host` passes (`j-pytest-head`), and run g shows the only call is
`run test:unit`. With the `if` removed from the recipe (`l-pytest-unconditional`) that test fails: `1 failed, 3 passed`.

## Section 4, other items

Diff read at `d306f80f`: comments above `unit` and in `check`, `CONTRIBUTING.md`, `docs/how-we-test.md`, the comment of
`launchHost`. The step list of `check`, `ci-static` and the other recipes are unchanged. No image in this change.
No background task was started.
