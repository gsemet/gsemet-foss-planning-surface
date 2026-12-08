# CR-564 verification

Head: 46d93401041a2e2d82abcf58261d8f3e235c0266
Base: 0577cefc20b2296e6a1da14a7c60d6bb57009ce7 (origin/main)
PR: https://github.com/gsemet/markdown-okf-schema-studio/pull/638 (draft)

Result: the change does what the specification says. One statement of fact in the PR description is
false (claim D1), so the verdict is NOT VERIFIED. The fix is in the description only: no code, test
or requirement change, and no new head.

All claims below are judged at 46d9340. `<wt>` is my detached worktree at the head
(`markdown-okf-schema-studio.worktrees/verify-564`, `just dev` first, removed at the end).
`<work>` is the CR's `work/` folder.

## Failed claim

### D1. PR body: "Each browser call of that lookup is now time-limited (commit `fef0731e`)" - FALSE (46d9340)

`fef0731e` bounded the harness lookup. At that commit `checkbox-toggle` still had its own, unbounded
`currentPreviewFrame`. The step got the bounded lookup from `e05f0b51` (2026-11-20).

- `git show fef0731e:test/integration/checkboxToggle.test.ts`: a local `async function currentPreviewFrame`
  with plain `locator(...).count()`, `frameElement()` and `getAttribute` calls, no bound per call, and no
  import of `./realInput/harness`.
- `git show --format= fef0731e -- test/integration/checkboxToggle.test.ts`: only the `setViewport` change.
- `git show e05f0b51 -- test/integration/checkboxToggle.test.ts`: removes the local `currentPreviewFrame`
  and adds `import { currentPreviewFrame, waitFor, waitForRender } from "./realInput/harness";`.
- The same 180 s hang came back after `fef0731e`: for the heads of CI runs 44651927198 (24c9eef0) and
  44694304978 (412ca69b), `git merge-base --is-ancestor fef0731e <head>` says yes,
  `... e05f0b51 <head>` says no, and the step has `39:async function currentPreviewFrame`.

The rest of the sentence holds at the head: the step uses the harness lookup, whose calls go through
`frameCall` (`FRAME_CALL_TIMEOUT_MS = 10_000`, `harness.ts` lines 149-172, 237).

Suggested text: "Each browser call of that lookup is now time-limited (the step has used the bounded
lookup since commit `e05f0b51`), so that hang cannot recur as such."

The same wrong attribution is in `03-change-spec.md` ("What the CI evidence shows", item 1) and in
`work/coder/r1.md`. It is in no file of the diff.

## Claims that hold

### 1. The wait asks for the page as well as the host (46d9340)

`git diff 0577cefc HEAD -- test/integration/checkboxToggle.test.ts`: `waitForCheckboxRender` asks for
the document URI, `phase === "ready"`, `documentVersion === document.version`, `myst-checkbox` in the
HTML, `requestId !== undefined`, `shownRequestId === requestId` and `webviewReady`.

`fnm exec -- node <work>/verifier/wait-probe.js <wt>` (compiled step, real `waitFor` and `previewState`,
fake host):

```text
A host-only harness waitForRender (base's wait), page not ready: RESOLVED after 0 ms
B step wait, page not ready (webviewReady false), 500 ms: REJECTED after 528 ms
C step wait, page told of an older request, 500 ms: REJECTED after 528 ms
D step wait, no requestId, 500 ms: REJECTED after 527 ms
E step wait, host and page ready: RESOLVED after 0 ms
F step wait, no active preview, 500 ms: REJECTED after 528 ms
G later-call bound (no timeout argument), page never ready: REJECTED after 10005 ms
H first-call bound (30000), page ready after 12 s: RESOLVED after 12006 ms
```

### 2. All four waits use it, 30 s then 10 s (answer 2); markers and lookup unchanged (46d9340)

