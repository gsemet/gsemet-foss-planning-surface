# CR-559 verification

Head: f6e09fdb573cd5f8f2c4b51f14b4cf298d540a17

Judged 2026-12-06 at f6e09fd, every claim (nothing carried). Job logs read are in
`work/scratch/artifacts-verifier/job-<id>.log`, fetched with
`gh api --allow-escape-sequences repos/gsemet/markdown-okf-schema-studio/actions/jobs/<id>/logs`.
No local real-window run (Windows): the real flow is CI. No background task was started.

## 1. Pushed head, base and diff (f6e09fd)

- `git rev-parse HEAD`; `git ls-remote origin <branch> main`: branch f6e09fdb573c..., main 319185d41273...
- `git merge-base origin/main HEAD`: 319185d4... (= origin/main). `git status --porcelain`: empty.
- `git diff --stat origin/main...HEAD`: `previewWindow.ts` (test/integration/realInput), `run.ts` (same folder),
  `test/shared/stressPlan.ts`; 3 files, +76 -11. Commits d8723733, f6e09fdb.
- `git diff --name-only origin/main...HEAD -- src requirements package.json CHANGELOG.md | wc -l`: 0.

## 2. Stress: `preview-group-lock` 60/60 green at the head (f6e09fd)

- `gh run view 47702288584 --json headSha,conclusion,event,jobs`: headSha f6e09fdb..., workflow_dispatch, success.
- Job stress (1) 146248829183: `STUDIO_STRESS_REPEAT: 60`, `STUDIO_STRESS_SCENARIOS: preview-group-lock`,
  checkout f6e09fdb..., `stress: 60 round(s) of preview-group-lock`, `PASS stress 60/60 preview-group-lock (6248 ms)`,
  `stress: 60 round(s) passed`, `ci-stress: passed (60 rounds, shard 1)`.
  `grep -c "PASS stress [0-9]*/60 preview-group-lock"`: 60; `grep -c "FAIL stress"`: 0.
- Job stress (2) 146248829391 ran no scenario (`11 rounds x 0 scenarios`): the 60 rounds are shard 1's.
- Answers 2 and 3: key only in `STRESS_ON_DEMAND_SCENARIOS` (diff of `stressPlan.ts`), mapped to
  `scenarioPreviewGroupLock` in `run.ts`, 60 rounds. Default trusted plan and hang watchdog not in the diff.
- 60 rounds in one window, each running the whole scenario with its leak canary (a).

## 3. Heavy run green at the head; the group lock scenario ran in integration (f6e09fd)

- `gh run view 47702292549 --json headSha,conclusion,jobs`: f6e09fdb..., success; `integration (1)` 146248840116
  and `integration (2)` 146248840220 success; `checks`, `report` success.
- Both logs check out f6e09fdb573c..., so the test file is the head's.
- Job 146248840220: `STEP start: real-input`; `PASS real-input screenshot:
  toolbar-navigation/r04-quick-open-beside-preview` (a capture of `scenarioPreviewGroupLock`, taken before
  case (f)); later scenarios' captures follow (`lifecycle-sync/r09`, ... `palette-slash/r09`);
  `STEP done: real-input (401917 ms)`; `ci-integration: passed`.
  `grep -c -E "Real-input failure|Real-input integration failed"`: 0. `run.ts` awaits the scenario in sequence
  before those later ones, so case (f) ran and passed. The log prints no line of its own for case (f).

## 4. PR checks green at the head (f6e09fd)

- `gh pr view 623 --json headRefOid,mergeStateStatus`: f6e09fdb..., CLEAN, MERGEABLE, still draft.
- `gh pr checks 623`: checks, report, security, static, static-windows, viewer-graph, visual, visual-2, visual-3,
  visual-4, visual-scope pass; integration, stress, acceptance and release jobs skipping (not run on a PR).

## 5. The root cause record supports the PR body (f6e09fd)

- Original failure, job 140026869395 of run 45853781390: `STEP failed: real-input (380458 ms): the user's lock
  survived: Quick Open from the locked group opened elsewhere`, `2 !== 1`. Its focus trace holds the lines the
  diagnosis cites (`-1423 ms window-blur active iframe.webview.ready`, `-1341 ms window-focus`, `-1340 ms focusin`
  editor, `-607 ms` Quick Open).
