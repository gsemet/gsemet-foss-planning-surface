# Remove the contracts check that runs no test, and refuse empty suites

Source: `intake/request.md`. The folder has no `01-intent.md` and no `02-answers.md`, and the request reports the problem without choosing a remedy. Sections 1 and 2 are therefore **proposals**: section 1 waits for Q1, section 2 for Q2. No Coder starts before both are answered.

## Goal

A maintainer who reads `contracts passed` in `just check` or in CI can trust that tests ran. Today that line is always green and checks nothing.

## What was found

Read at `ea11446b2`, the head of `main` on 2026-12-29. The report is confirmed.

- `just contracts` runs `npm run test:contracts`, which is `node scripts/node-test.mjs contract "out/test/core/render/*.contract.js"`.
- No `*.contract.ts` file is tracked in the repository. `node --test` on that pattern prints `tests 0` and exits 0.
- The pattern matched one file, `test/core/render/sphinxFeatures.contract.ts`. Commit `b4e6b6ae0` (2026-10-27, "add unused-exports check to just check and remove dead exports") deleted it with the module `src/node-services/build/sphinxBuild.ts` and that module's unit test. The step has run nothing since.
- The step is part of `just check`, so also of `just ci-static` and of the CI jobs `static` and `static-windows`.
- `docs/how-we-test.md` already says "no such file exists today".
- `just sphinx-check` is a separate command. It runs the two Python files of `sphinx/tests`, and `ci-static` calls it. It is not affected.
- The cause is general: `scripts/node-test.mjs` accepts any glob that matches nothing. A plain file name that does not exist already fails (`Could not find ...`, exit 1).
- Every other glob given to `node-test.mjs` in `package.json` matches files today: `test:unit`, `test:clip-kit`, `test:security`, `test:walks`, `test:embed`.

## 1. Remove the empty step (proposal, Q1)

### Commands and scripts

| File | Change |
| --- | --- |
| `justfile` | Remove the recipe `contracts` and the line `contracts:compile` of `check`. Correct the comments of `check` and `ci-static` that list contract tests |
| `package.json` | Remove `test:contracts`, and its call in `test` |
| `scripts/node-test.mjs` | Remove `"contract"` from `LIMITED_SUITES` |
| `scripts/stryker.config.mjs` | Remove `out/test/core/render/*.contract.js` from `nodeTest.include` |

`just contracts` then fails as an unknown recipe. `out/reports/contract/` stays: `just sphinx-check` writes `tests-sphinx.xml` there.

### Tests

`test/build/test_check_runner.py`:

- `STEPS_OF_CHECK` loses `contracts`, and the expected number of steps goes from 18 to 17.
- `test_unit_contracts_and_security_start_only_after_compile` covers `unit` and `security`, and its name follows.

These assertions change because the list of steps changes. The pull request says so, as section 3 of the constitution asks.

`test/page/tableBreakout.test.ts` holds `just contracts` in a long sample command used only for its width. It stays as it is.

### Requirements

- SwRS-MDOKFSTUDIO-DELIV-024, S3 and S5: `contracts` leaves the lists of steps. S5 also counts "the fifteen steps from before the parallel run": the sentence is corrected to the steps that remain.
- SwRS-MDOKFSTUDIO-DELIV-048: "contract" leaves the statement and the description.

### Documents

- `docs/how-we-test.md`: the Contract row and the section "Contract tests" name `just sphinx-check` only. The level stays, because the Sphinx contract is one. The sentence "`just check` runs `just contracts` but not `just sphinx-check`" becomes "`just check` does not run it".
- `CONTRIBUTING.md`: the three passages on `just check` that name `contracts`, and the list "unit, contract and security tests" of the code run by Node.
- `AGENTS.md`: "contract" leaves the description of `just check`.
- `docs/unit-test-audit.md` is a dated audit (2026-10-04), so its results stay. One line under its command table says that `test:contracts` was removed, and why.

The diagram `images/how-we-test/test-levels.svg` and the glossary name the contract level, not the command: no change. Older entries of `requirements/tiers/log.md` are not rewritten.

