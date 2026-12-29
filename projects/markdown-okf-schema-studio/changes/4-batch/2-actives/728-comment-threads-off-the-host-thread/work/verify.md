# CR-728 verification: NOT VERIFIED

Result: NOT VERIFIED. One gap: the session test C2 asks for skips one action of section 3. The behaviour is right.
Head: 95ea2139c0623d4e0190abb344b352065da80fe7
Failed: C2 (see "C2")
open: none else
Wording: 2 (see "PR text")

## Context

- PR 874 head 95ea2139, base and merge-base c83b8613. All claims below are judged at 95ea2139 unless said.
- CI cited, not rerun. `gh pr checks 874`: every job that runs on a PR passes. `gh run view 52416063619`: headSha 95ea2139, completed, success, 40 jobs succeed (integration, acceptance, perf, stress, visual, equality among them); only release-check, toc-loop, tag-release, release, pages are skipped.
- Named tests are read from the CI unit JUnit reports, Linux and Windows (8957 cases each; the one "failed" case is a `todo` test): `verifier/ci-named-tests.txt`.
- Paths below are relative to this `work/` folder. Base runs used a detached worktree of c83b8613, removed afterwards.

## C1

C1: VERIFIED. The host stays free with the worker, and the test fails on the old code.

- Head, `test/session/commentHostThread.test.ts` (`verifier/evidence/c1-head.txt`): pass. Listing with the worker blocked 18 of 240 ms, creation 19 of 1097 ms; in the host 1094 of 1094 and 1464 of 1464 ms.
- Base c83b8613 with the head's test and fixture (`verifier/evidence/c1-base.txt`): fail. "listing with the worker: the host was blocked 217 ms of 217 ms; creation ... 411 ms of 411 ms".
- The PR shows the failure (2164 of 2164 ms, the coder's log). Its "31 of 438 ms" for the head is only in the coder's note; my run gives the same order (18 of 240).

## C2

C2: FAILED (test coverage). No host parse was found, but the required session test does not do "placing the comment box".

- Section 3 lists "placing the comment box (`locatePassage` in `commentBoxes.ts`)". C2 asks a session test that does each action of section 3 and counts zero parses and renders on the host.
- `test/session/commentWorkerHosts.test.ts`: the counting test (line 294) walks only `CASES` (line 149), which has no comment box. The box test (line 265) compares answers and counts nothing.
- Proof that nothing catches it: compiled `locateComment` changed to `return runCommentJob(job, manager.host.files)` (always on the host), then `node --test --test-name-pattern="comment box asks|no comment action parses" out/test/session/commentWorkerHosts.test.js`: exit 0, 2 pass, 0 fail (`verifier/evidence/c2-mutation-locate-on-host.txt`). The output was restored.
- Behaviour at head is correct: on the shipped bundle, with 400 threads, three comment box locates made 0 parses and 0 renders on the host (`verifier/evidence/probe-head-worker.txt`).
- Fix: add `previewCommentBoxOpen`, an edit and `previewCommentBoxLocate` to the counting test.
- The marker repair exception is covered and passes in CI: "the marker repair on a save of a text just listed, with nothing to repair, parses nothing on the host".

## C3

C3: VERIFIED. `commentWorkerHosts.test.js`: the "the worker and the host answer the same" cases and the comment box case pass in CI on Linux and Windows. They compare results, posted messages, document and comments file for text, block, code, picture, diagram, LF, CRLF, front matter, include, `conf.py` extensions, untrusted workspace, invalid and overlapping threads.

## C4

C4: VERIFIED. All pass in CI, on both systems:

- Render aborted while a comment job waits: renderWorker "an aborted render stops the thread, and the comment job that waits runs on a new one"; endpointRenderer "an aborted render stops the worker and the comment job that waits runs on a new one; ...".
- Action before a waiting render, render before listing: "waiting work takes its turn: ..." in both renderer test files.
- Old listing dropped, preview closed with jobs waiting: commentWorkerHosts "a waiting listing of a text that is no longer the current one is dropped; ..." and "a preview closed with comment jobs waiting says nothing and writes nothing" (session logic, one scripted renderer).
- Worker dies during a plan: commentWorkerHosts "a Node worker that dies ..." and "a web worker that dies ...".
- Real flow, shipped bundle (`verifier/evidence/probe-head-order.txt`): done order "dropped listing, running render, action, waiting render, listing"; a render aborted with a comment job waiting gave RenderCanceledError, then the same comment answer as the host.
- Section 4, failed listing (same file): the page kept its 1 thread, nothing was posted, the failure was logged, and the next request listed again.

## C5

C5: VERIFIED. commentWorkerHosts "a document changed while a comment is planned is planned again, on the new text" passes in CI on both systems.

## C6

C6: VERIFIED. All pass in CI on both systems.

- VS Code, worker running: renderWorker "a comment job runs in the worker thread, with the answer of the host". Real flow: 11 comment jobs in the worker, 0 fallbacks; host blocked 18 to 52 ms for jobs of 1.6 to 6.4 s, against the whole time without the worker (`verifier/evidence/probe-head-worker.txt`, `probe-head-host.txt`, `probe-base-host.txt`; probe `verifier/probe.js`).
- Script missing or thread failing to start: renderWorker "with a thread that cannot start, ..." (the test runs both).
- After three deaths: renderWorker "a thread that dies during a comment job fails it; after three such deaths the host does the work".
- Web with its worker: endpointRenderer "a comment job runs in the worker with the files of the host, and answers as the host does".
- Web without a worker: the host side of the C3 cases (no renderer, in process).
- Two web instances, one worker: webWorker "comment jobs of two instances share the worker: ...".

## C7

C7: VERIFIED. The unit jobs pass in CI. `git diff --numstat --diff-filter=M c83b8613..95ea2139 -- test/` and its removed lines: only imports, the stub worker that now answers comment jobs, the placement input of `hiddenComments.test.ts` now built by the new function, and the fixture signature. `grep -c "^-.*assert"` on that diff: 0. The PR lists the adapted files; the other modified files only gain tests and their imports.

## C8

C8: VERIFIED, on a loaded machine: every campaign launch is marked noisy.

- Host profile and longest block, at head and base, coder's `host-probe.js`, 2 MB, 400 threads in the Markdown, medians of 3 (`verifier/evidence/host-probe-head.txt`, `host-probe-base.txt`, `profiles-head/`, `profiles-base/`). Listing block 1956 ms before, 10 ms after; creation 3290 ms before, 16 ms after. Head used the worker (6 jobs, 0 fallbacks).
- The PR's table matches the coder's logs (3179/23 and 4449/31 ms blocks).
- Save replica: carried from the coder's logs (`coder/perf/save-split-base.txt`, `save-split-after.txt`), measured before the rebase, not rerun. Blocks 6943, 3115, 6282 ms before; 825, 250, 259 after; worker used (3 jobs, 0 fallbacks). The PR says so.
- `just perf-campaign --document 2m --journey comment`, then `--journey thread`, each on base and head, one at a time, 3 launches each. Threads in the comments file. Medians in ms, base to head:

| Journey figure | base | head | change |
| --- | --- | --- | --- |
| Comment button to compose box | 49.4 | 45.3 | -8 % |
| Save to highlight | 3469.2 | 3621.6 | +4 % |
| Thread first action to reply shown | 4558.9 | 3726.5 | -18 % |
| Reply | 1005.3 | 1058.0 | +5 % |
| Resolve | 462.0 | 399.7 | -13 % |
| Reopen | 145.7 | 120.5 | -17 % |
| Delete | 2328.4 | 2121.1 | -9 % |

- Limits of these figures: load 34 to 100 %. Base launch medians of Save to highlight spread from 1747 to 4270 ms, so a small difference cannot be told from noise.
- Base comment run: launches 2m-1 and 2m-2 passed their scenario, then exited 1 on `EPERM` while removing a temporary folder. Their samples are in the medians. A first base attempt failed to bundle in the nested worktree and measured nothing.
- Raw console output: `gates/verifier-campaign-*.txt`.

## C9

C9: VERIFIED. CI is green at 95ea2139, the heavy run included (see "Context"), which covers boundaries, file sizes and the browser build. `comments.ts` has 746 lines. The local `just check` at 95ea213 is the driver's note, not rerun: 9067 pass, 1 fail (testFileLimit under load, untouched by the CR; alone 6/6).

## Other items of the specification

- Section 5: WORK-004 gains scenario S4, S1 and S3 unchanged; markers follow the moved code; `requirements/tiers/log.md`, `docs/preview-lifecycle.md` and the `perf:` CHANGELOG line are there. The CHANGELOG figures match the coder's medians.

## PR text

The claims of `pr-body.md` hold (the posted body differs by one trailing line). "Never released": `git tag --contains 5dc59291` prints nothing. "Review: approved, at 95ea213": the inspector's note in the chantier log. Two lines are out of date:

Wording: Test plan: "- [ ] CI green" -> "- [x] CI green at 95ea213, with the heavy run 52416063619"

Wording: Known gaps: "- **UNVERIFIED:** timings in a real VS Code window." -> "- Real VS Code window (`just perf-campaign --document 2m`, journeys comment and thread, threads in the comments file, loaded machine, every launch noisy): no median more than 5 % above the base; Save to highlight 3469 ms before and 3622 ms after, first thread action 4559 ms before and 3727 ms after."
