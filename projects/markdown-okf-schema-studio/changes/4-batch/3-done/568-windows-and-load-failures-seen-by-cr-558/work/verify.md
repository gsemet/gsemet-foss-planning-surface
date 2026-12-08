# CR-568 verification

Head: dc066d74d76570b70413c841275046313e1752c1

2026-12-08. Closing description pass at the same head (no code moved): C13 judged again, the other
claims carried from dc066d7: same head. Earlier reports in `work/verifier/`: `verify-8eed487.md`,
`verify-dc066d7-first.md` (second), `verify-dc066d7-third.md` (third).
No window suite, preflight or load run was started again. Logs named without a folder are in
`work/verifier/`; `gates/` is `work/gates/`. Windows 11, 16 logical CPUs. Username shown as `<user>`.

Verdict: `VERIFIED`, with one gap. The specification's evidence line "a whole `just check` passes
under the same load" (C10) is still NOT MET. It is accepted as a known gap by the Chief of Staff
(A-21), not by the project owner, and the PR declares it. The owner judges it at the merge ask.

## C0. Head, base and scope: holds (dc066d7)

carried from dc066d7: same head, judged in the third pass.

`git rev-parse HEAD`: `dc066d74d76570b70413c841275046313e1752c1`; `git status --short`: empty.
After `git fetch origin`, `git rev-parse origin/main origin/chantier/batch-12/cr-568-...`:
`d4bf3d96...`, `dc066d74...`. `git log --oneline origin/main..HEAD`: one commit, `dc066d74`.
`gh pr view 648`: `headRefOid dc066d74...`, `baseRefOid d4bf3d96...`, `OPEN`, `isDraft true`,
`mergeable MERGEABLE`, `mergeStateStatus CLEAN`.
`git diff --stat d4bf3d96 dc066d74`: `34 files changed, 338 insertions(+), 105 deletions(-)`, all
under `test/`, so no product code.

## C1. Windows integration suite: parts 1 and 2 pass, part 1 on the second of two runs (dc066d7)

carried from dc066d7: same head. `node out/test/integration/run-tests.js --part <n>`.

```text
integration-part2-dc066d7.log       STEP done: real-input; STEP done: preview-editing; Exit code:   0
integration-part1-dc066d7.log       STEP failed: review-comments (3635 ms): EBUSY: resource busy or locked, open '...\review.md'; Exit code:   1
integration-part1-dc066d7-run2.log  STEP done: review-comments (16885 ms); Exit code:   0
```

Part 3, carried from 8eed487: the move changes nothing it runs. `npm run test:integration`
(`integration-2.log`): `STEP done: scroll-sync-suite`, `untrusted-suite`, `standalone-suite`,
`reverse-migration-suite`, `Exit code:   0`.

The `EBUSY` stopped 1 of 2 runs at each head. `reviewComments.test.ts` is not in the diff (C0 file
list). Not run on the base. Declared in Known gaps.

## C2. Windows acceptance suite passes: holds (dc066d7)

carried from dc066d7: same head. `run-tests.js --acceptance-only` (`acceptance-dc066d7.log`):
`ACCEPTANCE passed: trust-security.acceptance (trusted)`, `... .restricted.acceptance`,
`... .vsix.acceptance`, `node exit=0`.

## C3. Item 1, drive-letter comparisons: holds

carried from dc066d7 (steps and helper tests) and 8eed487 (before and forced failures, which the
move does not touch).

```text
gates/base-scroll.log            STEP failed: scroll-sync-suite: source editor targets the scroll fixture
gates/base-standalone.log        STEP failed: standalone-suite  (actual 'c:\...', expected 'C:\...')
gates/base-preview-editing.log   STEP failed: preview-editing: Timed out waiting for the outside-root document-relative link to open in VS Code.
gates/forced-duplicate.log       STEP failed: preview-editing: a filename-stem link that became ambiguous must remain blocked
gates/forced-symlink.log         STEP failed: preview-editing: a bundle link whose symlink escaped at click time must remain blocked
gates/anchor-delayed-before.log  STEP failed: scroll-sync-suite: false !== true
gates/anchor-delayed-after.log   STEP done: scroll-sync-suite
```

