# CR-728 verification: VERIFIED

Result: VERIFIED. Delta pass. The gap of the last pass (C2, comment box not counted) is closed.
Head: 55bce02297802d21a2e7e5b09c648d91ddd64a63
open: none

## Context

- PR 874 head 55bce022, base and merge-base c83b8613 (unchanged). Previous pass: head 95ea2139, NOT VERIFIED on C2 only.
- Delta `git diff 95ea213..55bce02`: one file, `test/session/commentWorkerHosts.test.ts` (+19 -9), a file this CR adds. No product code changed.
- CI cited, not rerun. `gh pr checks 874` at 55bce02: every job that runs on a PR passes. `gh run view 52431991511`: headSha 55bce02, success at attempt 2, 40 jobs succeed (integration, acceptance, perf, stress, visual, equality among them), 5 skipped (release-check, toc-loop, tag-release, release, pages).
- Attempt 1 of that run failed in `acceptance (toolbar-navigation)`: "preview-010-s1-toolbar: Timed out waiting for the rendered Studio webview" (`scratch/toolbar-attempt1.log`); `report` and `checks` failed after it. The same head passed on the rerun. The delta cannot cause it: it is one unit test file.
- Paths below are relative to this `work/` folder. Claims carried keep the detail written at 95ea2139.

## C1

C1: VERIFIED, carried from 95ea213: neither the product code nor `commentHostThread.test.ts` changed.

- Head, `test/session/commentHostThread.test.ts` (`verifier/evidence/c1-head.txt`): pass. Listing with the worker blocked 18 of 240 ms, creation 19 of 1097 ms; in the host 1094 of 1094 and 1464 of 1464 ms.
- Base c83b8613 with the head's test and fixture (`verifier/evidence/c1-base.txt`): fail, "the host was blocked 217 ms of 217 ms; creation ... 411 ms of 411 ms".

## C2

C2: VERIFIED at 55bce02. The counting test now places the comment box, and it fails if that runs on the host.

- The test "with the worker no comment action parses or renders on the host thread" now opens a box, edits the document, asks where the passage is, and asserts zero parses and renders. With the `CASES` it already walked, every action of section 3 is counted.
- Targeted run (`verifier/evidence/c2-delta-head.txt`): `node --import ./scripts/register-myst-patches.mjs --test --test-name-pattern="comment box asks|no comment action parses|marker repair on a save" out/test/session/commentWorkerHosts.test.js`: 3 pass, 0 fail, exit 0.
- Same command with compiled `locateComment` forced onto the host (`verifier/evidence/c2-delta-mutation.txt`): the counting test fails, "placing the comment box: 6 !== 0", exit 1. At 95ea213 this mutation passed every test. The compiled file was restored (`cmp` equal, worktree clean).
- The marker repair exception is in the same run and passes.
- Behaviour, carried from 95ea213 (no product change): on the shipped bundle, 400 threads, three comment box locates made 0 parses and 0 renders on the host (`verifier/evidence/probe-head-worker.txt`).

## C3

C3: VERIFIED at 55bce02. The delta only moves the comment box steps into `placeBox`; its two assertions (no conflict, same answer from worker and host) are unchanged, and it passes in the targeted run above. CI `static-unit` and `static-windows-unit` pass at this head, with the "the worker and the host answer the same" cases.

## C4

C4: VERIFIED, carried from 95ea213: these tests and the code are unchanged; the CI unit jobs pass at 55bce02 on Linux and Windows. Order on the shipped bundle and a failed listing: `verifier/evidence/probe-head-order.txt`.

## C5

C5: VERIFIED, carried from 95ea213: "a document changed while a comment is planned is planned again, on the new text" is unchanged and the CI unit jobs pass at 55bce02.

## C6

C6: VERIFIED, carried from 95ea213: the delta touches no renderer, worker or test of the host matrix. Real flow: 11 comment jobs in the worker, 0 fallbacks (`verifier/evidence/probe-head-worker.txt`).

## C7

C7: VERIFIED, carried from 95ea213: the delta changes only a test file this CR adds (`git diff --name-status c83b861..HEAD` gives `A`), so no pre-existing test changed since. The CI unit jobs pass at 55bce02.

## C8

C8: VERIFIED, carried from 95ea213: no product code changed, so the figures hold. The perf campaign was not rerun. Every launch of it ran on a loaded machine and is marked noisy.

- Host profile and longest block, 2 MB, 400 threads: listing 1956 ms before, 10 ms after; creation 3290 ms before, 16 ms after (`verifier/evidence/host-probe-head.txt`, `host-probe-base.txt`).
- Real VS Code window (`just perf-campaign --document 2m`, journeys comment and thread): no median more than 5 % above the base; Save to highlight 3469 to 3622 ms, first thread action 4559 to 3727 ms (`gates/verifier-campaign-*.txt`).
- Save replica: from the coder's logs, measured before the rebase.

## C9

C9: VERIFIED at 55bce02. PR checks and the heavy run 52431991511 are green at this head (see "Context"), which covers boundaries, file sizes and the browser build. The local `just check` at 95ea213 is the driver's note: every step passed but unit (9067 pass, 1 fail, testFileLimit under load, untouched by the CR; alone 6/6).

## Other items of the specification

- Section 5 (requirement scenario S4, markers, log, `docs/preview-lifecycle.md`, CHANGELOG): carried from 95ea213, files unchanged.

## PR text

Not judged in this pass: the description was not given to it. The two `Wording` lines of the pass at 95ea213 (Test plan "CI green", Known gaps "timings in a real VS Code window") were not checked again against the posted text.
