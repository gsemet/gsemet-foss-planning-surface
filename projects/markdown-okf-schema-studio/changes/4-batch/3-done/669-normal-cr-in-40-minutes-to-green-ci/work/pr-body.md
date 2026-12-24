## Summary

A pull request that runs the visual stage waited 12.5 to 18.2 minutes for its CI (five runs of 2026-12-23). The slowest job decided: the visual jobs ran a third of the edit equality tests after their screenshots, and the unit tests shared one runner with every other static step. This change spreads the same work over more jobs. At the final head `cc2e3a2`, three timed runs have a median of 9.7 minutes (16.3 before) and a longest of 9.9 (18.2 before); two of the five planned runs are missing, see Known gaps.

This branch sits on top of #791 and shows its commit until that one merges.

## Deliverables

The CI of a pull request in the visual scope (one that changes what the screenshot tests read), after this change; the table compares with before:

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
- `.github/workflows/ci.yml`: new jobs `equality`, `static-unit`, `static-windows-unit`; `checks` needs them; time limits of the new and lightened jobs, set from the measured durations.
- `scripts/run-steps.sh`: `STUDIO_STEPS_ONLY` keeps the named steps and their prerequisites, and refuses an unknown name. The list of steps stays in the `check` recipe alone.
- The equality corpus is cut in four shards instead of three.
- Guidelines, contributor documents, the test-levels diagram and the requirements name the new jobs.

Existing test assertions that changed, only for the new layout:

| Test file | What changed | Why |
| --- | --- | --- |
| `test/build/test_check_runner.py` | The unknown-scope message lists six values; the static jobs test expects four jobs; the helper that clears the step lists also clears `STUDIO_STEPS_ONLY`; more failure cases | Four new scopes, two new jobs, one new variable |
| `test/build/test_workflows.py` | The Windows skip line of `preflight` names `equality`; `visual-2..4` no longer call `test:equality`; the visual time limit is 12, not 20 | The equality tests left `ci-visual` |
| `test/build/test_visual_scope.py` | Six jobs may be skipped, not five; `checks` needs the three new jobs | `equality` joins the visual scope |
| `test/build/test_no_merge_commits.py` | The two new static jobs join the jobs that need full history | They run `ci-static` |
| `test/page/editEqualitySharding.test.ts` | Header comment only, no assertion | Four shards |

## Measured times

Minutes. A run lasts from the creation of its first job to the end of `checks`. A run counts when no job waited more than 1 minute for a runner.

### Final head `cc2e3a2`

Run 51473419657, three counted runs of the five planned, all green: **median 9.7, longest 9.9**.

| Attempt | Total | Longest wait for a runner | Counted | Result |
| --- | --- | --- | --- | --- |
| 1 | 7.7 | 0.3 | yes | green |
| 2 | 10.7 | 2.9 | no | red: `visual`, breakout test "a file name does not widen its code block" (`page.waitForFunction`, 30 s time limit); this change does not edit that test |
| 3 | 9.8 | 2.5 | no | green |
| 4 | 10.7 | 2.1 | no | green |
| 5 | 29.1 | 18.3 | no | green |
| 6 | 10.9 | 3.0 | no | green |
| 7 | 9.9 | 0.3 | yes | green |
| 8 | 9.7 | 0.2 | yes | green |

### Before, and at `968024a`

Before: five runs of 2026-12-23. The other "after" figures were measured at `968024a`, not at the final head: run 51437153110, attempts 6 to 10, median 8.4 and longest 8.6.

| Job | Before, median / longest | At `968024a`, median / longest |
| --- | --- | --- |
| **whole run** | **16.3 / 18.2** | **8.4 / 8.6** |
| `static` | 7.0 / 9.8 | 3.4 / 4.3 |
| `static-unit` | (in `static`) | 5.1 / 6.7 |
| `static-windows` | 11.3 / 11.8 | 4.6 / 5.4 |
| `static-windows-unit` | (in `static-windows`) | 8.0 / 8.2 |
| `visual` | 6.5 / 6.6 | 6.2 / 6.8 |
| `visual-2` | 10.5 / 11.9 | 5.5 / 5.7 |
| `visual-3` | 11.6 / 12.0 | 4.8 / 5.1 |
| `visual-4` | 14.7 / 15.2 | 5.8 / 6.0 |
| `equality (1)` to `(4)` | (in `visual-2..4`) | 5.0 to 6.8 / 8.0 |
| `viewer-graph` | 5.3 / 5.8 | 5.2 / 6.3 |
| `security` | 3.4 / 4.0 | 3.0 / 3.7 |
| `embed` | 2.0 / 2.5 | 2.2 / 2.5 |
| `report` | 0.8 / 1.2 | 0.9 / 1.0 |
| `visual-scope`, `checks` | 0.2, 0.1 | 0.2, 0.1 |

