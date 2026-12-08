# CR-568 verification

Head: dc066d74d76570b70413c841275046313e1752c1

Windows 11, 16 logical CPUs, 2026-12-08. Second judgment, after the move 8eed487..dc066d7 (base
25536a1c to d4bf3d96, one resolved conflict). The previous judgment is kept in
`work/verifier/verify-8eed487.md`. Logs named without a folder are in `work/verifier/`; `gates/` is
`work/gates/`. Username shown as `<user>`.

Verdict: `NOT VERIFIED`. C10 (a whole `just check` under load, the specification's evidence line) is
the only claim left unmet. It is for the owner to accept or not. C13 (the PR description), which
failed at 8eed487, now holds.

## The move (dc066d7)

`git range-diff 25536a1c..8eed487 d4bf3d96..dc066d74`: one commit, the only difference is the wait
"the relative Markdown link to open at its fragment" in `test/integration/previewEditing.test.ts`:
the CR's `isSameFilePath(...)` condition followed by main's `.catch`.
`git diff --stat 25536a1c d4bf3d96`: 6 test files (`scenarioRepository.test.mjs`,
`trust-security.restricted.acceptance.ts`, `previewEditing.test.ts`, `stockCoexistence.test.ts`,
`commentInContainerInChromium.test.ts`, `siteLayout.browser.test.ts`). No `src/`, no `test/shared`.
`grep` in the three integration files of that list for direct `fsPath` comparisons: none (one
`assert.equal(fs.readFileSync(document.uri.fsPath, ...))` reads the file, one `fs.rmSync(filePath)`
removes a single file).

## C0. Head and scope of the diff: holds (dc066d7)

`git rev-parse HEAD`: `dc066d74d76570b70413c841275046313e1752c1`; `git status --porcelain`: empty.
`git ls-remote origin`: the branch is at dc066d74, `main` at d4bf3d96.
`gh pr view 648`: `headRefOid dc066d74...`, `isDraft true`, `mergeable MERGEABLE`.
`git diff --name-only d4bf3d96 dc066d74 | cut -d/ -f1 | uniq -c`: `34 test`, so no product code.
`git diff -U0 d4bf3d96 dc066d74 | grep -cE "^[+-].*@(implements|tests|accepts)_req"`: `0`.
`git log --merges d4bf3d96..dc066d74`: empty.

## C1. Windows integration suite: parts 1 and 2 pass at dc066d7, part 1 on the second of two runs

`npm run compile`, `npm run bundle` (exit 0), then
`fnm exec -- node out/test/integration/run-tests.js --part <n>`, one window at a time.

Part 2, with the resolved wait (`integration-part2-dc066d7.log`, 12:23:57Z to 12:31:00Z):

```text
passed: real-input/insert-blocks-from-preview (3825 ms)
STEP done: real-input (387693 ms)
STEP done: preview-editing (31331 ms)
Exit code:   0
node exit=0
```

Part 1, run 1, FAILED (`integration-part1-dc066d7.log`, 12:32:05Z to 12:37:30Z; run because the base
changed its `stock-coexistence` step):

```text
STEP done: stock-coexistence (2692 ms)
STEP failed: review-comments (3635 ms): EBUSY: resource busy or locked, open 'c:\Users\<user>\...\test\integration\fixtures\comments-FtLOkP\review.md'
Exit code:   1
node exit=1
```

Part 1, run 2, same command, PASSED (`integration-part1-dc066d7-run2.log`, 12:37:47Z to 12:44:24Z).
It is a second run and does not erase run 1.

```text
STEP done: stock-coexistence (2695 ms)
STEP done: review-comments (16885 ms)
STEP done: diff-preview-scroll (4413 ms)
STEP done: lifecycle (1873 ms)
STEP done: workspace-disposal (234 ms)
Exit code:   0
node exit=0
```

The `EBUSY` is the failure of 8eed487 again, at `fs.writeFileSync(filePath, moved)` of
`reviewComments.test.ts` just after `document.save()`. It has now stopped 2 of my 4 Windows runs of
this step (1 of 2 at each head). `git diff --stat d4bf3d96 dc066d74 -- test/integration/reviewComments.test.ts
test/integration/trusted-suite.ts src`: empty. Not run on the base, so not shown red on `main`. The
PR declares it (Known gaps).

Part 3 (scroll sync, untrusted, standalone, reverse migration, reload), carried from 8eed487: the
move changes nothing these launches run. `fnm exec -- npm run test:integration` at 8eed487, run 2
(`integration-2.log`):

```text
STEP done: scroll-sync-suite (118577 ms)
STEP done: untrusted-suite (5580 ms)
STEP done: standalone-suite (919 ms)
STEP done: reverse-migration-suite (727 ms)
Exit code:   0
```

## C2. Windows acceptance suite passes: holds (dc066d7)

Judged again: the base changed the restricted acceptance test.
`fnm exec -- node out/test/integration/run-tests.js --acceptance-only` (`acceptance-dc066d7.log`,
12:31:15Z to 12:32:03Z):

```text
ACCEPTANCE passed: trust-security.acceptance (trusted) in 13 s
ACCEPTANCE passed: trust-security.restricted.acceptance (restricted) in 5 s
ACCEPTANCE passed: trust-security.vsix.acceptance (vsix) in 29 s
node exit=0
```

## C3. Item 1, drive-letter comparisons, "must remain blocked" included: holds

At dc066d7: `preview-editing` passes in a real window (C1, part 2), the resolved wait and both
"blocked" checks included. `out/reports/check/unit.log` of the preflight run: `on Windows the drive
letter compares without case`, `on Windows the case after the drive letter still counts` pass
(6066 tests, fail 0).

Before and forced failures, carried from 8eed487: the move changes neither those comparisons nor the
helper. Coder's runs on the base (judged from `gates/`, made at afff576 before the commit):

```text
gates/base-scroll.log            STEP failed: scroll-sync-suite: source editor targets the scroll fixture
gates/base-standalone.log        STEP failed: standalone-suite: Expected values to be strictly equal:
gates/base-preview-editing.log   STEP failed: preview-editing: Timed out waiting for the outside-root document-relative link to open in VS Code.
gates/forced-duplicate.log       STEP failed: preview-editing: a filename-stem link that became ambiguous must remain blocked
gates/forced-symlink.log         STEP failed: preview-editing: a bundle link whose symlink escaped at click time must remain blocked
gates/anchor-delayed-before.log  STEP failed: scroll-sync-suite (120799 ms): false !== true
gates/anchor-delayed-after.log   STEP done: scroll-sync-suite (140173 ms)
```

Limits as before: the negative check of `untrusted-suite.ts` was not forced to fail; the Anchor
button failure was shown only with an injected slow start.

## C4. Item 2, "Timed out waiting for the first block": holds

At dc066d7: `passed: real-input/insert-blocks-from-preview (3825 ms)` (C1, part 2).
Before, carried from 8eed487 (the move does not touch the real input suite): `gates/ri-t28-1.log`:
`Timed out waiting for the first block to reach the buffer. Buffer: "# Incident review
checklist\r\n\r\nFirst paragraph.\r\n"`; `gates/ri-t28-2.log`: `Exit code:   0`.

## C5. Item 3, no EPERM after a forced launch timeout: holds

Carried from 8eed487: the move changes neither `run-tests.ts`, `test/shared` nor the launches'
removals. `STUDIO_LAUNCH_TIMEOUT_MS=25000`, `node out/test/integration/run-tests.js --scroll-only`
(`forced-timeout.log`):

```text
LAUNCH TIMEOUT: scroll-sync-suite.js exceeded its 25000 ms deadline (STUDIO_LAUNCH_TIMEOUT_MS); ...
studio-cr568v1-* folders in TEMP after: 0
studio-* count before=40 after=40
grep -c EPERM forced-timeout.log: 0
```

At dc066d7 `grep -c EPERM` on the four new window logs: `0` each.

## C6. A removal error is added, never replaces; removals retry: holds (dc066d7)

`out/reports/check/unit.log` of the preflight run: `a removal retries before it fails`, `after a
failed suite the removal error is added to its failure, never replaces it` pass; `fail 0`. The
intermittent `ENOTEMPTY` was not reproduced (the PR says so).

## C7. Item 4, the reload suite no longer names /tmp: holds

At dc066d7: `git grep -nE "[\"'\`]/tmp" -- test/integration test/shared`: three lines only
(`qa210Replays.ts:268` comment, `runIsolation.ts:57` the `shortTemporaryRoot()` value off Windows,
`testProfile.ts:39` comment). `unit.log`: `no real-window launcher or fixture of these suites names
/tmp itself` passes.
The reload run, carried from 8eed487 (the move changes nothing it runs):
`node out/test/integration/run-tests.js --reload-only`: exit 0; manifest `"status": "passed"`,
`"scope": "reload"`. `C:\tmp` exists here, so the old code's failure was not demonstrated.

## C8. Item 5, the targeted tests fail under load before and pass after: holds

Carried from 8eed487: the move touches none of these test files. Coder's runs with 64 busy processes
added, at afff576 on the uncommitted tree:

```text
gates/load-before-node.log       pass 20, fail 4
gates/r1b-load-after-node.log    pass 24, fail 0
gates/pytest-load-before.log     2 failed, 16 passed in 379.30s
gates/r1b-load-after-pytest.log  18 passed, 2 warnings in 1051.05s
```

## C9. Timeouts raised only where slowness was shown (answer 7): holds for the two measured limits

Carried from 8eed487: same limits, same logs as C8 (`evidence/r2-proof.txt`): process list 2.5 s
unloaded, cut at 20 s, 16.6 s with the 60 s limit; check-runner command 15 s unloaded, 261 s under
load (load not recorded, as the PR says). The 3-minute whole-dump limit has no measurement, which
the PR says.

## C10. Item 5, "the same load method, `just check` passes": NOT MET

Carried from 8eed487: the move changes none of the failing tests' limits; no new load run, by my
brief. `gates/r1b-check-load.log` (64 busy processes, afff576 tree):

```text
check: total wall time 7210.2 s
check: FAILED (release-tests, requirements-lint, unit, security)
9 failed, 613 passed
```

Also carried: two `fnm exec -- just check` started together at 8eed487, no added load
(`check-concurrent-A.log`, `check-concurrent-B.log`): A `check: passed` (285.0 s); B
`check: FAILED (unit)`, `an abort stops the render at once ...: the aborted render settled after
59.96690000000126 ms` (budget 50 ms, `renderWorker.test.ts`, not changed by the CR).

Not accepted by the owner in answers 6 to 9: the PR records it as an agents' decision (Autonomous
decisions) and a Known gap. It is for the owner to accept or not.

