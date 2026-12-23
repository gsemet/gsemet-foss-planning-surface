## Summary

A pull request that runs the visual stage waited 12.5 to 18.2 minutes for its CI (five runs of 2026-12-23). The slowest job decided: the visual jobs ran a third of the edit equality tests after their screenshots, and the unit tests shared one runner with every other static step. This change spreads the same work over more jobs, aiming at a median of 10 minutes.

## Deliverables

The CI of a pull request in the visual scope, before and after:

```mermaid
flowchart LR
  subgraph after
    S[visual-scope] --> V["visual, visual-2..4<br/>screenshots, breakout"]
    S --> E["equality 1..4<br/>edit equality tests"]
    V --> R[report]
    R --> C[checks]
    E --> C
    ST["static, static-windows<br/>all steps but unit"] --> C
    U["static-unit, static-windows-unit<br/>unit"] --> C
  end
```

| Before | After |
| --- | --- |
| `visual-2..4`: screenshots, then a third of the equality tests | `visual-2..4`: screenshots; `equality` (four shards): the equality tests |
| `static`: every check step, on one runner | `static` (all but `unit`) and `static-unit` |
| `static-windows`: the same, on Windows | `static-windows` and `static-windows-unit` |

`just ci-equality [SHARD]` runs the equality tests locally, and `just preflight` runs it after `just ci-visual`. `just ci-static` and `just ci-static windows` run what they ran before.

## Changes

- `justfile`: new `ci-equality`; four scopes of `ci-static` for the CI; `ci-visual` no longer runs the equality tests.
- `.github/workflows/ci.yml`: new jobs `equality`, `static-unit`, `static-windows-unit`; `checks` needs them; time limits of the new and lightened jobs.
- `scripts/run-steps.sh`: `STUDIO_STEPS_ONLY` keeps the named steps and their prerequisites, and refuses an unknown name. The list of steps stays in the `check` recipe alone.
- The equality corpus is cut in four shards instead of three.
- Guidelines, contributor documents, the test-levels diagram and the requirements name the new jobs.

Existing test assertions that changed, only for the new layout:

| Test file | What changed | Why |
| --- | --- | --- |
| `test/build/test_check_runner.py` | The unknown-scope message lists six values; the static jobs test expects four jobs; the helper that clears the step lists also clears `STUDIO_STEPS_ONLY`; more failure cases | Four new scopes, two new jobs, one new variable |
| `test/build/test_workflows.py` | The Windows skip line of `preflight` names `equality`; `visual-2..4` no longer call `test:equality`; the visual time limit is 15, not 20 | The equality tests left `ci-visual` |
| `test/build/test_visual_scope.py` | Six jobs may be skipped, not five; `checks` needs the three new jobs | `equality` joins the visual scope |
| `test/build/test_no_merge_commits.py` | The two new static jobs join the jobs that need full history | They run `ci-static` |
| `test/page/editEqualitySharding.test.ts` | Header comment only, no assertion | Four shards |

## Impacts

No visual change and no product change: CI, tests and documents only.

**Why each edit of the `diagrams` equality document takes about 27.5 s** (measured, not fixed here): the preview's iframe carries the diagram engines inline in `srcdoc`, about 20 million characters for that document (about 1 million for a document of the same length without diagrams). Each call of the test that names the `<iframe>` element serializes all of it, and one case names it ten times. No wait reaches its limit and nothing is retried. Measured on Windows: one case takes 14.7 to 16.8 s as it is, and 6.9 to 7.6 s when the frame is found once and driven by page coordinates, with the same compared states. Not profiled on a CI runner.

## Blast radius

The CI of every pull request and of `main` changes; a plain `git revert` restores the previous jobs, and the required status stays `checks`, so no repository setting changes.

Grade: 3

## Autonomous decisions

- The tests of `ci-equality` are in a new file, `test/build/test_equality_job.py`: the workflow test file would have passed the file size limit.
- The Windows unit tests are not shared between two jobs; that is kept for the case where the CI times ask for it.

## Known gaps

- The time target and the comparison of the tests run before and after are **UNVERIFIED** until the CI runs.
- The cost of the `diagrams` document is explained, not fixed.

## Test plan

- [x] New or changed tests (they fail on the previous code)
- [x] Requirements: SwRS DELIV-035 and DELIV-024 updated, markers in tests, `just requirements-update`
- [x] Changelog: No user-facing change
- [x] Local gates at `10d6b62` (Windows): `just ci-static` passed, `just ci-security` passed; run as stages with the web host bundle built, because `just preflight` in one command stalls in the unit tests here. Before the last comment edits: one `just ci-equality` shard passed (75 passed, 0 failed, 3 to-do)
- [x] Review: approved, committed as `10d6b62`
- [ ] CI green