- `git show 5f0746d:.../previewWindow.ts`: old order = preview open, then `focusThirdEditorGroup`,
  `lockEditorGroup`, close. The PR's "Before" diagram matches; the head's order matches "After".
- VS Code 1.148.0 and 1.149.0 workbench sources (installed copies), `grep -o -F`: one match each for
  `removeGroup(...)...this.count!==1`, `this.on("did-focus",()=>{this.handleFocusChange(!0)})`, the synchronous
  group `focus(){...this._onDidFocus.fire()}`; `interval = 250` in `webview/browser/pre/index.html`.
- Product unlock excluded: `src/host-vscode/groupFocus.ts` `groupsToUnlock` selects only groups known at release,
  still open and free; `groupLock.ts` passes free = `tabs.length === 0 && !hasLivePanelIn`. The user's group holds
  `fourth-t39.md`, so it is never selected; the preview's group is removed with its last editor. The one remaining
  route (a focus command landing on a shifted group) is excluded by the timing argument, an inference.
- "160 repetitions of the earlier order passed": runs 47698567144 (head d872373, job 146237092945: 60 PASS) and
  47699732488 (head d872373, job 146240794967: 100 PASS, `stress: 100 round(s) passed`). d8723733 keeps the old order.
- "The cause is inferred", "not reproduced", "no run fails on the old order on demand": stated as limits in the PR
  body and in `diagnosis.md`. The cause is NOT proven by observation; this verification does not prove it either.
- Spec gap, disclosed: "What changes" asks to reproduce the race before fixing. It was tried (160 rounds), not
  achieved. The spec's evidence list asks for a red run only for a product cause. Not counted as a failed claim.
- `diagnosis.md` predates the 100-round result ("further runs were still queued"); the figures above settle it.
- "the preview, not the user's group, is then the active group": not asserted directly before the close; supported
  by the lock wait on columns 2 and 3 (`lockNewPanelGroup` locks only an active panel). The head asserts
  column 1 is active after the close.

## 6. Spec items in the test (f6e09fd)

- `git diff origin/main...HEAD`: no retry, longer timeout or added sleep around Quick Open; new waits read the
  workbench page's `locked` class; the 12 x 50 ms stability loop is unchanged from the base.
- Failure report: the `catch` appends groups, active group, `previewGroupFocusMovesForTests(caseStart)` and page
  groups. Read in code only: no run at the head failed, so its output was never observed.
