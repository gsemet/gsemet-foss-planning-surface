# CR-564 verification (pass 2: the posted description)

Head: 46d93401041a2e2d82abcf58261d8f3e235c0266
Base: 0577cefc20b2296e6a1da14a7c60d6bb57009ce7 (origin/main, parent of the head)
PR: https://github.com/gsemet/markdown-okf-schema-studio/pull/638 (draft)

Result: VERIFIED. The one failed claim of pass 1 (D1) is fixed in the posted description, and every
other line changed since holds. Same head as pass 1: no code, test or requirement change. CI is not
green (`viewer-graph` red on the pull request run); the description says so and leaves the box
unchecked.

All claims are judged at 46d9340. Pass 1 is kept whole in `verifier/verify-pass1.md`. No suite, gate
or CI run was run, re-run or dispatched in this pass. `<work>` is the CR's `work/` folder.

## What changed in the description (46d9340)

`gh pr view 638 --json body --jq .body | tr -d '\r' | diff <work>/verifier/pr-body-posted.md -`
(the file is pass 1's copy): five hunks only: line 35 (30 CI rounds), line 43 (D1), line 67 (Local
gates), line 69 (CI green), two bullets added after line 77 (Known gaps). Judged below as P1 to P5.
The posted body equals `<work>/pr-body.md` but for one trailing blank line (`diff` -> `96d95`).

## Changed lines

### D1. "the step has used the bounded lookup since commit `e05f0b51`" - holds (46d9340)

- `git show 'e05f0b51~1:test/integration/checkboxToggle.test.ts' | grep -nE "currentPreviewFrame|realInput/harness"`:
  `39:async function currentPreviewFrame` (a local lookup, no harness import).
- `git show --format= e05f0b51 -- test/integration/checkboxToggle.test.ts`: removes that function,
  adds `import { currentPreviewFrame, waitFor, waitForRender } from "./realInput/harness";`.
- `git show e05f0b51:test/integration/realInput/harness.ts | grep -nE "FRAME_CALL_TIMEOUT_MS =|frameCall\("`:
  every lookup call goes through `frameCall` (lines 132-140, 150, 217).
- `git merge-base --is-ancestor e05f0b51 HEAD` -> exit 0. At the head the step imports
  `currentPreviewFrame` from the harness (line 19) and uses it at 136, 154, 181, 195.
- `git log -S"async function currentPreviewFrame" -- test/integration/checkboxToggle.test.ts`: only
  `e05f0b51` and the initial import `a6ccb298`, so no local lookup came back.

### P1. "checked in the code and passed in the 30 CI rounds at 46d9340" - holds (46d9340)

- Run 47952824844, job `stress (1)` (log in `scratch/artifacts-47952824844/job-147095092790.log`):
  `STUDIO_STRESS_REPEAT: 30`, `STUDIO_STRESS_SCENARIOS: checkbox-toggle`, 30 `PASS stress n/30`,
  0 `FAIL stress`, `stress: 30 round(s) passed`.
- `grep -c "PASS checkbox screenshot: gfm/r0N-"` -> r01 30, r02 30, r03 30, r04 30: every round went
  past the later waits (r02 follows the second wait, r03 the third, r04 the fourth).
- `test/integration/realInput/run.ts:112` runs the whole step for `checkbox-toggle`.
- "In-place content patches, checked in the code": carried from 46d9340 (pass 1, claim 3): same head,
  `contentPatch.ts` line 102 `postPreviewReady()`, `rendering.ts` line 567.

### P2. Local gates: `just preflight` on Windows, and the earlier failure - holds (46d9340)

- `<work>/preflight.log` (first line `rm -rf out .artifacts`): `check:` summary with 15 steps all
  `passed`, `check: passed`, `ci-static: passed`,
  `security-scan: passed for commit 46d93401041a2e2d82abcf58261d8f3e235c0266 (blocking findings 0, failures 0)`,
  `ci-security: passed`, then the Windows skip line. `grep -cE FAILED` -> 0.
