# CR-564 verification (pass 3: the move to 1951810)

Head: 1951810e6a0f066c1b1e6f4df24a84100825963a
Base: 361fdbf884ceab2580fef3460f7c142f8bb5e63e (branch of CR-565)
Previous judgment: 46d93401041a2e2d82abcf58261d8f3e235c0266 on 0577cefc (`verifier/verify-pass2-46d9340.md`,
`verifier/verify-pass1.md`)
PR: https://github.com/gsemet/markdown-okf-schema-studio/pull/638 (draft)

Result: VERIFIED, for the code at the head. The posted description is stale (list at the end) and
gets its own pass. No local `just preflight` pass exists at this head; the Driver runs it after this
verdict. No unit suite, preflight, gate or CI dispatch was run here.

`<work>` is the CR's `work/` folder, `<wt>` the CR worktree.

## The move (1951810)

M1. The CR's own change is the same, plus one blank line.
- `git range-diff 0577cefc..46d93401 361fdbf8..HEAD`: commit 1 differs only in the surrounding
  context of `requirements/tiers/log.md` (and the blank line after its entry now being context);
  commit 2 is new: `1951810e docs: restore the blank line before a requirements log entry`.
- `git diff --stat` old and new: the same five files, `65 insertions(+), 9 deletions(-)`; the sha1 of
  the added and removed lines of each file is equal old and new.
- `git diff HEAD~1 HEAD`: one `+` line, blank, in `requirements/tiers/log.md`.

M2. The restacked base changes nothing the step is made of.
- `git rev-parse 46d93401:<path>` against `HEAD:<path>`: identical for
  `test/integration/checkboxToggle.test.ts`, `realInput/harness.ts`, `realInput/run.ts`,
  `acceptance/support.ts`, `extensionApi.ts`, `trusted-suite.ts`, `package.json`,
  `package-lock.json` and the whole of `src/`.
- `git diff --name-only 0577cefc 361fdbf8`: 42 files. Those that run near the step were read:
  `test/shared/stressPlan.ts`, `trustedParts.ts`, `hangWatchdog.ts`, `integration/run-tests.ts`, the
  `justfile`, `ci.yml`. They add the on-demand `reverse-migration` stress launches, the gitleaks scan
  and a function in `hangWatchdog.ts` (`markProgress` unchanged). Also changed, in other steps:
  `radioChoice.test.ts` (runs after `checkbox-toggle`), `qa210Replays.ts`, `wideTableTab.ts`,
  `reverse-migration-suite.ts`, `performanceProbe.ts`.
- Compiled head `hostStressPlan` with `STUDIO_STRESS_REPEAT=30`,
  `STUDIO_STRESS_SCENARIOS=checkbox-toggle`: `shard 1 trusted {"repeat":30,"scenarios":["checkbox-toggle"]}`,
  the other three windows `undefined`; `reverseMigrationStressRounds` -> `undefined`.

## Evidence at the head by the real flow

`<wt>/out` was compiled before this pass (07:42). A fresh `tsc --outDir out/verifier-tsc` (exit 0,
removed after) gave the same JavaScript for the step, the guard, the harness and `support.ts`
(`cmp`: `same` for the four).

C1. The wait asks for the page as well as the host (1951810).
`node <work>/verifier/wait-probe.js <wt>` (the compiled step's own `waitForCheckboxRender`, the real
harness `waitFor`; `vscode` and the extension API stubbed):
- A, the old host-only `waitForRender`, page not ready: `RESOLVED after 0 ms`.
- B, step wait, `webviewReady` false: `REJECTED after 915 ms`.
- C, `shownRequestId` older than `requestId`: `REJECTED after 501 ms`.
- D, no `requestId`: `REJECTED`. E, host and page ready: `RESOLVED after 0 ms`. F, no preview: `REJECTED`.

C2. Bounds: 30 s for the first wait, 10 s for the later ones (1951810).
Same probe: G, no timeout argument, `REJECTED after 10029 ms`; H, 30000, page ready after 12 s,
`RESOLVED after 12028 ms`. The four call sites: step file identical to 46d9340 (M2), carried from
46d9340: lines 134, 152, 179, 193.

C3. A timeout names what the host reports (1951810).
Probe B: `Host reports: {... "phase":"ready","status":"success","documentVersion":1,"requestId":2,
"shownRequestId":2,"webviewReady":false, ... "htmlAssignments":4, ... "expectedVersion":1,"panelActive":true}`.