## C11. Linux heavy run and PR checks: holds (dc066d7)

`gh run view 48056630428 --json status,conclusion,headSha,attempt,jobs`: `completed`, `success`,
`dc066d74d76570b70413c841275046313e1752c1`, attempt 1. `integration (1)`, `(2)`, `(3)`,
`acceptance (trust-security)`, `stress (1)`, `(2)`, `static`, `static-windows`, `security`, `perf`,
the four visual jobs, `viewer-graph`, `report`, `checks`, `gallery`: success. Skipped:
`release-check`, `toc-loop`, `tag-release`, `release`, `pages`.
`gh pr checks 648`: exit 0, every check that ran passes (heavy-only jobs skipped on the PR).

## C12. `just preflight` passes on Windows: holds (dc066d7)

`gates/preflight-dc066d7.log`, first line `dc066d74d76570b70413c841275046313e1752c1`:

```text
check: total wall time 163.2 s
check: passed
ci-static: passed
security-scan: passed for commit dc066d74d76570b70413c841275046313e1752c1 (blocking findings 0, failures 0)
ci-security: passed
preflight: visual, viewer-graph, integration, acceptance, perf, report and gallery stages skipped on Windows; CI runs them
EXIT 0
```

`chantier handoff CR-568`: no long gate in `chantier.yaml`; note `preflight passed at dc066d7`.