## 2. A suite that matches no file fails (proposal, Q2)

`scripts/node-test.mjs` checks its patterns before it starts any test. When one matches no file, it starts none, exits 1 and prints on stderr:

```text
node-test: no test file matches "<pattern>" (suite <suite>)
```

- The check is per pattern, so an empty one is caught beside others that match. One line per empty pattern.
- It applies to every suite the runner serves, not only to those with a time limit.
- Patterns are matched as Node's test runner matches them, braces and `**` included. On Windows and Linux the verdict is the same.
- When every pattern matches, the run is unchanged: same files, reports and exit status.
- A test file that holds no test is not covered.

Requirement: a new SwRS made with `okfreq new` under StRS-MDOKFSTUDIO-DELIV-002, with one scenario for a refused pattern and one for an empty pattern beside a matching one. DELIV-048 is about files that never end and does not take it. The code carries `@implements_req`, the test `@tests_req`.

## Both parts

- `just requirements-update`, and a dated entry in `requirements/tiers/log.md`.
- No `CHANGELOG.md` line: users of the extension see no change.
- No CI job is added, removed or renamed. `.github/workflows/ci.yml` does not change.

## Out of scope

- Bringing back `sphinxFeatures.contract.ts`: the module it tested is gone.
- What `just sphinx-check` tests, and adding it to `just check`.
- The Python suites, and test files whose tests are all skipped.

## Other work on the same files

- CR-715 (in batch-16) also changes `docs/how-we-test.md`. Whichever comes second rebases.
- CR-738 changed `justfile`, DELIV-024 and `test_check_runner.py`. Its commit is the head this specification was read at.

## Evidence

For part 1:

- **C1**: `just --summary` lists no `contracts`, and `git grep -nE "just contracts|test:contracts|\.contract\.js"` finds only the sample in `test/page/tableBreakout.test.ts`, the note in `docs/unit-test-audit.md` and history in `requirements/tiers/log.md`.
- **C2**: `test/build/test_check_runner.py` passes. It reads the real `justfile` and expects exactly the 17 steps, with `unit` and `security` alone waiting for `compile`.
- **C3**: the summary of a real `just check` has no `contracts` row and ends with `check: passed`.
- **C4**: `just sphinx-check` still runs its tests and writes `out/reports/contract/tests-sphinx.xml`. The pull request gives the number of tests.
- **C5**: `test/site/howWeTest.test.ts` passes with its assertions unchanged.

For part 2:

- **C6**: a new test in `test/build/` starts the real `scripts/node-test.mjs` with a pattern that matches nothing: exit status 1, the message names the pattern and the suite. It fails on the base, where the exit status is 0.
- **C7**: same test file: one matching and one empty pattern: exit status 1, only the empty one is named, and the matching file did not run.
- **C8**: same test file: a brace and `**` pattern that matches, given with forward slashes: the file runs and the exit status is 0. It passes on Windows and on Linux (`static-windows-unit` and `static-unit`).
- **C9**: `test/build/testFileLimit.test.ts` passes with its assertions unchanged.
- **C10**: `just unit`, `just security` and `just clip-kit-test` pass with the same number of tests as on the base, plus the new ones. The pull request gives the numbers.

For both:

- **C11**: `just check` passes on the rebased head, and the pull request CI is green at that commit.

## Questions for the Chief of Staff

- **Q1**: What becomes of `just contracts`?
  - (a) Remove it, as section 1 says. Recommended: its only test went with the code it tested, and the real contract has its own command.
  - (b) Keep the name and make it run the Sphinx contract. `just check` would then need the Python docs environment and take longer, and `ci-static` must stop calling `sphinx-check` a second time. Section 1 would be rewritten.
  - (c) Keep it for future `*.contract.ts` files. It cannot go with section 2, which would make it fail.
- **Q2**: Does this change also make every empty suite fail (section 2)? The request does not ask for it. Recommended: yes, since otherwise a moved or deleted file can empty another suite with no sign. If no, section 2 and C6 to C10 go, and the title loses its second half.
