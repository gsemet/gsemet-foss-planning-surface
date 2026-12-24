# Verify CR-678
VERIFIED
Head: f3664a6eef792cdf1d82ab5d52e6b458fc4a5d51
open: none
For the Driver: origin/main has moved to 8fb2c773 and the forge says PR 801 is CONFLICTING (requirements/tiers/log.md is changed on both sides). All proof here is for f3664a6, on base 2ad92058.

## Claims

C1: met at f3664a6. With the clock past the limit a block keeps all its colours, first and cached render; the base does not. See P1.
C2: met at f3664a6. 20,000 units coloured, 20,001 plain with text whole and neighbours coloured; the base colours 20,001. See P1.
C3: met at f3664a6. 20 passes each in the Coder's load logs; test 1 assertions unchanged, test 2 file untouched. See P7.
C4: met at f3664a6. With a render 3 s slower, the base form of tests 3, 4 and 5 fails and the new form passes; 20 load passes each. See P2, P7.
C5: met at f3664a6. Test 3 fails on no answer and on two. See P2.
C6: met at f3664a6. The abort test fails when the abort waits; 20 load passes after the change. See P3, P7.
C7: met at f3664a6, by the "not reproduced" branch: listed so in PR line 7, no product or test change for it. See P7.
C8: met at f3664a6. Cause shown by my own probe, both files pass under load, a blocked script makes the wait report the page. See P5, P7.
C9: met at f3664a6. Four cases, four messages, each exit 2. See P4.
C10: met at f3664a6. The runner leaves a stranger process alone (base runner does not); a signal is named (Linux CI). See P6.
C11: met at f3664a6. No test missing, no existing test newly skipped against main 2ad92058. See P8.
C12: met at f3664a6. `just check` pass and CI green at this head, on base 2ad92058. See P9.
C13: met at f3664a6 by count only: ten numbered lines under Deliverables, one per failure of the table. Their wording and truth are left to the closing check of the description.
C14: met at f3664a6. Same length in the four places, 50 ms criterion gone, lint and writing skill test pass. See P10.

Look: no image captured; the PR body carries none (`gh pr view 801 --json body`, 0 image marks).

## Proof

All at f3664a6 in the worktree (`<wt>`), on the build output of the gate run. `<v>` is `scratch/v678`. Mutations are loaded at run time by `<v>/hook.js`; no worktree file was changed (`git status --porcelain` empty). Running the changed tests here is the card's way out: this CR changes what they cover.
Form of a mutated run: `VERIFY_MUTATION=<name> node --require <v>/hook.js --import ./scripts/register-myst-patches.mjs <out test file>`.

### P1 Colours and line length (`<v>/probe-render.js`, `probe-slow.js`, `probe-astral.js`: real render path, head against base highlight.ts)

- Mocked clock (+60 s per reading), Rust block: head first and cached renders equal the unhurried one, 8 of 8 spans; base 0 of 8, both.
- Rust line of 20,000: coloured (3 spans, last run 19,991). 20,001: 0 spans, text intact, lines around coloured. 20,001 opening `/*`: plain, next line coloured. `{code-block}` with `:linenos:` the same. Base: 20,001 coloured, and the comment runs into the next line.
- Astral characters: 20,000 UTF-16 units coloured, 20,001 plain.
- Real worker thread: 1 worker render, 0 fallback, same HTML as in process.
- Real slow highlight, no mock (C++, 20,000 repeats): head 2497 ms, 4348 spans, colours consistent; base 1331 ms, 8691 spans, light colour lost (line cut).
- Line at 20,000 / ten times over: TypeScript 416 ms / 4 ms, Markdown 91 ms / 4 ms (base 449 / 1013 ms and 83 / 1047 ms).
- `highlight.test.js`: head 10/10. `VERIFY_MUTATION=base-highlight`: 8 pass, 2 fail (S10 "Expected values to be strictly equal", S11 "one character more: the whole line is plain text").

### P2 Waits of tests 3, 4, 5 (`VERIFY_MUTATION=slow VERIFY_SLOW_MS=3000`, real time)

- Base form: test 3 `0 !== 1`; test 4 "the dependency rename renders the document again"; test 5 "the page is given the new render". All fail.
- Head form: all three pass. The base form without the slow render passes.
- Whole files with a 1 s slower render: webStudio 29/29, webWorker 6/6.
- C5: `patch-none` -> "timed out waiting for: the answer to the final save" (done=0 patches=0). `patch-two` -> "one answer, the patch that shows the change or the done 2 !== 1".

### P3 Abort

- Head: `renderWorker.test.js` abort test passes (2.9 s).
- `VERIFY_MUTATION=abort-waits`: fails "the abort waits for the render: still waiting".

### P4 gitleaks (`scripts/install_gitleaks.py --check --destination <dir>`, real script, each exit 2)

- "gitleaks is missing in <dir>; run 'just dev'"
- "gitleaks in <dir> cannot be started: [WinError 216] ..."
- "gitleaks in <dir> ended 'gitleaks version' with exit code 1"
- "gitleaks in <dir> gave no answer to 'gitleaks version' within 60 s" (took 61 s)
- The base script says "is missing" for a binary that cannot start.
- `uv run --no-sync python -m pytest test/build/test_gitleaks_pin.py -q -p no:cacheprovider`: 30 passed. The other caller, `scripts/gitleaks_scan.py`, still catches the error and fails.