C4. The build guard fails on the old step and passes on the head's own file (1951810).
`bash <work>/verifier/guard-probe-copy.sh <wt> 361fdbf8 <work>/scratch/guard-1951810` (a copy; the
worktree's file is not touched):
- base step: exit 1, `the render wait asks that the page reported ready`
- head step without `webviewReady`: exit 1, same message
- head step without `shownRequestId === requestId`: exit 1, `... the stage the page is told about is the current request`
- head step importing `waitForRender` again: exit 1, `no render of the step is waited on the host alone`
- head step unchanged: exit 0, `pass 1`

C5. Requirements are valid at the head (1951810).
`just requirements-lint` in `<wt>`: exit 0 (`99 StRS checked, 658 SwRS citations, all valid`,
`97 StRS checked, all parse`); `git status --short` empty. The CR's log entry now stands apart under
`## 2026-12-07` (`log.md` lines 31-33).

## PR checks (1951810)

`gh run view 48003081580`: `pull_request`, attempt 1, `success`, head 1951810. `success`: `static`,
`static-windows`, `security`, `viewer-graph`, `visual` 1-4, `report`, `checks`. `skipped`:
`integration`, `stress`, `acceptance`, `perf` (not run on a pull request).
- Job `static` log: `Merge 1951810e... into 0b2c073c...` (0b2c073c is an ancestor of the head, so the
  merged tree is the head's), `release-tests passed`, `requirements-lint passed`, `unit passed`,
  `check: passed`, `ci-static: passed`.
- Job `viewer-graph` log: `guard: the README's Cream and Dark picture table ...` passes, `tests 25,
  pass 25, fail 0`, `ci-viewer-graph: passed`. The red of 46d9340 and 63e54cb is gone at this head.

## The heavy run (47952824844, at 46d9340, attempt 1, success)

H1. The 30 of 30 rounds of `checkbox-toggle`: carried from 46d9340: the step, its harness, the stress
entry point `realInput/run.ts`, `src/` and the dependencies are identical (M2), and the head's stress
plan still gives the same 30 rounds. Counts judged at 46d9340 (pass 2, P1).

H2. The step's pass inside the integration jobs: carried from 46d9340, same reason; the steps before
it in its launch (`open-at-line-studio` and earlier) import none of the changed step files from
`trusted-suite.ts` (its only one is `radioChoice.test`, which runs after). `realInput/run.ts` does load
`performanceProbe`, `wideTableTab` and `qa210Replays`; the `checkbox-toggle` plan runs none of them.

H3. The three `integration` jobs as a whole: NOT carried as evidence for the head. The base changed
other steps and the runner (M2), and no heavy run exists after the restack (`gh run list` on the
branch: the only `workflow_dispatch` is 47952824844). These changes belong to the CRs below in the
stack; the CR's own claim does not rest on them. No new dispatch is needed for this CR's claim.

## Other claims

- A patched render also sets `webviewReady`: carried from 46d9340: `src/` identical (M2).
- Out of scope respected (no `src/`, no CHANGELOG): `git diff --stat 361fdbf8 HEAD`: five files,
  tests and requirements only (1951810).
- The two recorded CI failures and the `e05f0b51` statement: carried from 46d9340: historical runs and
  commit, harness identical.

## Not established at the head

No local `just preflight` pass at 1951810. `<work>/preflight-1951810.log`: `release-tests FAILED`
(`test_ci_static_ends_with_failed_when_a_step_fails_in_either_scope`: `just ci-static windows` timed
out after 120 s) and `unit FAILED` (181 failures, with `The service was stopped` from esbuild). The
Driver's note says the run hit a 10 min tool limit under load; that cause is the note's, not proven
here. CI `static` and `static-windows` pass at the head. `$CHANTIER handoff CR-564`: long gate not
passed at 1951810.

## Description lines stale at 1951810 (not judged as a pass; for the Driver)

Line numbers of `gh pr view 638 --json body`.
- 35-36: "30 CI rounds ... before its last rebase": several rebases since; name `carried from 46d9340`
  with its reason.
- 69: "`just preflight` passes on Windows at 63e54cb": no pass at 1951810 yet.
- 70: "Review: independent review approved at 63e54cb": 63e54cb is not in the head's history; the
  Driver's log has the approved pass at 92581f6, committed as 63e54cb: say carried, with the reason.
- 71-74 (CI green, unchecked): `viewer-graph` is no longer red; run 48003081580 is green at 1951810.
  The heavy run needs `46d9340`; "the three integration jobs" must not read as proof for this head (H3).
- 83-84 (Known gaps): name the heavy run's SHA; the base has since changed other integration steps.
- 85-86 (Known gaps): "The `viewer-graph` job of the pull request is red": false at 1951810, remove.
- 87: "The local gate ran on Windows only": true only once a local gate passes at the head.

## Background tasks

One command of mine (CI log reads) went to the background on its own and completed (exit 0); nothing
is left running. No worktree created. Nothing committed or edited in `<wt>`.

VERIFIED