The PR's "two blocked checks pass even with the file open" on the old code rests on the code and
that log, not on a run of the old checks: `git diff d4bf3d96 dc066d74 --
test/integration/previewEditing.test.ts` shows both old checks as `uri.fsPath === <path>`, and
`git grep` on d4bf3d96 shows both paths built by `path.join` (lines 276 and 291), while
`base-standalone.log` shows VS Code's lower-case drive. Limits: the negative check of
`untrusted-suite.ts` was not forced to fail; the Anchor failure was shown with an injected slow start
(the PR says so).

## C4. Item 2, "Timed out waiting for the first block": holds

carried from dc066d7: `passed: real-input/insert-blocks-from-preview` (C1, part 2). Before, carried
from 8eed487: `gates/ri-t28-1.log`: `Timed out waiting for the first block to reach the buffer.
Buffer: "# Incident review checklist\r\n..."`; `gates/ri-t28-2.log`: `Exit code:   0`.

## C5. Item 3, no EPERM after a forced launch timeout: holds

carried from 8eed487: the move changes neither the runner, `test/shared` nor the removals.
`STUDIO_LAUNCH_TIMEOUT_MS=25000 ... run-tests.js --scroll-only` (`forced-timeout.log`):
`LAUNCH TIMEOUT: ... exceeded its 25000 ms deadline`, `studio-cr568v1-* folders in TEMP after: 0`,
`grep -c EPERM`: `0`.

## C6. A removal error is added, never replaces; removals retry: holds (dc066d7)

carried from dc066d7: `out/reports/check/unit.log` of the preflight run: `a removal retries before it
fails`, `after a failed suite the removal error is added to its failure, never replaces it` pass,
`fail 0`. `ENOTEMPTY` not reproduced (declared).

## C7. Item 4, the reload suite no longer names /tmp: holds

carried from dc066d7: `git grep -nE "[\"'\`]/tmp" -- test/integration test/shared`: two comments and
the value `shortTemporaryRoot()` returns off Windows. Carried from 8eed487: `run-tests.js
--reload-only`: exit 0, manifest `"status": "passed"`. `C:\tmp` exists here, so the old code's
failure was not demonstrated.

## C8. Item 5, the targeted tests fail under load before and pass after: holds

carried from 8eed487 (made at afff576 on the tree before the commit; the move touches none of these
files). `gates/r1b-load-targeted-meta.log`, read again: `64 busy processes on 16 logical CPUs`.

```text
gates/load-before-node.log       pass 20, fail 4
gates/r1b-load-after-node.log    pass 24, fail 0
gates/pytest-load-before.log     2 failed, 16 passed in 379.30s
gates/r1b-load-after-pytest.log  18 passed, 2 warnings in 1051.05s
```

## C9. Limits raised only where slowness was shown: holds for the two measured limits

carried from 8eed487: `evidence/r2-proof.txt` (CR folder): 2.5 s, cut at 20 s, 16.6 s, 15.33 s,
260.7 s. `git diff -U0 d4bf3d96 dc066d74` read again: `SUBPROCESS_TIMEOUT_S = 600`,
`PROCESS_LIST_TIMEOUT_MS ... 60_000` and `DUMP_TOTAL_TIMEOUT_MS ... 3 * 60_000` on win32, as the PR
says. The 3-minute limit has no measurement (the PR says so).

## C10. Item 5, "the same load method, `just check` passes": NOT MET, accepted as a known gap

carried from 8eed487: no new load run, by my brief. `gates/r1b-check-load.log`:
`check: FAILED (release-tests, requirements-lint, unit, security)`, `check: total wall time
7210.2 s`. `check-concurrent-A.log`: `check: passed`; `check-concurrent-B.log`:
`check: FAILED (unit)`, one test, the render worker abort.

Acceptance: `chantier log CR-568`, 12:46:28Z and 12:46:33Z: `Chief of Staff, A-21: the unmet claim
'just check passes under load' is accepted as a known gap, by the Chief of Staff and not in the
owner's words; no round 3.` This is not the owner's decision. The claim stays unmet; it no longer
blocks this verdict because it was accepted and is declared (C13).

## C11. Linux heavy run and PR checks: holds (dc066d7)

carried from dc066d7: same head, judged in the third pass.

