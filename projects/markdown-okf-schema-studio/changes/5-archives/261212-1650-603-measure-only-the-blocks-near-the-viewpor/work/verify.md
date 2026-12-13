# Verify CR-603 "Measure only the blocks near the viewport"

Head: 67cd743464509f8cd319e71ee4197bb5c13e0036

PR: https://github.com/gsemet/markdown-okf-schema-studio/pull/696 (draft, base main, head 5951d7ea, `gh pr view 696 --json headRefOid`). Base origin/main = merge-base = 5dd56f09 (`git fetch; git rev-parse origin/main; git merge-base HEAD origin/main`). Worktree clean (`git status --short`: 0 lines) before and after my runs.

## Claims

### E1 unit tests: pass at head, the cost tests fail on base (judged at 5951d7e)
- Command (head): `npx tsc -p .` then `node scripts/node-test.mjs unit out/test/page/runtimeBlockLayout.test.js out/test/page/runtimeScroll.test.js out/test/page/scrollSelection.test.js out/test/page/runtimeLineMarker.test.js out/test/page/lifeReq.requirements.test.js` -> `tests 102, pass 102, fail 0`.
- `runtimeBlockLayout.test.js` alone at head: 11 of 11 pass (`evidence/e1-head-5951d7e.log`).
- Base: detached worktree of origin/main (5dd56f0), with only `test/page/runtimeBlockLayout.test.ts`, `test/page/runtimeHarness.ts` and `scripts/page-bundle.mjs` copied from the head, `tsc -p .`, same test: `pass 5, fail 6` (`evidence/e1-base-5dd56f0.log`). The failing on base: "a measure reads the blocks near the viewport, and as many on a page ten times longer" (read count, doubling), "the blocks far from the viewport are not read by the boot, a scroll or a resize", "the settling pass reads the measured blocks only", "a layout change does not read the list of the blocks again, a content change does" (list rebuild), "the blocks of a closed disclosure are skipped as one run..." (closed run), "the blocks of a folded section, each hidden on its own..." . The 5 that pass on base (line at the reading line, source scroll and pin, far fragment, pending anchor, height change below the zone) are the behaviour-equivalence tests: they hold on both, which is what "same positions" asks. The base worktree is removed.
- Spec E1 items checked present: doubled block count (test 1), stabilizeLayout bound (test 3), list rebuild (test 4), far sourceScroll/pin/navigate (tests 6, 7), line marker on a far line (`runtimeBlockLayout.test.ts:194`), S4 pending scroll with and without reader input (test 10), hidden-block line (tests 9, 11).

### E2 and E3 Chromium tests: pass at head (judged at 5951d7e)
- Command: `npm run bundle`, `npm run bundle:web-host`, then `STUDIO_REQUIRE_CHROMIUM=1 node scripts/node-test.mjs breakout out/test/page/longPageInChromium.test.js out/test/host-web/longPageInChromium.test.js out/test/page/readerScrollInChromium.test.js out/test/host-web/studioInChromium.test.js out/test/page/frameReadsInChromium.test.js` -> `tests 17, pass 17, fail 0, skipped 0` (`evidence/e2e3-head-5951d7e.log`).
- Mapped blocks read at opening do not grow when the block count doubles: page `mapped blocks 2732 and 5332; read at opening 22 and 22`; web host (`createStudio`) `mapped blocks 2602 and 5202; read at opening 30 and 31`. The counter excludes headings (sticky band, declared in the Known gaps).
- Both new files are in `package.json` `test:breakout` (`out/test/page/longPageInChromium.test.js`, `out/test/host-web/longPageInChromium.test.js`, `git diff origin/main...HEAD -- package.json`) and in `test/build/test_workflows.py` (same diff).
- Reader keys and scroll-bar jumps, `sourceScroll`, far fragment link, late image above: the page-test names in the log pass; the web host runs them through `createStudio` in a fixed-height container.

