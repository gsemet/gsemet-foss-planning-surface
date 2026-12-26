# CR-692 verification

VERIFIED: C1 to C9 hold at the pushed head, base 83f57f8fe298db765050e7d49d326e81dbb22570.
Head: ae49ff1ce9419deb9342c338cce8dfaf773abbeb
open: none

## Claims

All judged at ae49ff1ce9419deb9342c338cce8dfaf773abbeb. Files named below are under `verifier/`.

C1 PASS. The three new counted tests of `test/page/runtimeBlankLinesContainers.test.ts`, run on a detached base (head's test file copied onto 83f57f8f) and at the head:
`node --test --test-reporter=spec --test-name-pattern "page scans|front matter lookups" out/test/page/runtimeBlankLinesContainers.test.js`
- base, `evidence/counted-red-base-83f57f8.log`: pass 0, fail 3. Counts with 1 and 6 groups of runs: content render 38 and 203; edit mode turned on 14 and 69; front matter lookups 5 and 25.
- head, `evidence/counted-green-head-ae49ff1.log`: pass 3, fail 0. Same three cases: 5 and 5; 3 and 3; 2 and 2.

C2 PASS. Same head run (pass 3): at both sizes `assertPlaced` checks the number of blocks, each block's parent, their order, and their lines through the delete requests.

C3 PASS. `node count-scans.js <head root> <base root>` (my own count, containers of the blocks checked), `evidence/counts-base-83f57f8-head-ae49ff1.txt`. Page scans, as placement 5 / placement 50 / whole content render 5 / render 50:

| row | base | head |
| --- | --- | --- |
| top level | 1 / 1 / 5 / 5 | 1 / 1 / 5 / 5 |
| quote, admonition | 6 / 51 / 20 / 155 | 1 / 1 / 5 / 5 |
| list item, between two items, card | 11 / 101 / 35 / 305 | 1 / 1 / 5 / 5 |
| list inside an admonition | 16 / 151 / 50 / 455 | 1 / 1 / 5 / 5 |

C4 PASS. `grep -n "mappedChildren\|readBlockTree" src/page/features/blankRunHosts.ts src/page/features/blankLines.ts`: blankRunHosts.ts calls only `tree.mappedChildren` (lines 159, 193, 246), never `rt.blocks.mappedChildren`; the one read is `rt.blocks.readBlockTree()` (blankLines.ts 269). `git diff --stat 83f57f8f..HEAD` lists no `mappedBlocks.ts`: it is CR-685's read, no second one. By code, its top-level list and its children per block select and order as `topLevelMappedBlocks` and `mappedChildren` did.

C5 PASS. blankLines.ts returns at lines 251-264 (edit mode off, no run, `untouchedBy`), before the read at line 269. Counted at base and head (same C3 file): no run with edit mode on, 0 scans; 5 runs with edit mode off, 0 scans.

C6 PASS. `git diff 83f57f8f..HEAD -- test | grep -E "^-[^-]"` prints one line, `-import { test } from "node:test";`: no assertion changed. The existing page tests pass: unit step of the gate (C9) and `static-unit` of the pull request.

C7 PASS. `git diff 83f57f8f..HEAD -- test | grep -E "^\+.*(Date\.|performance|timeout|setTimeout|now\()"` prints nothing: the added tests read no clock and set no time limit.

C8 PASS. SwRS-MDOKFSTUDIO-EDIT-049 holds scenario S8 and names the test file; the three tests carry `@tests_req SwRS-MDOKFSTUDIO-EDIT-049#S8`. The commands of `just requirements-lint`, run one by one: exit 0, "0 files would change", "main paths: 108 StRS checked, 743 SwRS citations, all valid" (`evidence/requirements-lint-ae49ff1.log`; its warnings are on files this change does not touch).

C9 PASS. Gate log `gates/just-check-ae49.log`, first line `ae49ff1ce9419deb9342c338cce8dfaf773abbeb`, ends "unit passed", "contracts passed", "security passed", "check: passed"; `handoff CR-692` notes "before first push at ae49ff1: just check: pass". `gh pr view 830`: headRefOid ae49ff1c, draft, every check of the list SUCCESS or SKIPPED (release-check, toc-loop, integration, acceptance, stress, perf, gallery, tag-release, release, pages), none failed or pending.

## The writer sees no difference

Base against head, by the page's real flow in a real Chromium (`evidence/before-after.md` says how to reproduce):

- Embedded Studio, `evidence/positions-base-83f57f8-vs-head-ae49ff1.txt`: 491 steps each (render, edit mode off and on, patches, sections and dropdowns folded and opened, open editor, 150 random documents), 30023 blank-line blocks on both. One step differs (89), by insert bars built lazily; without them the trees are equal. Line of each block identical.
- Built page, `evidence/positions-built-page-base-83f57f8-vs-head-ae49ff1.txt`: open blank-line editor detached by a whole content patch and put back 52 times, in every container kind of the document, then 12 whole and 14 delta patches: 0 steps differ, including which blocks show nothing.

## Observed, not this change

On both base and head alike, the page throws "Failed to execute 'removeChild' on 'Node' ... moved in a 'blur' event handler" when a content patch arrives while a blank-line editor is open in the built page probe: 101 of 153 blocks, and the old content stays. The probe sends the patch itself; I did not check whether a real host sends one in that state.

## Other points of the specification

One commit, `ae49ff1c perf: edit mode places blank-line blocks with fewer page reads` (type perf, no scope). One `perf:` line added to CHANGELOG.md with counts and "CR-692 blank-run-scans", no time claimed. The front matter section is looked for at most once per placement (blankLines.ts 272-273).