`grep -nE "await waitForCheckboxRender|currentPreviewFrame\(page\)|markProgress\(" test/integration/checkboxToggle.test.ts`:
waits at 134 (`FIRST_RENDER_TIMEOUT_MS` = 30_000), 152, 179, 193 (no argument), each before a
`currentPreviewFrame(page)` (136, 154, 181, 195). Bounds: probe G and H.
`git diff 0577cefc HEAD | grep -cE "^[+-][^+-].*(@implements_req|@tests_req|markProgress)"` -> `0`.

### 3. A patched render also sets `webviewReady` (46d9340)

- Code: `src/page/features/contentPatch.ts` sets `context.requestId = next.requestId` (line 78) and calls
  `postPreviewReady()` (line 102); `onReady` (`src/session/features/rendering.ts` line 567) sets
  `readyRequestId`; `testHooks.ts` lines 197-198 compare it with the stage.
- Real window, by the Coder, round 1, uncommitted on another base (`evidence/r1-local-runs.md`, not run
  by me): waits 2 to 4 with `contentPatches` 1, 2, 3 and `webviewReady` true.
- At the head: waits 2 to 4 require `webviewReady` and passed in every round of claim 7.

### 4. A timeout names what the host reports (46d9340)

Probe B (same output shape for C, D and G):

```text
Error: Timed out waiting for the page to show the checkboxes of the current document version. Host reports: {"documentUri":"file:///w/tasks.md","phase":"ready","status":"success","documentVersion":1,"requestId":2,"shownRequestId":2,"webviewReady":false,"deferredWorkPending":false,"htmlAssignments":4,"contentPatches":0,"expectedVersion":1,"panelActive":true}
```

With no active preview (probe F): `Host reports: {"expectedVersion":1}`, no second error.

### 5. Out of scope and answers 1 and 3 respected (46d9340)

`git diff --name-only 0577cefc HEAD -- src test/integration/realInput test/integration/acceptance CHANGELOG.md .github package.json justfile | wc -l` -> `0`.
Five files change: `requirements/tiers/log.md`, `SwRS-MDOKFSTUDIO-BLOCK-058.md`,
`test/build/checkboxToggleRenderWait.test.ts`, `test/integration/checkboxToggle.test.ts`,
`test/shared/stressPlan.ts`. No timing log is added.

### 6. The build guard fails on the base's step and passes at the head (46d9340)

`bash <work>/verifier/guard-probe.sh <wt> 0577cefc20b2296e6a1da14a7c60d6bb57009ce7` after
`fnm exec -- npm run compile` (exit 0):

```text
== base step (0577cefc...)                          exit 1  the render wait asks that the page reported ready
== head step without webviewReady                   exit 1  the render wait asks that the page reported ready
== head step without shownRequestId === requestId   exit 1  the render wait asks that the stage the page is told about is the current request
== head step that imports waitForRender again       exit 1  no render of the step is waited on the host alone
== head step unchanged                              exit 0  pass 1, fail 0
```

It runs in `just check`: `grep` of `work/preflight-unit-red.log` line 58:
`✔ CR-564: checkbox-toggle waits for the page to show its render, not only the host`. Its comment names
CR-564 and both CI runs.

### 7. Heavy run 47952824844: green on attempt 1 at this head, 30 of 30 rounds (46d9340)

`gh run view 47952824844 --json attempt,conclusion,headSha,event,jobs`:
`attempt 1, success, workflow_dispatch, headSha 46d93401041a2e2d82abcf58261d8f3e235c0266`;
`integration (1)`, `(2)`, `(3)`, `stress (1)`, `stress (2)`, `static`, `static-windows`, `security`: success.

Job logs fetched with `gh run view --job <id> --log` into `work/scratch/artifacts-47952824844/`:

- `stress (1)`: `STUDIO_STRESS_REPEAT: 30`, `STUDIO_STRESS_SCENARIOS: checkbox-toggle`; 30 lines
  `PASS stress n/30 checkbox-toggle`, 0 `FAIL stress`; `stress: 30 round(s) passed`; checkout
  `git log -1 --format=%H` -> 46d93401...
- `stress (2)`: `no scenario of the trusted window was asked for` (empty shard, no round to count).
- `integration (1)`: `STEP done: checkbox-toggle (1929 ms)`, `ci-integration: passed`; `(2)` and `(3)`:
  `ci-integration: passed`.

