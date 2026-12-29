# CR-738 verification: VERIFIED (delta after the stack move)

Head: b2b9a55fc84aa3c90b576204b756e89e2ca6e3e4

Failed: none.
open: "C11, one single run": no `just check` at this head or at `d306f80f` ended `check: passed`; CI is green.
CI at writing: every job that ran passes, except `report`, still queued; heavy jobs are skipped on a PR.
Not judged here: the PR's wording (C8, C9 ask it to state figures), which is the closing's description check.

## Method

Delta pass: `d306f80f` on base `c83b8613` -> `b2b9a55f` on base `7589786f` (CR-726), one commit, 7 files, no file of `src/`.
`git range-diff` of the two: the only change is in `requirements/tiers/log.md`: the CR's entry now sits under the
`## 2026-12-29` heading the new base already has (line 3; the CR's own heading and one blank line are gone).
`git diff c83b8613 7589786f` on the files the claims rest on: the `unit` and `check` recipes of `justfile`,
`textControls.ts`, `studioInChromium.test.ts` and `test_check_runner.py` are unchanged. The base changes
`requirements-lint` (adds a scenario coverage check), the `release-tests` list, `test:breakout` and `src/host-web/webWorker.ts`.
No test suite, gate or build run here (card; low memory). CI run 52484503890, head `b2b9a55f`; extracts in
`work/verifier/evidence/ci-b2b9a55.txt`. Its job checkout is the merge of `b2b9a55f` into `c83b8613`, an ancestor of the head,
so the tree tested is the head's.
Details of the carried runs (stand-in, logs, "line removed") : `work/verifier/`, all at `d306f80f`.

## Claims

C1: proven, carried from d306f80: the `unit` recipe and the Studio tests are unchanged by the move. With a stale web host the
base recipe (`git show c83b8613:justfile`) gave `tests 4, pass 0, fail 4`, `just exit 1` (`d-base-stale`).

C2: proven, carried from d306f80: same recipe. Stale web host, head recipe (`e-head-stale`): `run bundle` and
`run bundle:web-host` exit 0, then `tests 4, pass 4, fail 0, skipped 0`, `just exit 0`.

C3: proven, carried from d306f80: same recipe and same `textControls.ts`. Line removed, nothing built by hand: base recipe
`pass 4, fail 0` (the false pass, `b-base-falsepass`); head recipe builds, then `pass 0, fail 4`, `just exit 1` (`c-head-c3`).

C4: proven. Carried from d306f80: the four new tests gave `4 passed` at head (`j-pytest-head`) and `3 failed, 1 passed` with
the base recipe (`k-pytest-base-recipe`); the test file's change is identical. At b2b9a55, CI: `release-tests`, which lists
`test_check_runner.py`, `1070 passed` in `static` and `static-windows`.

C5: proven, carried from d306f80: same recipe. A syntax error in `src/page/main.ts` or `src/host-web/index.ts` fails the build,
`just exit 1`, no `run test:unit` call (`h-head-bundle-fails`, `i-head-webhost-fails`).

C6: proven at b2b9a55. Artifacts `reports-static-unit-attempt-1` and `reports-static-windows-unit-attempt-1`, each
`check/unit.log`: the recipe line `if [ -d out/embed/host ]; then ... fi`, then only `...@1.18.0 test:unit`, 0 `bundle`
headers, 66 lines "out/embed/host/ is not built".

C7: proven, one line per row.
- Windows, stale: carried from d306f80: rebuilt, 4 pass, 0 skipped (`e-head-stale`).
- Windows, current: carried from d306f80: rebuilt again, 4 pass (`f-head-second`).
- Windows, absent: carried from d306f80: only `run test:unit`, folder still absent, 4 skipped (`g-head-absent`).
- Linux CI, absent: at b2b9a55, `static-unit`, nothing built, `tests 9407, pass 8853, fail 0, skipped 553`.
- Windows CI, absent: at b2b9a55, `static-windows-unit`, nothing built, same counts.

C8: proven for the added time, carried from d306f80: recipe and build scripts it times are unchanged. About 6 s with the
folder (`bundle` 2.9 to 3.1 s, `bundle:web-host` 2.8 to 3.1 s), nothing without it. Whole-suite times are the round's
(`work/gates/unit-with-host.txt`, `evidence/local-runs.md`), measured before the move.

C9: proven at b2b9a55: no time added to CI (C6). The PR's statement is left to the description check.

C10: proven at b2b9a55, CI. Job logs of `static` and `static-windows`: `check: check-markers passed` (7.2 s, 15.4 s),
`check: passed`; `static` also `check: requirements-lint passed (142.1 s)`, which now includes the base's scenario coverage
check. S8 and the log entry are in the diff at this head.

C11: met by parts, with one gap. At b2b9a55, `gh pr checks 894`: `static`, `static-unit`, `static-windows`,
`static-windows-unit`, `security`, `embed`, `viewer-graph`, the four `visual` and four `equality` jobs pass; `report` queued.
Carried from d306f80: the local `just check` passed every step but `release-tests`, which stopped at 62% with no failure or
summary, then passed alone (`1042 passed`); cause unknown, no link to this CR found.
UNVERIFIED: a single local `just check` run ending `check: passed` (not run: my pass forbids it; low memory).

C12: proven, carried from d306f80: recipe and test unchanged. `test_unit_builds_nothing_without_a_web_host` passes, and fails
with the `if` removed (`l-pytest-unconditional`).

## Section 4, other items

At b2b9a55: the diff's files are the same 7 as judged before; the worktree was left clean. No image in this change.
No background task was started.
