# CR-738, local runs (round 1)

One Windows 11 machine, 16 logical processors, Chromium installed. Base: `c83b8613` (`origin/main`).
"Line removed" is the one line of `hostEditKey` (`src/page/features/textControls.ts`) that
`2bbbfd56` added; it was restored after each use, and `src/` has no change at the end.

"Studio tests" are the four tests of `studioInChromium.test.js`. Where only they ran under the real
`unit` recipe, a stand-in for npm (`STUDIO_NPM`) sent the two builds to the real npm and ran that one
test file instead of `test:unit`. No `just check` was run.

| Item | Run | Result |
| --- | --- | --- |
| C1 | Web host built with the line removed, source restored, then the base `unit` command on the Studio tests | 4 fail, 0 skipped: the false failure is reproduced |
| C2 | Same stale web host, head `just unit`, whole suite | Both bundles built, then 9265 tests: 9220 pass, 0 fail, 29 skipped (none for a web host not built), 16 todo; the four Studio tests pass; exit 0 |
| C3, base | Current web host, line removed, nothing built, base `unit` command on the Studio tests | 4 pass: the false pass |
| C3, head | Same state, head `just unit` on the Studio tests | Both bundles built, then 4 fail; exit 1 |
| C4 | New tests with the recipe of the base put back | 3 fail (the order, and each failing build); the test without the folder passes, as the base builds nothing |
| C4, C5, C12 | `just release-tests` at the head (holds `test_check_runner.py`) | 1042 passed |
| C10 | `just requirements-lint`, `just check-markers` | Both exit 0 |

## C7, local rows

| `out/embed/host/` before the run | Run | Result |
| --- | --- | --- |
| Stale | `just unit`, whole suite (C2) | Rebuilt, web host tests run and pass |
| Current | `just unit` on the Studio tests | Rebuilt (the file is written again), 4 pass |
| Absent | `just unit`, whole suite | Only `run test:unit`; the folder is still absent after the run; 9122 tests: 9027 pass, 0 fail, 94 skipped, 61 lines "out/embed/host/ is not built", 1 todo; exit 0 |

The two CI rows of C7, and C6, C9 and C11, need the CI logs of the pushed head.

## C8, time added to `just check`

Times of each npm call of the real `unit` recipe.

| `out/embed/host/` | `bundle` | `bundle:web-host` | `test:unit` | Added by this change |
| --- | --- | --- | --- | --- |
| Present | 3.7 s | 3.2 s | 927.4 s | 6.9 s |
| Absent | not run | not run | 430.8 s | nothing |

The base `unit` is the `test:unit` call alone, the same command as at the head, so the added time is
the two builds; the base recipe was not timed in a run of its own. In the other runs the builds took
3.0 s and 2.8 s, 2.9 s and 2.8 s, and 4.5 s and 3.0 s (first build of the worktree). The difference
between the two `test:unit` times comes from the web host tests, which already run today when the
folder exists. These are single runs; the requirement commands ran beside the first one.