`gh run view 48056630428`: `completed`, `success`, `headSha dc066d74...`, attempt 1,
`workflow_dispatch`; `integration (1)`, `(2)`, `(3)`, `acceptance (trust-security)`, `stress (1)`,
`(2)`, `static`, `static-windows`, `security`, `perf`, the four visual jobs, `viewer-graph`,
`report`, `gallery`, `checks`: success; `release-check`, `toc-loop`, `tag-release`, `release`,
`pages`: skipped.
`gh pr checks 648` (run 48056620528, `completed success` at dc066d74): `checks`, `report`,
`security`, `static`, `static-windows`, `viewer-graph`, `visual` to `visual-4`, `visual-scope`:
pass; the others `skipping`. `gh api .../commits/dc066d74.../check-runs`, filtered to conclusions
other than success or skipped: no line.

## C12. `just preflight` passes on Windows: holds (dc066d7)

`gates/preflight-dc066d7.log`, read again; first line `dc066d74d76570b70413c841275046313e1752c1`:

```text
check: total wall time 163.2 s
check: passed
ci-static: passed
ci-security: passed
preflight: visual, viewer-graph, integration, acceptance, perf, report and gallery stages skipped on Windows; CI runs them
EXIT 0
```

`chantier handoff CR-568`: no long gate in `chantier.yaml`.

## C13. Posted PR description: holds (dc066d7, judged again now, closing description pass)

`gh pr view 648 --json body,headRefOid,title`: head `dc066d74...`, `OPEN`, `isDraft true`, updated
`2026-12-08T12:49:45Z`. `diff` of the posted body with `work/pr-body.md`: one trailing blank line
only. GitHub's `body_html`: 8 `<h2>`, 1 `<table>` (8 rows), 1 `<pre>`, lists; no `<img>`, no
`<details>`. `grep -ciE` of the body for role names, `STALE`, `UNVERIFIED`, the username, a home path,
images and a fold: `0`. No `before-after.md` in the CR folder, so no uncaptured pair to declare.

Claims and their proof:

- No product code, no product bug, no behaviour or changelog change: C0.
- Deliverables table: C3, C4, C5, C6, C7, C8. Changes and Impacts (limits, 3-minute dump): C9.
- "used wherever a VS Code path is compared with a path built by Node": `git grep` at dc066d74 for
  `fsPath` comparisons under `test/`. The direct `===` left in `test/integration` compare two VS Code
  spellings: `Uri.fsPath` on both sides (`openAtLine*`, `linkEditMode.ts:62`,
  `standalone-suite.ts:101`), or in `reverse-migration-suite.ts:116-122` a path joined from
  `workspaceFile.fsPath` (line 87-89). The other hits are fake-host tests or not path comparisons.
- "Tests that only need a process list now get a made-up one": `git diff d4bf3d96 dc066d74 --
  test/build/hangWatchdog.test.ts test/build/integrationRunEnd.test.ts`: both pass `listProcesses`.
- `just preflight` at dc066d7: C12. CI green box: C11; `gh pr checks 648` read again: every run check
  `pass`; run 48056630428 `completed success`, `headSha dc066d74...`, attempt 1.
- Review box at dc066d7: `chantier log CR-568`, 12:10:01Z: `move 8eed487..dc066d7 (conflict) inspector
  approved at dc066d74d76570b70413c841275046313e1752c1`.
- Autonomous decisions, the reworded sentence ("only tests change, and the failure was seen only under
  an artificial load or with two checks run at once"): "only tests change": C0. "seen only": each
  single whole check without added load passed (`check: passed` in `gates/check-noload.log`,
  `r1b-check-final.log`, `r2-check.log`, `preflight-8eed4875.log`, `preflight-dc066d7.log`, and
  `conflict-resolver/conflicts.md` at dc066d74, 159.0 s); the failed ones had 64 added processes
  (`r1b-check-load.log`) or ran two at once (C10). The sentence now states what was observed.
- Same section, "The project owner has not decided this and judges it before the merge", "without a
  further round of work": log 12:46:28Z and 12:46:33Z (A-21), C10.
- Known gaps, first bullet, carried from dc066d7 (same head, same logs): 6 `test_check_runner.py`
  tests `timed out after 600 seconds`; 3 `test_visual_scope.py` tests `timed out after 120 seconds`;
  one watchdog test; three speed budgets; `requirements-lint` `exit code -1073741502`.
- Second bullet (two checks at once, 60 ms against 50 ms): C10. Third bullet (`EBUSY`, one of two runs
  before and after the last rebase): C1. The accepted unmet claim (C10) is declared.
- Remaining bullets declare what is not addressed or not proven.

## Process

No code edited, no commit, no worktree created, no image captured, no test, suite or load run, no
background task started.

VERIFIED