- Cleanup unlocks the group holding `fourth-t39.md`: read in code; 60 consecutive rounds passed.
- LIFE-151 S5 ("a group the reader locked that holds other tabs / a preview is closed in another group / stays
  locked") is still the case exercised, with the lock taken before the preview opens.

## 7. Requirements and local gates (f6e09fd)

- `just requirements-update` (run here): exit 0, `0 indexes updated`, `0 requirement OKF projections updated`
  (W2 broken cross-link warnings on SwRS files this diff does not touch); `git status --porcelain` empty after.
- No SwRS or product change (claim 1: 0 paths under `src`, `requirements`).
- `work/preflight-f6e09fdb.log` (first line `rm -rf out .artifacts`; it carries the SHA on its security line):
  `ci-static: passed`, `security-scan: passed for commit f6e09fdb573c...`, `ci-security: passed`, other stages
  skipped on Windows (CI ran them, claim 3). Not re-run here. `chantier handoff CR-559` records
  `just preflight at f6e09fd ... pass` and `just check: pass`.
- "Review: approved at d872373 with the changes then uncommitted, committed unchanged": the handoff notes record
  the approval and the commit; the identity of the uncommitted tree with f6e09fd was not re-checked.
## 8. Posted PR description, pass of 2026-12-06 (f6e09fd)

Claims 1 to 7 above are carried from f6e09fd: same head, no move. Posted body saved in
`work/scratch/artifacts-verifier/pr-body-posted.md` (`gh pr view 623 --json body -q .body`).

Holds:
- Head and checks: `gh pr view 623 --json headRefOid,isDraft`: f6e09fdb..., draft; `gh pr checks 623`: every check that
  ran passes, the others are skipping.
- Render: `node work/verifier/render-mermaid.cjs <worktree> <posted body>`: `rendered`, both subgraphs and 8 nodes.
  No image in the body.
- Summary: `gh run view 45853781390`: push on main, 5f0746d, failure. `git diff --stat e2b2235 5f0746d`: 19 files,
  styles, tests, requirements, changelog; no editor-group code or real-input test. Cause worded "most likely".
- Deliverables, Changes, Impacts, Blast radius, Autonomous decisions bullets 1 and 3: match
  `git diff origin/main...HEAD` (3 files, test code only; order of case (f), page lock waits, failure dump format,
  cleanup, on-demand key; groups 2 and 3 locked at the close; column 1 asserted after it).
- Test plan, Review box: `chantier log CR-559`: `r3 inspector approved at d87237333c4f...`, then
  `r3 approved at d8723733, committed as f6e09fdb`. CI box: claims 2 to 4. Gates: `chantier handoff CR-559` records
  `just check: pass` and `just preflight ... pass` at f6e09fd; requirements-update is claim 7.
- Known gaps: both bullets are claim 5. No STALE or UNVERIFIED mark. Title and body: no CR, batch or round id, no
  agent role. "Internal references" is optional in `.github/PULL_REQUEST_TEMPLATE.md`; its absence is allowed.

Fails:
- A. Test plan, "Local gates" box: "`just check`, `just requirements-update` and `just preflight` ... pass" names no
  SHA (read in the posted body; the Review and CI boxes name theirs). The proof exists at f6e09fd. Fix: "Local gates
  at f6e09fd: ...". Same pass, optional: name 5f0746d for "failed once in CI" and d872373 for the 160 repetitions.
- B. Autonomous decisions, bullet 2: "The new order is proved by 60 repetitions of the scenario in CI, all passed."
  Not proven: the earlier order passed 160 of 160 (runs 47698567144 and 47699732488, claim 5), so 60 green rounds do
  not tell the two orders apart; the body's Known gaps says the cause is inferred. What claim 2 proves: the new
  order passed 60 of 60. Fix, for example: "The new order was run 60 times in CI, all passed; this does not by itself
  show the failure is gone, as the earlier order also passed its repetitions."

The code verdict of claims 1 to 7 is unchanged; only the posted description fails.

NOT VERIFIED

## 9. Posted PR description, second pass of 2026-12-06 (f6e09fd)

This section supersedes the verdict of section 8. Same head, no move; claims 1 to 7 carried from f6e09fd: same head.

- `git rev-parse HEAD`, `git ls-remote origin <branch> main`, `git status --porcelain`: branch and HEAD f6e09fdb573c...,
  main 319185d41273..., clean. `gh pr checks 623`: checks, report, security, static, static-windows, viewer-graph,
  visual to visual-4, visual-scope pass; the others skipping.
- `gh pr view 623 --json body -q .body` saved as `scratch/artifacts-verifier/pr-body-posted-2.md`; `diff` against the
  body of section 8: two lines changed, nothing else.
- Failed claim A, fixed: "Local gates at f6e09fd: ..." names the head. Proof: `chantier log CR-559`: `at f6e09fd: just
  check: pass`, `just preflight at f6e09fd (Windows: static and security stages): pass`; requirements-update is claim 7.
- Failed claim B, fixed: "The new order was repeated 60 times in CI and passed 60 of 60." states only what claim 2
  proves (job 146248829183, 60 PASS, 0 FAIL, head f6e09fd).
- Unchanged lines: carried from f6e09fd (section 8, "Holds"), including the mermaid render.
- "committed unchanged as f6e09fd": `stat -c '%y'` on the three changed files: last writes 21:31:29 and 22:03:59 +0100,
  before the round 3 coder-done note (21:07:13Z = 22:07:13 +0100) and the commit (22:07:55 +0100); `git status`
  clean. Log: `r3 approved at d8723733, committed as f6e09fdb`.
- `grep -n -i -E "round|inspector|coder|driver|verifier|CR-|batch|STALE|UNVERIFIED|!\[|<img"` on the new body: no match.

VERIFIED
