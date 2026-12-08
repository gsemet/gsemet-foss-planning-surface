# CR-568 verification

Head: 8eed487566099ec58bf4db843359f1dcae574024

Windows 11, 16 logical CPUs, 2026-12-08. "Worktree" is the CR's worktree. Logs named without a
folder are in `work/verifier/`; `gates/` is `work/gates/` (the coder's logs). Username shown as
`<user>`. All claims are judged at 8eed487 unless a line says `carried from`.

Verdict: `NOT VERIFIED`. The code fixes of items 1 to 4 and the targeted tests of item 5 hold.
The failed claims are C10 (a whole `just check` under load) and C13 (the PR description).

## C0. Head and scope of the diff: holds (8eed487)

`git rev-parse HEAD` in the worktree: `8eed487566099ec58bf4db843359f1dcae574024`;
`git status --porcelain`: empty. `gh pr view 648`: `draft=true head=8eed4875...`.
`git diff --stat origin/main...HEAD`: `34 files changed, 338 insertions(+), 105 deletions(-)`.
`git diff --name-only ... | cut -d/ -f1 | uniq -c`: `34 test`, so no product code.
`git diff -U0 origin/main...HEAD | grep -cE "^[+-].*@(implements|tests)_req"`: `0`.

## C1. Windows integration suite: passed on the second of two runs (8eed487)

`fnm exec -- npm run test:integration`, one window at a time.

Run 1, FAILED (`integration.log`, 11:28:12Z to 11:35:54Z):

```text
STEP done: scroll-sync-suite (118957 ms)
STEP done: untrusted-suite (5505 ms)
STEP failed: review-comments (3680 ms): EBUSY: resource busy or locked, open 'c:\Users\<user>\...\batch-12-CR-568\test\integration\fixtures\comments-ylCCxf\review.md'
Exit code:   1
RUNNER EXIT: every launch has ended but ProcessWrap x1 still held the process; ...
npm exit=1
```

The rest of trusted part 1, part 2 (real input, preview editing), standalone and reverse migration
did not run. The failing call is `test/integration/reviewComments.test.ts:113`,
`fs.writeFileSync(filePath, moved)`, just after `document.save()`.
`git diff --name-only origin/main...HEAD -- test/integration/reviewComments.test.ts`: empty (the CR
does not change it). Not run on the base: not shown red on the default branch.

Run 2, same command, PASSED (`integration-2.log`, 11:36:44Z to 11:52:56Z). It is a second run and
does not erase run 1.

```text
STEP done: scroll-sync-suite (118577 ms)
STEP done: untrusted-suite (5580 ms)
STEP done: review-comments (16913 ms)
passed: real-input/insert-blocks-from-preview (3737 ms)
STEP done: real-input (390245 ms)
STEP done: preview-editing (31051 ms)
STEP done: standalone-suite (919 ms)
STEP done: reverse-migration-suite (727 ms)
Exit code:   0
RUNNER EXIT: every launch has ended but ProcessWrap x1 still held the process; ...
npm exit=0
```

## C2. Windows acceptance suite passes: holds (8eed487)

`fnm exec -- npm run test:acceptance` (`acceptance.log`, 11:53:20Z to 11:54:13Z):

```text
ACCEPTANCE passed: trust-security.acceptance (trusted) in 13 s
ACCEPTANCE passed: trust-security.restricted.acceptance (restricted) in 5 s
ACCEPTANCE passed: trust-security.vsix.acceptance (vsix) in 29 s
npm exit=0
```

## C3. Item 1, drive-letter comparisons, "must remain blocked" included: holds

Steps pass at 8eed487: C1 run 2 (scroll sync, standalone, preview editing).
Helper tests at 8eed487 (`out/reports/check/unit.log` of C10's run A): `on Windows the drive letter
compares without case`, `... both separators compare equal`, `... the case after the drive letter
still counts`, `elsewhere paths compare as they are`, `no path names no file`, all passing.

Before and forced failures, carried from afff576: coder's runs on that base before the commit.

```text
gates/base-scroll.log            STEP failed: scroll-sync-suite (148037 ms): source editor targets the scroll fixture
gates/base-standalone.log        STEP failed: standalone-suite (716 ms): Expected values to be strictly equal:
gates/base-preview-editing.log   STEP failed: preview-editing (24701 ms): Timed out waiting for the outside-root document-relative link to open in VS Code.
gates/forced-duplicate.log       STEP failed: preview-editing (19425 ms): a filename-stem link that became ambiguous must remain blocked
gates/forced-symlink.log         STEP failed: preview-editing (18759 ms): a bundle link whose symlink escaped at click time must remain blocked
```

Limits: that the old "blocked" checks passed with the file open follows from the code (Node-built
upper-case drive path against `fsPath`), not from a run of the old code. The negative check of
`untrusted-suite.ts` was not forced to fail.

Anchor button (answer 6), carried from afff576: shown with an injected slow start only.
`gates/anchor-delayed-before.log`: `STEP failed: scroll-sync-suite (120799 ms)`, `false !== true`
in `runBlockNavigation`; `gates/anchor-delayed-after.log`: `STEP done: scroll-sync-suite (140173 ms)`.

## C4. Item 2, "Timed out waiting for the first block": holds

At 8eed487: `passed: real-input/insert-blocks-from-preview (3737 ms)` (C1 run 2).
Before, carried from afff576: `gates/ri-t28-1.log`: `Timed out waiting for the first block to reach
the buffer. Buffer: "# Incident review checklist\r\n\r\nFirst paragraph.\r\n"` (CRLF buffer);
`gates/ri-t28-2.log`: `Exit code:   0`.

## C5. Item 3, no EPERM after a forced launch timeout: holds (8eed487)

`STUDIO_E2E_INSTANCE=run-cr568v1`, `STUDIO_LAUNCH_TIMEOUT_MS=25000`,
`node out/test/integration/run-tests.js --scroll-only` (`forced-timeout.log`,
`evidence/forced-timeout-temp.txt`):

```text
LAUNCH TIMEOUT: scroll-sync-suite.js exceeded its 25000 ms deadline (STUDIO_LAUNCH_TIMEOUT_MS); ...
runner exit code: 1                      (expected: the launch was forced to time out)
studio-cr568v1-* folders in TEMP after: 0
studio-* folders new since before the run:
studio-* count before=40 after=40
```

`grep -cE "EPERM" forced-timeout.log`: `0`.

## C6. A removal error is added, never replaces; removals retry: holds (8eed487)

`out/reports/check/unit.log`, passing: `every folder is removed with its content`, `a removal retries
before it fails`, `a folder that cannot be removed still fails, after the other folders were
removed`, `after a failed suite the removal error is added to its failure, never replaces it`,
`a fixture folder that cannot be removed fails the suite at its end, once`.
The intermittent `ENOTEMPTY` was not reproduced (the PR says so).

## C7. Item 4, the reload suite no longer names /tmp: holds (8eed487)

`git grep -nE "[\"'\`]/tmp" -- test/integration test/shared`: three lines only:
`qa210Replays.ts:268` (comment), `runIsolation.ts:57` (`shortTemporaryRoot()` value off Windows),
`testProfile.ts:39` (comment). Base: `git grep -n studio-reload- origin/main` gives
`reload-suite.ts:123: fs.mkdtempSync("/tmp/studio-reload-")`.
`node out/test/integration/run-tests.js --reload-only` (11:54:56Z): exit 0;
`out/reports/e2e/integration-manifest.json`: `"status": "passed"`, `"scope": "reload"`; the reload
screenshot manifest: `"suiteResult": "passed"`. No `studio-reload-*` folder before or after.
`unit.log`: `no real-window launcher or fixture of these suites names /tmp itself` passes.
`C:\tmp` exists on this machine, so a failure of the old code without it was not demonstrated.

## C8. Item 5, the targeted tests fail under load before and pass after: holds

Carried from afff576: coder's runs with 64 busy processes added, on the uncommitted tree before the
commit 8eed487.

```text
gates/load-before-node.log       pass 20, fail 4
gates/r1b-load-after-node.log    pass 24, fail 0
gates/pytest-load-before.log     2 failed, 16 passed in 379.30s
gates/r1b-load-after-pytest.log  18 passed, 2 warnings in 1051.05s
```

The figures in the PR body match the logs (`gates/`, quoted in `evidence/r2-proof.txt`): 2.5 s,
cut at 20 s, 16.6 s, 261 s (260.7), 15 s (15.33). The 3-minute whole-dump limit is backed by no
measurement, which the PR says.

## C9. Timeouts raised only where slowness was shown (answer 7): holds for the two measured limits

As C8: process list (20 s to 60 s) and check-runner commands (120 s to 600 s) have a logged time
and load; the load of the 261 s measurement was not recorded, which the PR says.

## C10. Item 5, "the same load method, `just check` passes": NOT MET

Under 64 busy processes, carried from afff576 (same reason as C8; not re-run, by my brief):
`gates/r1b-check-load.log`: `check: total wall time 7210.2 s`,
`check: FAILED (release-tests, requirements-lint, unit, security)`, `9 failed, 613 passed`.
The PR declares it (Known gaps, Autonomous decisions). Answers 6 to 9 do not accept it: it is an
agents' decision against the specification's evidence line.

The specification's own example of load, at 8eed487: two `fnm exec -- just check` started together
at 11:55:20Z, one in the worktree (A), one in my detached worktree of the same head after `just dev`
(B), no busy processes added (CPU about 1% before).

```text
A  check: total wall time 285.0 s   check: passed          exit 0
   unit: tests 6066, pass 6063, fail 0, skipped 3          release-tests: 680 passed in 216.64s
B  check: total wall time 284.1 s   check: FAILED (unit)   exit 1
   unit: tests 6066, pass 6061, fail 1, skipped 4          release-tests: 680 passed in 205.99s
   x an abort stops the render at once, and the next render gets a fresh worker
     AssertionError: the aborted render settled after 59.96690000000126 ms
```

The failing test is `test/node-services/renderWorker.test.ts` (budget `settleMs < 50`, line 108 on
origin/main), a speed budget the CR does not change
(`git diff --name-only origin/main...HEAD -- <that file>`: empty). Not retried. The hang watchdog,
run-end, process-list and check-runner tests passed in both.

## C11. Linux heavy run: holds (8eed487)

`gh run view 48048522854 --json status,conclusion,headSha,jobs`: `completed`, `success`,
`8eed487566099ec58bf4db843359f1dcae574024`. `integration (1)`, `(2)`, `(3)`,
`acceptance (trust-security)`, `stress (1)`, `(2)`, `static`, `static-windows`, `security`, `perf`,
the four visual jobs, `viewer-graph`, `report`, `checks`, `gallery`: success. Skipped:
`release-check`, `toc-loop`, `tag-release`, `release`, `pages`.
`gh pr checks 648`: every check that ran passes.

## C12. `just preflight` passes on Windows: holds (8eed487)

`gates/preflight-8eed4875.log`, first line `8eed487566099ec58bf4db843359f1dcae574024`;
`check: total wall time 162.4 s`, `check: passed`, `ci-static: passed`, `ci-security: passed`,
`EXIT 0` (static and security stages only, as on Windows).
`chantier handoff CR-568`: no long gate configured in `chantier.yaml`;
note `before first push at 8eed487: fnm exec -- just preflight: pass`.

## C13. PR description: FAILS (8eed487)

Holds: sections and order follow the pull request guidelines; no visual change, with its reason (C0:
tests only); Review box supported by the handoff notes (`r2 inspector approved at afff576...`,
`committed as 8eed4875 after rebase on 25536a1c`); preflight box (C12); "CI green" left unchecked.

Fails:

- Impacts says `On a Windows machine the integration and acceptance suites run to the end.`
  (`gh pr view 648 --json body`). One of my two integration runs stopped at `review-comments` with
  `EBUSY` (C1).
- No mention of that `EBUSY` failure: searching the body for `EBUSY`, `review-comments`,
  `renderWorker` and `abort` finds no line. The specification asks that a suite still red names its
  failing step and why it is outside this change.
- Known gaps lacks the `renderWorker` speed-budget failure under two concurrent checks (C10, run B);
  it speaks only of the 64-process load.
- The load figures name no SHA: they were measured before the commit (C8).

## What is left to clear the verdict

- PR body: correct the Impacts sentence; add the two observed failures to Known gaps (or fix them);
  say the load figures were measured before the commit.
- C10: the owner, or whoever steers the batch for the owner, accepts that `just check` does not pass
  under load, or the CR is extended. No failure observed here is in code the CR changes.

## Process

One detached worktree at 8eed487 for run B (`verify-568-load`), removed with `git worktree remove`
(exit 0, path gone). All my background tasks ended on their own; no process of either worktree is
left running. No code edited, no image captured.

NOT VERIFIED