### Requirements, docs (judged at 5951d7e)
- `just requirements-update` -> `0 indexes updated`, `0 requirement OKF projections updated`, `git status --short` empty afterwards (no diff). `just requirements-lint` ran (only existing W2 cross-link warnings of other requirements); `just check-markers` passes; `just check-limits` passes (scrollCore.ts 625 lines, blockLayout.ts 482).
- LIFE-119 has scenario S9 "A long page measures the blocks near the viewport" and S8 retitled "The page anchors only on its own visible mapped blocks", its method and criteria no longer name `parseMappings` (`grep parseMappings` leaves only the historical performance study and the log's reason line). Markers: `@implements_req SwRS-MDOKFSTUDIO-LIFE-119` at `blockLayout.ts:98,325`, REVIEW-257 at 453; `@tests_req ...LIFE-119#S9` in the three new test files.
- `docs/scroll-anchoring.md` R3 says the map is built from the measured zone; glossary has **Measured zone** naming `createBlockLayout` and `ZONE_MARGIN_VIEWPORTS`; `requirements/tiers/log.md` has a dated 2026-12-12 CR-603 entry.
- CHANGELOG: one performance line under Unreleased. It still holds the placeholders `<PR-LINK-TO-FILL>` and `<FIGURES-TO-FILL: ...>`: known, wait for E5, flagged, not failed.

### PR description as posted (judged at 5951d7e)
- The posted body equals `work/pr-body.md` (diff: one trailing newline). It renders (sections, table, mermaid, no image).
- Deliverables, Changes, Impacts, Known gaps hold against the diff: `blockLayout.ts` new, `scrollCore.ts` no `parseMappings` (grep), `shownContent.ts` observer extended with mapping attributes, `buildConstants.ts` / `page-bundle.mjs` zone constant, requirements/docs/glossary. Table claim "22 at 2732 and at 5332 blocks, in Chromium" matches my run (22 and 22). "Chromium page and web host tests (17 of 17) pass": matches (17 of 17 with the 3 other files).
- `Local gates`: `just check` pass at 5951d7e: Driver's note `before first push at 5951d7e: just check: pass` and `work/scratch/just-check-rebased.log` (first line `check: format passed (0.4 s)`, last `check: passed`, steps incl. unit, check-boundaries, check-markers, security all passed). The log carries no SHA of its own; the note names 5951d7e.
- Gaps disclosed: E5 (`perf-campaign` timings) and the real VS Code groups are marked UNVERIFIED in Known gaps.
- Review box unchecked; `chantier log` shows only `r1 approved at cef236c, committed as 5515143`, then the rebase to 5951d7e: nothing claims an approved pass at the head. Issue line: none needed (no `issue:`).

### CI (judged at 5951d7e)
- `gh pr checks 696`: checks, embed, report, security, static, static-windows, viewer-graph, visual, visual-2, visual-3, visual-4, visual-scope all `pass`; acceptance, gallery, integration, pages, perf, release, release-check, stress, tag-release, toc-loop `skipping` (heavy, not run on a PR).
- E4, heavy dispatch run 48994634291 at head 5951d7ea (workflow_dispatch): static, static-windows, security, visual 1-4, viewer-graph, embed, perf, integration (1) (2) (3), stress (1) (2), acceptance (trust-security), report, checks all `success`; release-check, toc-loop, tag-release, release, pages skipped; `gallery` still `in_progress`, the run `in_progress`. I did not wait. State: green so far, not complete.

### E5 figures: UNVERIFIED
`just perf-campaign` before and after was not run (per the brief). No median, p95 or threshold claim is checked. The PR body and the CHANGELOG line carry no figures yet.

## Wording
Wording: Test plan: "- [ ] New or changed tests (they fail on the previous code): `runtimeBlockLayout.test.ts`, the Chromium tests `longPageInChromium.test.ts` (page and web host)" -> "- [x] New or changed tests (they fail on the previous code): ..." (proof above: E1 base 6 fail, head 11 pass)
Wording: Test plan: "- [ ] Requirements: SwRS-MDOKFSTUDIO-LIFE-119 updated, markers in code and tests, `just requirements-update`" -> "- [x] Requirements: ..." (proof above)
Wording: Test plan: "- [ ] Changelog: one performance line under `## Unreleased` in `CHANGELOG.md`" -> leave unchecked until the placeholders are filled
Wording: Test plan: "- [ ] Local gates: `just check` pass; `just requirements-update` leaves no diff; Chromium page and web host tests (17 of 17) pass" -> "- [x] Local gates: ..." (proof above)
Wording: Known gaps: "the run of the real VS Code groups of scroll sync" -> "the run of the real VS Code groups of scroll sync (heavy run 48994634291: integration, acceptance, stress and perf passed at 5951d7e; only its link is missing here)" and add the run link (the specification asks for it in the body)
Wording: Known gaps: "A height change outside the measured zone is seen by a pending scroll only through the content height, as before this change in effect;" -> "A height change outside the measured zone is seen by a pending scroll only through the content height (before, every block was read);" (clearer)

## Not mine / carried
- Long gate: none run by me (`handoff`: no gate in chantier.yaml; the Driver's ship note says no long gate passed at 5951d7e). Not a check of mine.
- `just preflight`: not run (CI and the Driver's gate, per the rules).

Background tasks started: none. Detached base worktree created and removed (`git worktree list` no longer shows it); evidence logs redacted of the home path.

## Second pass at 67cd743 (full SHA above)

Claims above keep their SHA 5951d7e (judged there); E1, E2/E3 and the code claims are `carried from 5951d7e: the only commit since touches CHANGELOG.md`.

### Delta is CHANGELOG.md only (judged at 67cd743)
- `git diff 5951d7e 67cd743 --stat` -> ` CHANGELOG.md | 3 +--` (1 insertion, 2 deletions). The diff replaces `PR <PR-LINK-TO-FILL>; <FIGURES-TO-FILL: ...>` by `PR #696`. `grep TO-FILL CHANGELOG.md` -> no match. The worktree is clean (`git status --short`: 0 lines); `git rev-parse HEAD` = 67cd743464509f8cd319e71ee4197bb5c13e0036. The changelog claim of the first pass (placeholders left) is now closed; the line gives no figure, which matches the Known gaps (E5 not run).

### CI at 67cd743 (judged at 67cd743)
- `gh pr checks 696`: checks, embed, report, security, static, static-windows, viewer-graph, visual, visual-2, visual-3, visual-4, visual-scope all `pass` (run 48996741931); acceptance, gallery, integration, pages, perf, release, release-check, stress, tag-release, toc-loop `skipping` (heavy jobs, not run on a PR). Driver's note: `CI: gh pr checks 696 at 67cd743: all non-skipped jobs pass`.
- Heavy run 48994634291 (`gh run view`): headSha 5951d7ea5392762f242c80c2fd603890334745ea, status completed, conclusion success; every job success (integration 1-3, stress 1-2, acceptance, perf, visual, static...), only release-check, toc-loop, tag-release, release, pages skipped, gallery success. This closes the first pass's "in progress".

### PR description as posted at 67cd743 (`gh pr view 696 --json body`, draft, head 67cd743)
- Renders (sections, table, mermaid, no image). Deliverables, Changes, Impacts match the diff as judged in the first pass (the second commit adds nothing but the changelog line).
- Test plan boxes: new tests "6 of 11 unit tests fail on the previous code", carried to 67cd743: E1 base `pass 5, fail 6` of 11 (above) holds. Requirements box: holds (first pass). Changelog box: holds, the line under Unreleased, no placeholder, ends `PR #696`. Local gates at 5951d7e: `just check` pass (Driver note `before first push at 5951d7e: just check: pass`), requirements-update no diff, Chromium 17 of 17: holds (first pass). CI green at 67cd743: holds (above). Heavy run green at 5951d7e: holds (above).
- Known gaps: UNVERIFIED perf-campaign timings stated and the changelog gives no figure (matches the CHANGELOG diff); heavy run link given and "the head of this PR differs only by the changelog line" holds (stat above). The other gaps are the first pass's, unchanged.
- Review box (checked): `chantier log`: `r1 approved at cef236c, committed as 5515143`; `r2 inspector approved at 5951d7e (CHANGELOG-only diff)`; `r2 approved at 5951d7e, committed as 67cd743`. The note names 5951d7e and 67cd743 (`committed as`), so the box has a Driver's approved-pass note at the SHAs it names. The round 1 approval at cef236c has no `carried` note to 5951d7e (rebase), see Wording.
- Internal references only in their section; no `issue:` (none needed); no image; draft.

Wording: Test plan: "- [x] Review: approved at 5951d7e and, for the changelog line, at 67cd743" -> "- [x] Review: approved (round 1 at cef236c, rebased onto main as 5951d7e; round 2, the changelog line, approved at 5951d7e and committed as 67cd743)"

Background tasks started: none. No Chromium run (carried).

VERIFIED

