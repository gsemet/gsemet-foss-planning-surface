## Summary

Some unit tests open the embedded Studio in Chromium from the web host already built in `out/embed/host/`. `just check` did not rebuild it, so after a rebase new tests ran against an old page: they could fail for no reason, or pass while the sources were broken.

## Deliverables

`just unit`, alone or inside `just check`, now does this:

```just
unit:
    if [ -d out/embed/host ]; then {{ npm }} run bundle && {{ npm }} run bundle:web-host; fi
    {{ npm }} run test:unit
```

| `out/embed/host/` before the run | Before | After |
| --- | --- | --- |
| Built earlier | tests load the old page | page bundle and web host rebuilt, then tests |
| Built earlier, a build fails | tests load the old page | `unit` fails, no test runs |
| Absent | web host tests skipped | unchanged: nothing is built |

## Changes

- `justfile`: `unit` rebuilds `bundle`, then `bundle:web-host` (built from the page bundle), only when the web host folder exists.
- `test/build/test_check_runner.py`: runs the real `unit` recipe with a stand-in for npm: call order, no build without the folder, each build failing.
- Requirement SwRS-MDOKFSTUDIO-DELIV-024, new scenario S8.
- `CONTRIBUTING.md`, `docs/how-we-test.md` and one test helper comment say when `unit` builds.

## Impacts

No visual change and no change to the extension. On a machine with a web host already built, `just check` takes the two builds longer: 6.9 s here (3.7 s `bundle`, 3.2 s `bundle:web-host`, before 927 s of `test:unit`; one Windows run), and up to about 2 minutes seen on other Windows machines. Without the folder nothing is added. CI adds nothing: no job that runs `unit` has the folder. At `d306f80f` the `unit.log` of `static-unit` and of `static-windows-unit` shows the recipe line, then `npm run test:unit` only: no `bundle` script ran.

## Blast radius

Grade: 1. A local build recipe; a plain `git revert` restores the previous behaviour.

## Known gaps

- No single local `just check` run at this commit ended with every step passed: the `release-tests` process stopped without reporting a failing test, cause unknown. That step passed when run alone, and in CI on Linux and Windows.

## Test plan

- [x] New tests (three of the four fail with the previous recipe; the fourth keeps the no-web-host case unchanged)
- [x] Requirements: SwRS updated, markers in tests, `just requirements-update`, `just requirements-lint`, `just check-markers`
- [x] Changelog: no user-facing change
- [x] Local gates: `just check` at d306f80f with a web host already built: every step passed (`unit` rebuilt it first) except `release-tests`, whose process stopped with no failing test reported; `just release-tests` alone then passed 1042 tests
- [x] Review: committed as d306f80f
- [x] CI green at d306f80f (the real VS Code jobs do not run on a pull request)
