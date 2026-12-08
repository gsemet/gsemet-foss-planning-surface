# CR-564 verification (pass 4: the posted description)

Head: a42cafa9867af4f149e5481e28bcdd265d152f3d
Base: 5ad21463c60416a2f79f6e5ce735147fe576a2cc (origin/main)
PR: https://github.com/gsemet/markdown-okf-schema-studio/pull/638 (draft)

Result: VERIFIED. Short pass on the posted description. No suite, gate, probe or CI dispatch was run.
Earlier passes are kept whole: `verifier/verify-pass1.md`, `verify-pass2-46d9340.md`,
`verify-pass3-1951810.md` (this file's previous content). `<work>` is the CR's `work/` folder.

## The move (a42cafa)

- `git rev-parse HEAD^{tree} 1951810^{tree}`: both `9813673b9fbb12d75a6c883fdb85a96827af29ef`.
- `git range-diff 361fdbf8..1951810 5ad21463..a42cafa9`: `1af533c9 = 96160dc6`, `1951810e = a42cafa9`.
- `git rev-parse origin/main HEAD~2`: both 5ad21463. `git status --short`: empty.
- `git diff --stat 5ad21463 a42cafa9`: five files (log.md, BLOCK-058, checkboxToggleRenderWait.test.ts,
  checkboxToggle.test.ts, stressPlan.ts), 65 insertions, 9 deletions; nothing under `src/`.

## Facts at the head

F1. PR run green (a42cafa). `gh run view 48013562274`: `pull_request`, attempt 1, `success`, head
a42cafa; `static`, `static-windows`, `security`, `viewer-graph`, `visual` 1-4, `report`, `checks`
success; `integration`, `stress`, `acceptance`, `perf` skipped. `gh pr checks 638`: no failure.

F2. `just preflight` on Windows (judged at 1951810; carried from 1951810: same tree).
`<work>/preflight-1951810-full.log` (first line `rm -rf out .artifacts`): `check: passed` (15 steps),
`ci-static: passed`, `security-scan: passed for commit 1951810e6a0f... (blocking findings 0,
failures 0)`, `ci-security: passed`, the Windows skip line, `exit 0`; no `FAILED` line.
The two other logs of that head are red: `preflight-1951810-run1.log` (`release-tests FAILED`, `unit
FAILED`; the cause, a tool time limit on a loaded machine, is the Driver's note, not proven here) and
`preflight-1951810.log` (`check: passed`, then only `install_gitleaks: gitleaks is missing`, exit 1).
`$CHANTIER handoff CR-564`: no long gate recorded by `chantier gate`; the pass is this manual log.

F3. Review box (a42cafa; carried from 63e54cb). `$CHANTIER log CR-564`: `r3 inspector approved at
92581f6c...`, `r3 approved at 92581f6c..., committed as 63e54cb7...`.
`git range-diff 63e54cb~2..63e54cb 5ad21463..a42cafa9`: both commits `=`.

## The description (a42cafa)

- Posted body = `<work>/pr-body.md`: `diff` of `gh pr view 638 --json body` gives one trailing blank
  line only (`96d95`).
- Renders: `gh api .../pulls/638 -H "Accept: application/vnd.github.html+json"`: the eight `##`
  sections, table, task list and Mermaid container; no `<img>`, no fold. Mermaid source carried from
  46d9340 (pass 1, claim 11: rendered and image opened): same diagram text.
- Matches the diff: `git diff 5ad21463 a42cafa9 -- test requirements`: the wait asks `webviewReady`
  and `shownRequestId === requestId`; new build test; BLOCK-058 loses the Known issue and gains one
  Method; log entry; one stressPlan comment.
- "All four render waits": `grep -n "waitForCheckboxRender("`: calls at 134 (30 s), 152, 179, 193.
- "Markers unchanged": the diff adds or removes no `@tests_req`; they stand at lines 91-92.
- "Checks the two page conditions, not the bounds": the new test's four assertions, read in the diff.
- "30 CI rounds", "heavy run ... 30 of 30" (judged at 46d9340, pass 2 P1; carried from 46d9340):
  `git diff --name-only 46d93401 a42cafa9 -- src package.json package-lock.json <step, harness,
  support, extensionApi, trusted-suite, realInput>` lists only `qa210Replays.ts` and `wideTableTab.ts`,
  which the `checkbox-toggle` plan does not run (pass 3, M2 and H2).
- The heavy run line is read with the Known gap below it: the integration jobs of that run are not
  proof for this head, and the body says they were not run again. `gh run list` on the branch: the
  only `workflow_dispatch` is 47952824844, at 46d9340.
- "The local gate ran on Windows only, real-window stages skipped": F2's skip line.
- Build test fails on the previous step; wait behaviour; timeout report: judged at 1951810 (pass 3,
  C1-C4), carried from 1951810: same tree.
- The two recorded failures, `e05f0b51`, autonomous decisions: judged at 46d9340 (pass 1 claims 8
  and 11, pass 2 D1), carried from 46d9340: historical runs and commit, text unchanged in substance.
- No `STALE` or `UNVERIFIED` mark, no role name as doer. Known gaps names the limits found here;
  `verifier/evidence/before-after.md` names no pair left uncaptured.
- The stale lines listed by pass 3 are all rewritten or removed.

## Background tasks

None started. No worktree created. Nothing edited or committed in the worktree.

VERIFIED