- `<work>/preflight-unit-red.log` (01:44, after the commit): `check: unit FAILED`, `pass 6034`,
  `fail 1`: `an abort stops the render at once, and the next render gets a fresh worker`,
  `the aborted render settled after 160.96 ms` (`renderWorker.test.js`).
- `git diff --name-only origin/main...HEAD`: five files, none is the render worker or its test.
- `$CHANTIER handoff CR-564`: no long gate in `chantier.yaml`; `log`: `just preflight passed at 46d9340`.

### P3. CI green line (unchecked): its statements hold (46d9340)

- `gh run view 47952824844 --json attempt,conclusion,headSha,jobs`: `attempt 1, success`, head
  46d9340; `integration (1)`, `(2)`, `(3)`, `stress (1)`: success. Rounds: P1.
- `gh run view 47952805254 --attempt 1|2|3`: each `failure`, head 46d9340, red jobs `viewer-graph`
  and the aggregate `checks` only.
- `<work>/ci-viewer-graph.log`, `-2.log`, `-3.log` (checkout `Merge 46d9340 into 0577cef`): each
  `tests 25, pass 24, fail 1`: `guard: the README's Cream and Dark picture table ...`, at
  `out/test/site/siteLayout.browser.test.js`.
- "Does not touch": the diff holds neither that test nor the pages it builds (`README.md`, `docs/`).

### P4. Known gaps, `viewer-graph` bullet - holds (46d9340)

- Same three logs: `page.goto: Timeout 30000ms exceeded`, `waiting until "networkidle"`.
- `<work>/ci-47952824844.log`, job `viewer-graph`: the same test passes (1863 ms), `tests 25, pass 25,
  fail 0`, `ci-viewer-graph: passed`.

### P5. Known gaps, Windows bullet - holds (46d9340)

`<work>/preflight.log` last line: `preflight: visual, viewer-graph, integration, acceptance, perf,
report and gallery stages skipped on Windows`; `justfile` `preflight` returns there on Windows.

## Description as a whole (46d9340)

- Renders: `gh api repos/gsemet/markdown-okf-schema-studio/pulls/638 -H "Accept: application/vnd.github.html+json"`:
  sections, task list and the changed lines render. Mermaid block unchanged (carried from 46d9340,
  pass 1, claim 11, `verifier/evidence/pr-body-sequence-diagram.png`).
- `grep -cE "STALE|UNVERIFIED"` on the body -> 0. `verifier/evidence/before-after.md` names no pair
  left uncaptured; no failed claim is accepted unfixed.
- Review box: `$CHANTIER log CR-564`: `r2 inspector approved at 201decec...`, `committed as 46d93401...`.

## Carried claims (same head; command and output in `verifier/verify-pass1.md`)

Each is carried from 46d9340: head, base and description line are unchanged.

1. The wait asks for the page as well as the host. `node verifier/wait-probe.js <wt>`: base wait
   `RESOLVED after 0 ms` with the page not ready; step wait `REJECTED after 528 ms`.
2. All four waits use it, 30 s then 10 s; markers unchanged. `grep` -> waits at 134, 152, 179, 193;
   probe G `REJECTED after 10005 ms`, H `RESOLVED after 12006 ms`.
3. A patched render also sets `webviewReady`: code lines under P1.
4. A timeout names what the host reports: probe B, `Host reports: {... "webviewReady":false ...}`.
5. Out of scope respected: `git diff --name-only 0577cefc HEAD -- src ... CHANGELOG.md | wc -l` -> `0`.
6. Build guard: `bash verifier/guard-probe.sh <wt> 0577cefc`: base step exit 1, head step exit 0.
7. Heavy run: judged again under P1 and P3.
8. The two recorded failures: `gh run view <id> --attempt 1 --log-failed`: 43079731969
   `STEP TIMEOUT: checkbox-toggle ... 180000 ms`; 47280337900 `Timed out waiting for the rendered
   Studio webview`.
9. Requirements and stress plan: `just requirements-update` in `<wt>` exit 0, `git status` empty.
10. `just check`, 15 steps: judged again under P2.

## Background tasks

None started. No worktree created.

VERIFIED
