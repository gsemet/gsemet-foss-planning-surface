# CR-728 verification: VERIFIED

Result: VERIFIED. Delta pass after a stack restack with a conflict; the CR's own added and removed lines did not change.
Head: 9f2810ef9dde101d3cbd64d84221cb98970eaab9
open: none
Note: no real VS Code (heavy) run exists at this head; see C9.

## Context

- PR 874 head 9f2810ef on base `chantier/batch-16/cr-709-...` at 191779a8; before: head 55bce022 (VERIFIED) on c83b8613. `git ls-remote` gives the same two heads; worktree clean; merge-base is 191779a8; 0 merge commits; `git diff --check` exit 0.
- `git range-diff c83b8613..55bce022 191779a8..9f2810ef`: commit 2 identical (`=`), commit 1 differs (`!`) only in context lines of `CHANGELOG.md`, `docs/preview-lifecycle.md` and `requirements/tiers/log.md`.
- `diff` of `git diff -U0` of both ranges, without the `index` and `@@` lines: exit 0. So the CR adds and removes the same lines on both bases, in the same files. Against the new base `CHANGELOG.md` is +1 -0 and `log.md` +9 -0: the resolution removed nothing from the base.
- What the base changed near the comment code (`git diff c83b8613 191779a8 -- src/session src/core/render`): wiki link searches kept (`links.ts`, `hostEvents.ts`), source lines of code and math directives (`mystBoxLines.ts`), line splitting of GitHub alerts. None adds a comment parse or render on the host; the worker and the host share the renderer files.
- CI cited, not rerun: run 52439799130 (`pull_request`), headSha 9f2810ef, completed, success, attempt 1. `gh pr checks 874`: every job that ran passes (static, static-unit, static-windows, static-windows-unit, security, embed, viewer-graph, visual 1 to 4, equality 1 to 4, report). `static-unit` log: "check: unit passed (414.0 s)", "ci-static: passed".
- Paths below are relative to this `work/` folder. Carried claims keep the detail of the pass where they were judged.

## C1

C1: VERIFIED at 9f2810ef by the unit jobs of run 52439799130, which run "the host thread stays free while a worker lists threads and plans a comment" (`test/session/commentHostThread.test.ts`) on the new base.

- Figures and the failure on the old code, carried from 95ea213: the CR's lines did not change (`verifier/evidence/c1-head.txt`: listing 18 of 240 ms blocked, creation 19 of 1097 ms; `c1-base.txt`: fail, 217 of 217 ms and 411 of 411 ms).

## C2

C2: VERIFIED at 9f2810ef: `static-unit` and `static-windows-unit` pass with the counting test of `test/session/commentWorkerHosts.test.ts`, on the new base.

- The mutation that shows the test counts the comment box, carried from 55bce02: test and code unchanged (`verifier/evidence/c2-delta-mutation.txt`: "6 !== 0", exit 1).

## C3

C3: VERIFIED at 9f2810ef: the "the worker and the host answer the same" cases run in both unit jobs, which pass on the new base with its renderer changes.

## C4

C4: VERIFIED, carried from 95ea213: the CR's code and tests of order and failure are unchanged; the unit jobs pass at 9f2810ef. Order on the shipped bundle: `verifier/evidence/probe-head-order.txt`.

## C5

C5: VERIFIED, carried from 95ea213: "a document changed while a comment is planned is planned again, on the new text" is unchanged and the unit jobs pass at 9f2810ef.

## C6

C6: VERIFIED, carried from 95ea213: the CR's renderer, worker and host matrix lines are unchanged; the unit jobs pass at 9f2810ef. Real flow: 11 comment jobs in the worker, 0 fallbacks (`verifier/evidence/probe-head-worker.txt`).

## C7

C7: VERIFIED at 9f2810ef: both unit jobs pass. The CR's changes to existing tests are the same lines as at 55bce02.

## C8

C8: VERIFIED, carried from 95ea213: the CR's product lines are unchanged. Not measured again on the new base.

- Longest block, 2 MB, 400 threads: listing 1956 ms before, 10 ms after; creation 3290 ms before, 16 ms after (`verifier/evidence/host-probe-head.txt`, `host-probe-base.txt`). Real VS Code window: `gates/verifier-campaign-*.txt`.

## C9

C9: VERIFIED. The pull request CI is green at 9f2810ef (run 52439799130), with `static` and `static-windows` (boundaries, file sizes, browser build, requirement ids).

- Real VS Code jobs (integration, acceptance, perf, stress): skipped on a pull request and not dispatched at 9f2810ef (`gh run list --commit 9f2810ef...` gives only run 52439799130). Carried from 55bce02 (heavy run 52431991511, success at attempt 2): the CR's lines are unchanged and the conflict was in documentation context only. That run did not include the base's new commits.
- No long gate in the project's rules; no local `just check` at this head (the pull request CI covers it).

## Other items of the specification

- Section 5 (requirement scenario, markers, log, `docs/preview-lifecycle.md`, CHANGELOG): carried from 95ea213, same added lines; `requirements-ids-check` passes in `static` at 9f2810ef.

## PR text

Not judged: the description was not given to this pass. `chantier log CR-728` (ship at 9f2810e) records that `pr-body.md` lines 40, 75, 76 and 77 still name 95ea213 and 55bce02, which are not in the head's history.