| Run | Total | Longest wait for a runner |
| --- | --- | --- |
| 51333141492 (before) | 17.3 | 0.1 |
| 51317811642 (before) | 12.5 | 0.2 |
| 51311825651 (before) | 18.2 | 1.8 |
| 51303672839 (before) | 15.1 | 0.3 |
| 51298351816 (before) | 16.3 | 0.1 |
| 51437153110 at `968024a`, attempts 6 to 10 | 8.4, 8.6, 8.2, 8.4, 8.6 | 0.3, 0.9, 0.3, 0.2, 0.4 |
| 51437153110 at `968024a`, attempts 1 to 5, not counted: a job waited over a minute | 17.9, 12.4, 13.5, 63.4, 20.9 | 5.9, 4.4, 5.9, 47.0, 9.1 |

The time limits of the new and lightened jobs are about twice their durations.

## Impacts

No visual change and no product change: CI, tests and documents only.

The tests run before (run 51448783037) and after (run 51473419657) were compared by name and result: unit, contracts, security, clip-kit, release-tests, breakout, equality and the visual scenarios. No test is missing or newly skipped. The only additions are this change's own tests: 1 unit test, and release tests from 901 to 946 (3 combination ids of the `checks` gate test were renumbered; their cases still run).

**Why each edit of the `diagrams` equality document takes about 27.5 s** (measured, not fixed here): the preview's iframe carries the diagram engines inline in `srcdoc`, about 20 million characters for that document (about 1 million for a document of the same length without diagrams). Each call of the test that names the `<iframe>` element serializes all of it, and one case names it ten times. No wait reaches its limit and nothing is retried. Measured on Windows: one case takes 14.7 to 16.8 s as it is, and 6.9 to 7.6 s when the frame is found once and driven by page coordinates, with the same compared states. Not profiled on a CI runner.

## Blast radius

The CI of every pull request and of `main` changes; a plain `git revert` restores the previous jobs, and the required status stays `checks`, so no repository setting changes.

Grade: 3

## Autonomous decisions

- Each attempt of a re-run workflow counts as one of the five timed runs.
- The tests of `ci-equality` are in a new file, `test/build/test_equality_job.py`: the workflow test file would have passed the file size limit.
- The Windows unit tests are not shared between two jobs; that is kept for the case where the CI times ask for it.

## Known gaps

- Two of the five timed runs of the final head are missing: eight attempts were made on `cc2e3a2` and only three had no job waiting more than 1 minute for a runner.
- The local `just check` was last run at `cc2e3a2` on a machine at full CPU load: it failed under that load, on time limits and time budgets and on four comparisons of results. Three of those passed when run alone; the fourth (an example page of the specification) passes in CI at this commit. CI judges that commit.
- A run started while other branches were running waited up to 47 minutes for a free runner; no layout change helps with that, and this one asks for more runners at once.
- The cost of the `diagrams` document is explained, not fixed.

## Test plan

- [ ] New or changed tests (they fail on the previous code): not run against the previous code
- [x] Requirements: SwRS DELIV-035 and DELIV-024 updated, markers in tests, `just requirements-update`
- [x] Changelog: No user-facing change
- [x] Local gates: `just check` at `cc2e3a2`, run once: red under full CPU load, see Known gaps. `just ci-static` and `just ci-security` passed earlier at `10d6b62`, the first version of the change (not carried)
- [x] Review: approved at `cc2e3a2` (carried from `968024a`, a clean rebase)
- [x] Verified at `cc2e3a2`
- [x] CI green at `cc2e3a2`

## Internal references

CR-669.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
