# CR-692 verification

VERIFIED: C1 to C9 hold at the pushed head after the restack, base bc83dfdba2957f8e5a5b966ec0ae1362219e6d23.
Head: 51eae1e4a0979c42aeb2c3d19252c52a494723a0
open: none

## The move (delta pass from ae49ff1 on 83f57f8 to 51eae1e on bc83dfd)

At 51eae1e4a0979c42aeb2c3d19252c52a494723a0:

- `git range-diff 83f57f8f..ae49ff1c bc83dfdb..51eae1e4`: one commit against one, same message; only context lines differ, in CHANGELOG.md and requirements/tiers/log.md.
- `git diff -U0` of both ranges, without the `@@` and `index` lines: identical, 256 added and removed lines.
- `git diff ae49ff1c..51eae1e4 -- src/page requirements/tiers/swrs/editing test/page/runtimeBlankLinesContainers.test.ts test/page/runtimeHarness.ts`: 0 lines.

C1 to C7 are therefore carried. C8 and C9 are judged again. Files named below are under `verifier/`.

## Claims

C1 PASS, carried from ae49ff1: the code and the tests it runs are unchanged. The three counted tests, on a detached base (head's test file copied onto 83f57f8f) and at the head, with `node --test --test-reporter=spec --test-name-pattern "page scans|front matter lookups" out/test/page/runtimeBlankLinesContainers.test.js`:
- base, `evidence/counted-red-base-83f57f8.log`: pass 0, fail 3. Counts with 1 and 6 groups of runs: content render 38 and 203; edit mode turned on 14 and 69; front matter lookups 5 and 25.
- head, `evidence/counted-green-head-ae49ff1.log`: pass 3, fail 0. Same three cases: 5 and 5; 3 and 3; 2 and 2.
At 51eae1e4 the unit step passes in CI (`static-unit`, `evidence/ci-pr830-51eae1e4.txt`).

C2 PASS, carried from ae49ff1: same tests, unchanged. At both sizes `assertPlaced` checks the number of blocks, each block's parent, their order, and their lines through the delete requests.

C3 PASS, carried from ae49ff1: `src/page` is unchanged. `node count-scans.js <head root> <base root>` (my own count), `evidence/counts-base-83f57f8-head-ae49ff1.txt`. Page scans, as placement 5 / placement 50 / whole content render 5 / render 50:

| row | base | head |
| --- | --- | --- |
| top level | 1 / 1 / 5 / 5 | 1 / 1 / 5 / 5 |
| quote, admonition | 6 / 51 / 20 / 155 | 1 / 1 / 5 / 5 |
| list item, between two items, card | 11 / 101 / 35 / 305 | 1 / 1 / 5 / 5 |
| list inside an admonition | 16 / 151 / 50 / 455 | 1 / 1 / 5 / 5 |

C4 PASS, carried from ae49ff1: `src/page` is unchanged. blankRunHosts.ts calls only `tree.mappedChildren`, never `rt.blocks.mappedChildren`; the one read is `rt.blocks.readBlockTree()` in blankLines.ts, CR-685's read, no second one.

C5 PASS, carried from ae49ff1: `src/page` is unchanged. `refresh` returns (edit mode off, no run, `untouchedBy`) before the read. Counted: no run with edit mode on, 0 scans; 5 runs with edit mode off, 0 scans.

C6 PASS, carried from ae49ff1: the CR's added and removed lines are identical. The one removed test line is `import { test } from "node:test";`: no assertion changed. At 51eae1e4 the existing tests pass in CI (`static-unit`, `static-windows-unit`, `equality` 1 to 4, `visual` 1 to 4).

C7 PASS, carried from ae49ff1: the added test lines are identical; they read no clock and set no time limit.

C8 PASS, judged at 51eae1e4 (log.md moved). SwRS-MDOKFSTUDIO-EDIT-049 holds scenario S8 (lines 34 and 119); the three tests carry `@tests_req SwRS-MDOKFSTUDIO-EDIT-049#S8` (test file lines 593, 608, 619); the entry is under `## 2026-12-26` in requirements/tiers/log.md (line 13). CI job `static`: "requirements-lint passed 93.8 s" (`evidence/ci-pr830-51eae1e4.txt`).

C9 PASS, judged at 51eae1e4. `gh pr view 830`: headRefOid 51eae1e4, draft, base the CR-691 branch. `gh pr checks 830`: no check failed or pending; skipped, not counted as green: acceptance, integration, perf, stress, toc-loop, release-check, gallery, pages, release, tag-release (`evidence/ci-pr830-51eae1e4.txt`). The run checked out the merge of 51eae1e4 into 83f57f8f (the base at the push), an ancestor of the head, so the tested tree is the head's. `just check` before the first push: "before first push at ae49ff1: just check: pass" (`handoff CR-692`), log `gates/just-check-ae49.log`. No `just check` is recorded at 51eae1e4 before the restack push, and none is claimed: the proof at this head is the CI.

## The writer sees no difference

Carried from ae49ff1: the CR's patch is unchanged. Base against head, by the page's real flow in a real Chromium (`evidence/before-after.md`):

- Embedded Studio, `evidence/positions-base-83f57f8-vs-head-ae49ff1.txt`: 491 steps each, 30023 blank-line blocks on both. One step differs (89), by insert bars built lazily; without them the trees are equal. Line of each block identical.
- Built page, `evidence/positions-built-page-base-83f57f8-vs-head-ae49ff1.txt`: open blank-line editor detached by a whole content patch and put back 52 times, then 12 whole and 14 delta patches: 0 steps differ.

## Observed, not this change

Carried from ae49ff1. On both base and head alike, the page throws "Failed to execute 'removeChild' on 'Node' ... moved in a 'blur' event handler" when a content patch arrives while a blank-line editor is open in the built page probe. The probe sends the patch itself; I did not check whether a real host sends one in that state.

## Other points of the specification

At 51eae1e4: one commit, `perf: edit mode places blank-line blocks with fewer page reads` (type perf, no scope). One `perf:` line added under `## Unreleased` in CHANGELOG.md with counts and "CR-692 blank-run-scans", no time claimed; the base's entries are all kept.
