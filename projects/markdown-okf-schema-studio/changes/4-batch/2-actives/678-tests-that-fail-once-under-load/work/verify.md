# Verify CR-678
VERIFIED
Head: 31f60ba6d8987a0b09bc86ddf00e479015ef2c43
open: C12, CI half only: pending at 31f60ba when read, left to the Driver.
Delta pass after the rebase onto 8fb2c773: every claim carried from f3664a6, `just check` of C12 judged again.

## Claims

C1: met. carried from f3664a6: the CR's patch is unchanged (D1). With the clock past the limit a block keeps all its colours, first and cached render; the base does not. See P1.
C2: met. carried from f3664a6: patch unchanged. 20,000 units coloured, 20,001 plain with text whole and neighbours coloured; the base colours 20,001. See P1.
C3: met. carried from f3664a6: patch unchanged. 20 passes each in the Coder's load logs; test 1 assertions unchanged, test 2 file untouched. See P7.
C4: met. carried from f3664a6: patch unchanged; the base's product change is in the page script (`editMode.ts`), which these tests do not run (FakeFrame, no browser). See P2, P7, D1.
C5: met. carried from f3664a6: same reason as C4. Test 3 fails on no answer and on two. See P2.
C6: met. carried from f3664a6: patch unchanged. The abort test fails when the abort waits; 20 load passes. See P3, P7.
C7: met, by the "not reproduced" branch. carried from f3664a6: patch unchanged. See P7.
C8: met. carried from f3664a6: patch unchanged; the base changed neither the page helpers nor the two test files. See P5, P7, D2.
C9: met. carried from f3664a6: patch unchanged. Four cases, four messages, each exit 2. See P4.
C10: met. carried from f3664a6: patch unchanged. See P6.
C11: met. carried from f3664a6: the CR's test changes are unchanged; what the base added or changed in tests is not the CR's. See P8.
C12: `just check` met at 31f60ba (D3). CI at 31f60ba: UNVERIFIED by this pass, checks still pending; the Driver reads it (launch note). The green CI of f3664a6 (P9) does not count for this head.
C13: met by count only. carried from f3664a6: the move does not touch it. Wording and truth are left to the closing check of the description. 
C14: met. carried from f3664a6: patch unchanged. See P10.

Look: no image captured, none added by the move.

## Delta proof (at 31f60ba, base 8fb2c773)

### D1 The CR's patch is the same
- `diff` of the added and removed lines of `git diff 2ad92058 f3664a6` and of `git diff 8fb2c773 31f60ba`: no difference, exit 0.
- `git diff --stat f3664a6 31f60ba`: the 6 files of the base commit 8fb2c773 only (`log.md`, EDIT-138, WORK-015, `editMode.ts`, `editEqualityInChromium.test.ts`, `editHandlesNearViewportInChromium.test.ts`).
- The one file on both sides is `requirements/tiers/log.md`: both entries are whole under 2026-12-24; no conflict marker; `git diff --check` exit 0.
- HEAD, origin branch and PR 801 head are all 31f60ba; `git status --porcelain` empty; `gh pr view 801`: MERGEABLE.

### D2 The new base and the helpers the CR changed
- The base's two changed tests import only `TIMEOUT_MS` (and, for one, `buildPage` and others) from `test/page/chromiumPage.ts`; none imports `test/host-web/harness.ts`.
- The CR's change to `chromiumPage.ts` moves the byte order mark write into `writePageFile` (`pageWait.ts`): same bytes written, exports unchanged.

### D3 `just check` and CI
- `work/gates/check-rebased.log`: first line "check: format passed (0.4 s)", last "check: passed" (unit 667.2 s, security 232.3 s, requirements-lint passed, total 683.8 s). Driver's note: "before push at 31f60ba: just check: pass". `handoff CR-678` gives the same head.
- `gh pr checks 801`, run 51620073761: visual-scope pass; static, static-unit, static-windows, static-windows-unit, security, embed, viewer-graph, equality 1-4, visual 1-4 pending.

## Proof of f3664a6 (carried)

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

### P7 Load (read from the Coder's logs in `work/`, not rerun, as the launch prompt asked)

The logs hold the run outputs only; the load (64 busy processes, 16 processors) is what the scripts and the PR state, and the durations (some tests over 300 s in `c3-c6-load.log`) show a heavy one.

- Tests 1 to 5: 20 passes each (`c3-c6-load1`, `c3-c6-load`, `c3-c6-load-b`).
- Test 6: `c3-c6-load.log` has one cancelled run, "test timed out after 60000ms" (68 s run). The test at that head carries no timeout. After it, 20 passes (`c3-c6-load-b` 7, `c6-load` 13).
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

- `work/gates/check-f3664a6e.log`, last line "check: passed". `gh pr checks 801`, run 51612051511 (headSha f3664a6): all run checks pass; integration, acceptance, stress, perf, toc-loop and release jobs skipped.

### P10 Length and requirements

- `CHANGELOG.md:5` "more than 20,000 characters"; writing skill `SKILL.md:38` "a line over 20,000 characters is plain text"; GFM-007 S11 20,000 / 20,001; `src/core/render/highlight.ts:79` `20_000`.
- `grep "50 ms"` in WORK-057 and WORK-004: no match (exit 1); both say "the abort does not wait for the render".
- `requirements-lint` passed (gate log, and CI `static`). `writingSkill.test.js`: 15/15.
