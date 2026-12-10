# CR-585 verification, round 1

Head: 200aedf1875698e973e9052f618fbe9c4997a88c

Base: HEAD~1 = origin/main = 9e20055e8b6ec87c5a9af67a88371e5541907a42. PR 673, draft, headRefOid
equal to the head. Windows 11, Node 24. `git status --porcelain` empty before and after. Paths
below are relative to the worktree, or to this CR folder (`work/...`, `evidence/...`). No claim is
carried from an earlier pass. All claims judged at 200aedf.

## C0. Scope: three test files, no limit raised, no retry (200aedf)

`git diff HEAD~1 HEAD --stat`: `test/host/lifeReq.requirements.test.ts` (+2),
`test/session/toolbarReq.requirements.test.ts` (+14 -7), `test/site/videoGallery.browser.test.ts`
(+2). The diff read whole: no product code, no timeout value changed, no retry, no marker moved. The
two new waits (`page.waitForFunction`, `studio.until`) use their existing default limits.

## C1. The three fixes: base fails with the reported message, head passes, same delay (200aedf)

`node work/verifier/flows.mjs force` from the worktree. The base test is `HEAD~1`'s source compiled
by the project's `tsc` beside the head's; both run under the same forced delay in compiled `out/`
only. The delays are mine, not the coder's rules: the `.webm` response 1.5 s late (test server); the
second wikilink request's first disk read 100 ms late (product `previewNavigator.js`); every render
2 s longer on real disk turns (product `renderPipeline.js`). The script recompiles afterwards.

```text
== video: BASE   fail 1  AssertionError: the picture moves  (actual false, expected true)
== video: HEAD   pass 1 fail 0
== wikilink: BASE  fail 1  AssertionError: a request after the search ended runs a new one, 3 !== 2
== wikilink: HEAD  pass 1 fail 0
== missing: BASE   fail 1  AssertionError: The input did not match /Returned text\./u
== missing: HEAD   pass 1 fail 0
recompiled: forced files restored
```

## C2. The wikilink test still detects a lost sharing of the search (200aedf)

`node work/verifier/flows.mjs mutate wikilink` (links.js made to never reuse a running search):

```text
== HEAD test: fail 1  AssertionError: two requests share one search, 2 !== 1
```

## C3. Unforced repeats of the three files (200aedf)

Five runs each, `STUDIO_REQUIRE_CHROMIUM=1 node --import ./scripts/register-myst-patches.mjs --test
<compiled file>`:

```text
videoGallery.browser.test.js        5 of 5: tests 2  pass 2  fail 0 skipped 0
toolbarReq.requirements.test.js     5 of 5: tests 47 pass 47 fail 0 skipped 0
lifeReq.requirements.test.js        5 of 5: tests 62 pass 62 fail 0 skipped 0
```

The PR's "20 of 20": `work/scratch/2a-repeats.log`, `4a-repeats.log`, `4b-repeats.log`, 20 lines
each, all `fail 0`.

## C4. Integration run end: a slow process list fails both tests (200aedf)

`node work/verifier/runend.mjs` (compiled `listProcesses` answers after 25 s, then recompile):

```text
forced: exit 1, tests 5 pass 3 fail 2 ("launch ... lost at once", "missing on one poll only ... deadline")
as committed, 3 runs: tests 5 pass 5 fail 0
```

`git merge-base --is-ancestor 970f3d09 origin/main`: yes. `... 970f3d09 63e54cb`: no. `git show
970f3d09 -- test/build/integrationRunEnd.test.ts` adds `listProcesses: async () => []`. The link to
the failure CR-564 saw stays an inference, and the PR says so.

4242 claim: `test/shared/launchWatchdog.ts` `killProcessTree` adds the root pids and calls
`process.kill(pid, "SIGKILL")`; a lost root is not signalled, so only the timeout case reaches it:
"one case" is right.

## C5. Failures already fixed by 970f3d09 (200aedf)

