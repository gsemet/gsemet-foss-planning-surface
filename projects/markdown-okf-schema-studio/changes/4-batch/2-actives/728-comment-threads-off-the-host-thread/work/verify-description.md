# CR-728 description check: NOT VERIFIED

Result: NOT VERIFIED. One stated fact of the posted body is false.
Head: 55bce02297802d21a2e7e5b09c648d91ddd64a63
failed: D1 (Test plan, "Local gates": "55bce02 adds one test")

Posted text: PR 874 body and title, equal to `work/pr-body.md` (only a final newline differs). Paths are relative to `work/`.

## D1 failed: the last commit adds no test (judged at 55bce02)

As posted: "Local gates: `just check` at 95ea213 (55bce02 adds one test)".

- `git diff --stat 95ea2139..55bce022`: one file, `test/session/commentWorkerHosts.test.ts`, +19 -9.
- The `test(` declarations of that file are the same at both commits (`diff` of the two lists: no output). The diff adds no `test(` line.
- What it does: moves the comment box steps into `placeBox` and extends the existing test "with the worker no comment action parses or renders on the host thread". `verify.md` C2 and C3 say the same.

Fix: "(55bce02 adds one test)" -> "(55bce02 only extends one existing test)".

## D2 passed: rendering and look (55bce02)

- Sections follow `.github/PULL_REQUEST_TEMPLATE.md`; "Internal references" is last, before the Claude Code line.
- `node verifier/render-body-diagram.js <worktree> pr-body.md verifier/evidence/pr-body-diagram.png`: "block 1 of 1: rendered" (the repository's Mermaid in headless Chromium, not GitHub's renderer). Looked at once: the three participants, both flows and both notes show; no user name or home folder.
- The body carries no other image. A search of the body for a home path finds none.

## D3 passed: figures and facts against the proofs (55bce02)

- Node table: `coder/perf/host-probe-base-2.log` and `host-probe-after.log` medians 3179/1647, 3179/23, 4449/3059, 4449/31 ms; worker true, 0 fallbacks.
- 2164 of 2164 ms: `coder/c1-base-failure.log`. 31 of 438 ms: `coder/r1.md`.
- Save replica: `coder/perf/save-split-base.txt` blocks 6943, 3115, 6282; `save-split-after.txt` 825, 250, 259, `workerComments` 3, `fallbackComments` 0; first Save 6681 before, 8970 after. The polling-loop cause: `coder/r1.md`.
- Real window: `out/reports/perf-campaign/*-95ea2139/summary.md` in the worktree gives 3621.6 and 3726.5 ms, all launches noisy. Base 3469 and 4559 ms and "no median more than 5 % above": `verify.md` C8.
- `just check`: `just-check.log`: unit only FAILED, pass 9067, fail 1, skipped 94. "Alone 6 of 6": the Driver's note.
- CI: `gh pr checks 874`: every job that runs passes. `gh run view 52431991511`: headSha 55bce02, success, attempt 2.
- Review box: `chantier log CR-728`: "r3 inspector approved at 95ea2139", "r3 approved at 95ea213, committed as 55bce022".
- "Never released": `git tag --contains 5dc59291`: no tag.
- Four thread reads kept (`RECENT_READS = 4`), three attempts (`PLAN_ATTEMPTS = 3`).
- Existing tests: the diff's removed lines in them are imports, the placement input, the fixture option and the stub worker; no assertion removed.
- Decisions: the human one is `02-answers.md`; no `issue:` line in `01-intent.md`, so no `Fixes`. Known gap: `coder/r1.md` "Open". No `UNVERIFIED` claim in `verify.md`.

## Wording (does not decide the verdict)

Wording: Deliverables: "the longest host block went from 3115 to 6943 ms before to 250 to 825 ms after" -> "the longest host block was 3115 to 6943 ms before and 250 to 825 ms after"
Wording: Deliverables: "Measured on one shared, loaded machine (medians of 3)" -> "Measured before the last rebase, on one shared, loaded machine (medians of 3)"
Wording: Impacts: "In the web Studio, if the worker fails during a comment job, the action fails with its message, as a render does; it is not retried on the page's thread." -> "If the worker dies during a comment job, in VS Code or in the web Studio, the action fails with its message, as a render does, and that job is not retried on another thread. After three such deaths in a row, VS Code does the work on its shared extension thread."
