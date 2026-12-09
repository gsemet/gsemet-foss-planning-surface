# CR-583 verification

Head: 2cd8bfddcdc9a265a869493f7d087b3a98655942

PR #665, base `chantier/batch-13/cr-581-follow-a-frontmatter-link-while-its-reso` (6c926a7a).
Paths are relative to this CR folder's `work/`, or to the worktree when they start with `test/`, `src/`, `out/` or `requirements/`.
`<run>` log files are `scratch/artifacts-<run>/`, fetched with `gh run view --job <job> --log`.

## Head and scope (judged at 2cd8bfd)

`git rev-parse HEAD`, `git status --porcelain`, `git ls-remote origin <base> <branch>`:

```
2cd8bfddcdc9a265a869493f7d087b3a98655942      (status: empty)
6c926a7ae634592806c43df391c7782733d7c17c  refs/heads/chantier/batch-13/cr-581-...
2cd8bfddcdc9a265a869493f7d087b3a98655942  refs/heads/chantier/batch-13/cr-583-...
```

`git diff --stat origin/<base>...HEAD`: `CHANGELOG.md | 3 +++`, `test/integration/commentWrite.test.ts | 5 +++++`, 2 files, 8 insertions, 0 deletions.

## Claim 1: the cause is shown by a log excerpt and a reproduction: PASS

Red CI logs (`grep -nE "STEP .*comment-write|repairOnSave"`):

```
ci-48418779482.log:463            STEP failed: comment-write (24404 ms): Timed out waiting for the save to finish.
ci-48418779482.log:466            at async repairOnSave (.../commentWrite.test.js:367:13)
scratch/logs/ci-48402213250.log:22114  STEP failed: comment-write (24623 ms): Timed out waiting for the save to finish.
scratch/logs/ci-48402213250.log:22117  at async repairOnSave (.../commentWrite.test.js:367:13)
```

Reproduction trace, `scratch/repro/probe-events.log`, run 53 (lines 911 to 919): the webview group takes the focus before the save, and the save does nothing.

```
after show old.md  | activeTextEditor=old.md | dirty=false v=1 | 1*[notes.md(dirty), >old.md] 2[>Studio · notes.md]
  . groups 1 2*
before save old.md | activeTextEditor=old.md | dirty=true v=2  | 1[notes.md(dirty), >old.md(dirty)] 2*[>Studio · notes.md]
after save old.md  | activeTextEditor=old.md | dirty=true v=2  | 1[notes.md(dirty), >old.md(dirty)] 2*[>Studio · notes.md]
```

Run 5 (lines 393 to 402) shows the same flip. A passing save (lines 173 to 178) stays `1*` and ends `dirty=false`.
Timeouts: `probe-baseline.log` runs 37 and 78 (of 80), `probe-events.log` runs 5 and 53 (of 88): 4 of 168.
`probe-fix.log` (compiled test patched with the same two calls, `scratch/repro/out/test/integration/commentWrite.test.js:327`): 127 `pass` lines, 0 matches of `fail|timed out`.

"Unable to write file" (named by the spec): `awk` over the logs shows its 2 lines inside `review-comments`, in red and green runs alike, so it is not the cause:

```
48418779482 (red):   review-comments 457..460, Unable lines 458, 459; comment-write fails at 463
48402213250 (red):   review-comments 22107..22111, Unable lines 22109, 22110
48430647370 (green): review-comments 1261..1264, Unable lines 1262, 1263; comment-write done
48430652194 (green): review-comments 1270..1274, Unable lines 1272, 1273; comment-write done
```

Which VS Code path delivers the late focus report is an inference, and the PR says so.

## Claim 2: `just check` passes and the PR's CI is green at the head: PASS

PR run 48430642176 (`gh api .../actions/runs/48430642176`): `{"status":"completed","conclusion":"success","head_sha":"2cd8bfdd...","run_attempt":1}`.
`gh pr checks 665`: `checks`, `security`, `static`, `static-windows`, `viewer-graph` pass; heavy jobs skipping (PR event).
It also lists `visual-scope pending` (exit 8): GitHub's stale job status. `gh api .../actions/jobs/148756007765` gives `conclusion: success`, `completed_at: 2026-12-09T23:27:44Z`, every step `completed/success`, in a run that is `completed`.

`just check` inside that run, on merge commit 30a0147b (2cd8bfd into 6c926a7, an ancestor of the head):

```
artifacts-48430642176/static.log:1045-1046           check: total wall time 215.5 s / check: passed
artifacts-48430642176/static-windows.log:1068-1069   check: total wall time 324.4 s / check: passed
```

The Driver side's local `just check` at 2cd8bfd: `conflict-resolver/conflicts.md` ("passed (exit 0, all 15 steps passed, total wall time 216.0 s)"); the 15 step logs in `out/reports/check/` are dated 2026-12-10 00:23 to 00:26.
Pre-push gate: handoff note "before first push at af6fb0c: just preflight: pass"; `preflight.log` ends `security-scan: passed for commit af6fb0cc...`, `ci-security: passed` (real-window stages skipped on Windows). af6fb0c is the pre-rebase commit.
Not rerun here: it is a CI check.

## Claim 3: heavy runs green at the head, `comment-write` passes in `integration (1)` of each: PASS

`gh run view <run> --json headSha,conclusion,attempt,jobs`:

```
48430647370  sha=2cd8bfdd... completed success attempt=1  workflow_dispatch  (no failed job)
48430652194  sha=2cd8bfdd... completed success attempt=1  workflow_dispatch  (no failed job)
```

`grep` of the `integration (1)` job logs (jobs 148756037900 and 148756051090), both checked out at 2cd8bfdd (line 120):

```
48430647370:1266  STEP done: comment-write (4752 ms)   ...:1342  ci-integration: passed
48430652194:1276  STEP done: comment-write (4276 ms)   ...:1353  ci-integration: passed
```

## Claim 4: no assertion, timeout or retry changed, no product code: PASS

`git diff origin/<base>...HEAD`: the test hunks are one import (`previewGroupUnlocksSettledForTests`) and, before `await repairOnSave(extensionRoot);`, two comment lines, `disposeActivePreviewForTests();` and `await previewGroupUnlocksSettledForTests();`. No line removed or modified. No file under `src/`. No requirement or marker moved.

Observation, not a failure: `repairOnSave` used to run with the preview open (the passing trace shows `2[>Studio · old.md]`) and now runs with it closed. Its assertions never referred to a preview, and the save path asks for none (`src/host-vscode/activation.ts:188`, `src/session/hostEvents.ts` `onDocumentWillSave`). The PR states it under "Known gaps".

## Claim 5: CHANGELOG line: PASS

Diff of `CHANGELOG.md`: one entry under `## Unreleased`, starting "Test-only:", ending "(CR-583 flaky-comment-write-save-timeout, PR #665)".

## Claim 6: the PR description matches the head: PASS

`gh pr view 665 --json body,headRefOid` (head 2cd8bfdd): "4 save timeouts in 168 local loops ... none in 127" matches claim 1; "Assertions, timeouts and commands are unchanged" matches claim 4; "just check on Windows at 2cd8bfd" and "CI green ... two full runs" match claims 2 and 3; the unchanged Undo with the preview open is at `test/integration/commentWrite.test.ts:143-145`, as "Known gaps" says; the earlier `stock-coexistence` failure matches the handoff note on run 48424221920.

Nothing visual: no screenshot, per the evidence plan. No real-window run repeated locally, per the evidence plan. No probe or background task started.

VERIFIED