CR-568 archive `261208-1521-568-...`, `work/verify.md` at dc066d7: C3 (drive-letter case), C4
(first block: base log shows a `\r\n` buffer; part 2 then passes
`real-input/insert-blocks-from-preview`). `git diff dc066d74 970f3d09 --stat -- test src`: empty, so
the verified tree is what landed. `git show 970f3d09 -- test/integration/realInput`: the expected
text is now converted to CRLF when the document is CRLF. Not rerun here, as the PR says.

## C6. `just check` under load and concurrent runs (200aedf)

CR-568 `work/verify.md` C10: 64 added processes, `check: FAILED`; `check-concurrent-A.log` passed,
`check-concurrent-B.log` one failure, `renderWorker.test.js`: "the aborted render settled after
59.97 ms"; `test/node-services/renderWorker.test.ts:108` asserts `settleMs < 50`, unchanged. No load
run redone.

## C7. Reproduction records against their logs (200aedf; logs in `work/scratch/`)

- open-at-line: `part1-runs.log` 37 runs, 28 exit 0, 9 exit 1; each of the 9 fail logs has `STEP
  done: open-at-line` then `STEP failed: review-comments ... EBUSY`. `patch-integration.js` cuts
  part 1 to the four steps named. CI run 47771371770: attempt 1 failed job `integration (1)`,
  attempt 2 success, head 0577cef.
- requirements home: `2b-load32-runs.log` 5 of 5 exit 0, `2b-load64-runs.log` 3 of 3 exit 0
  (`under-load.js`). The 570 s run outlived the 540 s busy processes by about 30 s: immaterial.
- webview: `part2-runs.log` 20 runs; run 9 failed with "Timed out waiting for the rendered Studio
  webview", run 19 with the EPERM the PR names. Limit: the host and frame state lines exist only as
  copied into `evidence/r1-proof.txt` (the part 2 diagnostic log was removed).
- EBUSY: 9 of 37; `diag-part1-first14.log` (4) and `diag-part1-rest.log` (5): writable again after
  0 to 28 ms; no holder from Restart Manager in all 9, none from the handle watch in the 5 where it
  ran; `holders-positive-control.log` names the PowerShell holder by both. All 9 stacks are at the
  patched compiled line of `fs.writeFileSync(filePath, moved)` (133 without, 134 with the watch
  line), the first write after the save.
- No change was made for any of these (C0), as tests-Q2 asks.

## C8. Gates and CI at the head (200aedf)

- `work/gates/preflight-200aedf1.log`: line 1 is the head SHA; `check: passed`, `ci-static:
  passed`, `ci-security: passed`; its last line says the other stages are skipped on Windows. Not
  rerun. `chantier handoff CR-585` records "just preflight at 200aedf: pass".
- `work/gates/check-200aedf1.log`: line 1 is the head SHA, ends `check: passed`.
- `just ci-viewer-graph` local: `work/scratch/gate-ci-viewer-graph.log`, 25 pass, 0 skipped (log not
  stamped with a SHA; CI `viewer-graph` passes at the head).
- `gh pr checks 673`: checks, static, static-windows, security, viewer-graph, visual-scope pass;
  the rest skipping. Run 48550047937: head 200aedf, attempt 2, success; attempt 1 `static-windows`
  failure with the `just ci-static windows` step left `in_progress`.

## C9. Posted PR description (200aedf)

`gh pr view 673 --json body,title,headRefOid`. Table and three fixes: C1, C3 (the 500 ms and 30 ms
waits are in `HEAD~1`'s sources). Already handled: C4, C5, C6. Not explained: C7. Changes, Impacts,
Blast radius: C0 (tests only, nothing visual, one commit). Test plan: C1, C8; review box: handoff
note "r1 approved at 9e20055e..., committed as 200aedf". Every one of the six items of
`intake/request.md` has a fix or a written record. No claim found false.

Not shown by anyone, and the PR does not claim it: that the original once-only failures happened
exactly as forced, or that the unexplained ones are gone. The `review-comments` step still fails on
this machine (declared in the PR).

VERIFIED