### P5 The page that was never ready

- Cause, `<v>/probe-bom.js` (page built by the test helper, ASCII put ahead of the first non-ASCII byte):
  - `with mark: characterSet=UTF-8 widthAttribute=margin pageErrors=[]`
  - `without mark: characterSet=windows-1252 widthAttribute=null pageErrors=["Invalid regular expression: /[...]/u: Range out of order in character class"]`
  - This shows the mechanism. That it is what happened in the CI run is not proved, as the PR says.
- New tests (UTF-8 late byte; wait timeout reports state) 2/2; with `VERIFY_MUTATION=no-bom` the encoding test fails.
- Real test "a file name does not widen its code block" with its scripts blocked (`block-script`): fails after 30 s with `The page held: {"readyState":"complete","characterSet":"UTF-8","widthAttribute":null,"heard":["console error: Loading the script '...' violates the following Content Security Policy directive ... blocked."]}`.

### P6 Test runner

- `testFileLimit.test.js` on head: 5/5.
- With the origin/main runner (`base-runner`): the stranger test fails ("node-test: gone.test.mjs is still running after the limit of 20 s ... stopping it").
- Signal line: on Windows the end-to-end test asserts the status only. The test "a test file that a signal ends is named with the signal" ran, not skipped, and passed in CI `static-unit` (Linux) at f3664a6.
- Stated limit (requirement note and PR "Known gaps"): when the parent of an overdue record cannot be read, that id is still stopped.

### P7 Load (read from the Coder's logs in `work/`, not rerun, as the launch prompt asks)

The logs hold the run outputs only; the load (64 busy processes, 16 processors) is what the scripts and the PR state, and the durations (some tests over 300 s in `c3-c6-load.log`) show a heavy one.

- Tests 1 to 5: 20 passes each (`c3-c6-load1`, `c3-c6-load`, `c3-c6-load-b`).
- Test 6: `c3-c6-load.log` has one cancelled run, "test timed out after 60000ms" (68 s run). The test at this head carries no timeout. After it, 20 passes (`c3-c6-load-b` 7, `c6-load` 13).
- Test 7: `c7-load` 5 passes, `c7-load-b` 22/22; no failure to show.
- Test 8: 21 whole runs of both page files, 17 tests each, 0 fail (`c8-load`, `c8-load-b`, `c8-par-a/b/c`).
- Runner tests: `c10-load`, 5 runs of 19 tests, green.

### P8 Tests against the base (CI junit reports, main run 51548136213 at 2ad92058 against run 51612051511 at f3664a6; `<v>/compare.py`, `failed.py`)

| Report | Tests | Skipped | Missing | Added |
|---|---|---|---|---|
| unit, Linux and Windows (each) | 8210 -> 8217 | 428 -> 430 | 0 | 7 |
| equality (4 shards) | 335 -> 335 | 33 -> 33 | 0 | 0 |
| breakout (visual) | 113 -> 115 | 0 -> 0 | 0 | 2 |
| embed, viewer-graph | 27, 57 unchanged | unchanged | 0 | 0 |
| security, sphinx, clip-kit | 179, 304, 70 unchanged | 0 | 0 | 0 |

- The 2 more skips in `unit` are the 2 new page tests (no Chromium there); both ran and passed in the visual job. No existing test is newly skipped.
- Failure marks are the same names on both sides and all `todo` (unit 1, equality 22).
- `release-tests` has no junit report: it passed in CI `static`; `git diff` shows only added lines in `test/build/test_gitleaks_pin.py`, and no removed test declaration or new skip in the changed test files.
- No `package.json` or lock file in the diff; no existing timeout raised. The new bound is the 30 s deadline of the condition wait `until` in `test/host-web/harness.ts`.

### P9 `just check` and CI at f3664a6

- `work/gates/check-f3664a6e.log`, first line "check: format passed (0.5 s)", last "check: passed" (unit 985.6 s, security 283.6 s, total 1019.1 s). Driver's note: "before first push at f3664a6: just check: pass (... 8423 tests, 0 fail)".
- `gh pr checks 801`, run 51612051511 (headSha f3664a6eef79..., success): static, static-unit, static-windows, static-windows-unit, security, embed, viewer-graph, equality 1-4, visual, visual-2, visual-3, visual-4, visual-scope, report, checks: pass. Skipped: integration, acceptance, stress, perf, toc-loop and release jobs.

### P10 Length and requirements

- `CHANGELOG.md:5` "more than 20,000 characters"; writing skill `SKILL.md:38` "a line over 20,000 characters is plain text"; GFM-007 S11 20,000 / 20,001; `src/core/render/highlight.ts:79` `20_000`.
- `grep "50 ms"` in WORK-057 and WORK-004: no match (exit 1); both say "the abort does not wait for the render".
- `requirements-lint` passed (gate log, and CI `static`). `writingSkill.test.js`: 15/15.