No run was dispatched or re-run by me.

### 8. The two recorded failures read as the description says (46d9340)

`gh run view <id> --attempt 1 --log-failed`, saved under `work/scratch/artifacts-<id>/`:

- 43079731969: `STEP TIMEOUT: checkbox-toggle did not finish within 180000 ms; last progress marker: waiting for the first checkbox render`.
- 47280337900: `STEP failed: checkbox-toggle (10459 ms): Error: Timed out waiting for the rendered Studio webview`,
  frames with `"root":{"version":null,"requestId":null,"documentId":null}`; attempt 2 `success`.

### 9. Requirements and stress plan (46d9340)

- The "Known issues" section of BLOCK-058 is gone and one verification Method replaces it (diff). That
  is answer 5, whose condition (green stress run) is met by claim 7. The Method's bounds match probes G
  and H. No normative line changes.
- `requirements/tiers/log.md`: entry "checkbox-toggle waits for the page (CR-564)" under 2026-12-07,
  with Changed, Sources, Tests, Verified.
- `just requirements-update` in `<wt>`: exit 0, `0 indexes updated`, `0 requirement OKF projections updated`,
  `git status --short` empty (W2 broken-link warnings in PALETTE-264 and REVIEW-226, untouched files).
- `requirements-lint`: `check: requirements-lint passed (305.3 s)` in `work/preflight.log` (claim 10).
- `grep -rn BLOCK-058 src`: `blockEdits.ts:333`, `frontmatter.ts:386`, `sourceEdits.ts:74`, none changed.
- `test/shared/stressPlan.ts:87` has the one new comment line; `"checkbox-toggle"` stays at line 89.

### 10. `just check`, all 15 steps, at 46d9340 (46d9340)

Not run by me: read from the Driver's `work/preflight.log`, run in the CR worktree
(`git rev-parse HEAD` -> 46d93401..., `git status --short` empty). First lines: `rm -rf out .artifacts`.
Summary lists 15 steps, all `passed`, then `check: total wall time 306.0 s` and `check: passed`
(line 41). `$CHANTIER handoff CR-564`: no long gate in `chantier.yaml`.

An earlier run, `work/preflight-unit-red.log`, had `unit FAILED` on one test only,
`an abort stops the render at once, and the next render gets a fresh worker` (6034 pass, 1 fail), a
file the CR does not touch.

### 11. Description, other statements (46d9340)

- Posted body equals `work/pr-body.md` but for a trailing blank line
  (`gh pr view 638 --json body`, `diff` -> only `89d88 <` empty line).
- Mermaid renders: `node <work>/verifier/mermaid-probe.js ...` -> `rendered; 15 labels`; image opened:
  `verifier/evidence/pr-body-sequence-diagram.png`.
- Table "Before / After": claims 1, 2 and 4 (base wait: 10 s, no host report).
- "Changes", "Known gaps", "Autonomous decisions": match the diff, claims 1 to 9 and `02-answers.md`.
- "Impacts: No visual change": claim 5, nothing under `src/`.
- Title is a Conventional Commit subject; no change-request number or agent role in the body.
- Review box: `$CHANTIER log CR-564`: `r2 inspector approved at 201decec...`, `committed as 46d93401...`.
- Changelog "No user-facing change": `CHANGELOG.md` unchanged, commit type `test`.
- CI box: unchecked, left out of this verdict as briefed.

Note, not counted as a failure: "checked in the code and in a local VS Code window" names no SHA. The
window run was the Coder's uncommitted round 1. If the body is edited for D1, it could say that the
heavy run at 46d9340 passed those waits.

## Not judged

- `just preflight` as a whole: still running when this was written (in `security-scan`;
  `work/preflight.log` last written 01:53:58). It is the Driver's to read.
- PR run 47952805254 (`viewer-graph` red): left to the Driver, as briefed.

## Background tasks

None started. The detached worktree was removed (`git worktree remove --force`, exit 0; the folder is
gone).

NOT VERIFIED
