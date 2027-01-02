## Summary

`just mutation-core`, the manual mutation campaign on `src/core`, no longer ran: the TypeScript upgrade removed the API its type checker loads, and three further problems stopped the run after that. It runs again, and `just check` now fails if a later TypeScript upgrade breaks the checker.

## Deliverables

The campaign's steps, with what blocked each one:

| Step | Before | After |
| --- | --- | --- |
| Checker self-test | `typescript/unstable/sync` does not load | loads `typescript/sync` |
| Core phase, dry run | stops on a `todo` test and on processor-time limits | both left aside under the mutation runner |
| Others phase (other layers' tests on the holes) | dry run past its time limit, 17 test files failing in the sandbox | files run in parallel for the dry run, unsuited files left out |

## Changes

- The checker uses the TypeScript 7.1 API, and makes each mutant's snapshot from one kept snapshot of the original sources.
- Under the mutation runner only, a `todo` test is not run and the processor-time limits of the hostile-input tests do not apply.
- The sandbox only adds `// @ts-nocheck` to `src` and `test`, so vendored files keep their checked hash.
- The core dry-run limit goes from 15 to 30 minutes.
- A unit test runs the checker self-test.

## Known gaps

- Under the mutation runner, only a test declared with the `todo` option is left unrun, and no unit test covers that skip. The tests have no `test.todo()` or `todo` suite today; one that failed would stop the dry run again.
- The others phase does not run the `host-web` tests, as before this change.

## Impacts

No visual change: developer tooling only.

A run over the whole of `src/core` is 71,112 mutants and takes days; give the target a sample.

## Blast radius

- **1**: local and isolated; a plain `git revert` restores the previous behaviour.

Grade: 1. Mutation tooling, one test helper whose behaviour is unchanged outside the mutation runner, and one new unit test.

## Test plan

- [x] New or changed tests: the checker self-test fails on the previous checker
- [x] Requirements: no behaviour change
- [x] Changelog: no user-facing change
- [x] Local gates: `just check` passes at 18786ec91; `just mutation-core "src/core/find/**/*.ts"` exits 0 through both phases and the core dry run over all of `src/core` passes (both run before the rebase, on the same change)
- [x] Review: approved at 18786ec (carried from 0f70a1b)
- [ ] CI green

🤖 Generated with [Claude Code](https://claude.com/claude-code)