## C13. PR description: holds (dc066d7)

`gh pr view 648 --json body`, against the four points that failed at 8eed487:

- Impacts no longer says the suites run to the end: `The reproduced Windows failures of the
  integration suites no longer occur; one other intermittent failure remains (see "Known gaps").`
  Matches C1.
- Known gaps names the failing step and why it is outside: `stopped in the review comments suite
  with EBUSY while rewriting its fixture file just after a save ... This change does not touch that
  test, and it was not run on the base branch.`
- Known gaps names the `renderWorker` speed budget under two checks (`60 ms, budget 50 ms`,
  `before the last rebase`). Matches C10.
- The load figures say they were measured `on the working tree before the commit`.

Also: `just preflight passes on Windows at dc066d7` (C12); `Review: approved, the conflict
resolution of the last rebase included, at dc066d7` is supported by `chantier log CR-568`
(`move 8eed487..dc066d7 (conflict) inspector approved at dc066d74...`); `no product code changes`
(C0); no image, no `STALE`, no `UNVERIFIED` mark. `CI green` is still unchecked, which claims
nothing (C11 shows it is green).

Suggested, not blocking: the `EBUSY` bullet is true but dated "before the last rebase"; it happened
again at dc066d7 (C1, 1 of 2 runs of part 1). Adding that would keep a reader from thinking it is
gone.

## What is left to clear the verdict

C10 only: the owner (or whoever steers the batch for the owner) accepts that a whole `just check`
does not pass under load, or the CR is extended.

## Process

No code edited, no commit, no worktree created, no image captured, no load run. One host background
task (`bm7phm7l5`, integration part 2) ended on its own with exit 0; the other runs were in the
foreground. Afterwards no `Code` or `node` process with this worktree in its command line was left
(count `0`). No process was killed.

NOT VERIFIED
