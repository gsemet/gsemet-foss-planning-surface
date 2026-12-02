# Verify CR-532

Head: a11aef2597808375502d06e181f14a0cdcf75284

PR 564 (draft), head confirmed by `gh pr view 564 --json headRefOid` = a11aef2597808375502d06e181f14a0cdcf75284.
Method: a detached worktree of my own at the head (`verify-532`, `just dev` exit 0, `npm run compile` exit 0),
and a second detached worktree at the base 35b1e0dd3c4a136495cec6eb0935a23221d15df1 (`verify-532-base`, `just dev`,
compile) with the two new test files copied in; `git diff --stat -- src` there is empty. The CR's own worktree
was not used. Raw outputs: `work/verifier/evidence/`.

## 1. Chromium test: passes at the head 10 of 10, fails on the base (judged at a11aef25)

Command (head worktree, `git rev-parse HEAD` = a11aef25...): `STUDIO_REQUIRE_CHROMIUM=1 node scripts/node-test.mjs breakout out/test/page/readerScrollInChromium.test.js`, 10 times in a row.

Output of every run (exit 0): `ℹ tests 2 / ℹ pass 2 / ℹ fail 0 / ℹ skipped 0`, with
`✔ a key scroll made after a height change and before its settling pass is kept and reported` and
`✔ a clamp caused by a height change, with no reader input, is not reported and keeps the anchor`
(`evidence/head-reader-10-runs.txt`). Reader case and clamp case both pass 10 of 10. No skip, with
STUDIO_REQUIRE_CHROMIUM=1.

Base (35b1e0dd, src unchanged, new `test/page/chromiumPage.ts` and `readerScrollInChromium.test.ts` copied in), same command, 3 runs:
every run exit 1, `ℹ pass 1 / ℹ fail 1`; the clamp case passes, the reader case fails with
`AssertionError: the page rests at the browser's position 725, not 164; 0 report(s) after the change: settle-run@0 ... key@200+1pending ... scroll@725+1pending ... settle-run@725 scroll@164`
(`evidence/base-reader-3-runs.txt`). That is the bug: taken back to 164, no report, and the run did hit the window
(a pending pass when the key's scroll arrived). Fails 3 of 3 for the right reason.

## 2. Unit tests of the mark (judged at a11aef25)

Command: `node scripts/node-test.mjs unit out/test/page/runtimeScroll.test.js`: exit 0, `ℹ tests 59 / ℹ pass 59 / ℹ fail 0` (`evidence/unit-head.txt`).
Present and passing:
- `a wheel before the pass that settles a height change keeps the reader's scroll and reports it` (wheel, moved blocks, scroll, ResizeObserver -> scrollY kept 535, previewScroll posted)
- `a reader input that ended before the height change leaves the anchor to be re-applied` (the mark ends: wheel, `advanceTimers(1000)`, then change plus scroll; anchor re-applied, no report)
- `each input that scrolls the page marks the reader, and the keys used where they are pressed do not` (includes a key on a button, space on a summary, a text field, a select, a contenteditable)
- `a key on a summary then a height change and a clamp is the layout's: the anchor stays`
- `a wheel while a block editor is open: the edited element follows the reader's scroll`
- `a pending layout-induced scroll does not replace the reading anchor`: pass
- `a viewport resize fired before the scroll it accompanies does not pull the page back`: pass; its marker is now `// @tests_req SwRS-MDOKFSTUDIO-LIFE-119#S4` (`grep -n -B1` at l. 872); the other `LIFE-119#S8` marker remains only in `test/page/lifeReq.requirements.test.ts:43`, as the spec says
- `P-08: layout triggers within one frame measure the page once`: pass

Base: same test file copied onto base, `ℹ pass 56 / ℹ fail 3`; failing: the wheel test, the block-editor wheel test, the each-input test (the ones that assert a kept scroll) (`evidence/unit-base.txt`). `runtimeScroll.test.ts` is 1351 lines (under 1500).

## 3. Requirements and docs (judged at a11aef25)

- `just requirements-lint`: exit 0, `1231 requirements, 0 errors, 26 warnings`, `main paths: 96 StRS checked, 625 SwRS citations, all valid`, `use case diagrams: 94 StRS checked, all parse` (`evidence/requirements-lint.txt`). The 26 warnings are not new errors; I did not compare them with the base.
- LIFE-119 S4: `git diff 35b1e0dd a11aef25 -- requirements/` shows the one row split into two (no input within 400 ms: anchor survives, not reported; reader input within 400 ms: kept, anchor, reported, one move by the height), plus four Known issues, Method and Criteria lines.
- LIFE-108 S1: a GIVEN/WHEN/THEN row added, and `test/page/readerScrollInChromium.test.ts` in `tested_in_files`.
- Markers: `@tests_req SwRS-MDOKFSTUDIO-LIFE-119#S4` and `LIFE-108#S1` at `readerScrollInChromium.test.ts` l. 192-193 and `LIFE-119#S4` l. 253; `@implements_req SwRS-MDOKFSTUDIO-LIFE-119` in `src/page/features/scrollCore.ts` l. 416 (the input mark and the pass branch).
- `requirements/tiers/log.md`: entry "A reader's scroll just after a height change is kept and reported (CR-532)" added under the dated heading `## 2026-12-01`, with a "Changed after the first CI run (2026-12-02)" line.
- `docs/scroll-anchoring.md`: a sentence added at R6 ("the one exception is a scroll the reader made ... R4 wins over R6 ... the content moves once by the height that changed above it").
- `CHANGELOG.md`: line "... (CR-532 scroll-after-layout, PR #564)".
- LAYOUT-023 is untouched (not in the diff).

## 4. Step 2 and step 3 evidence (judged at a11aef25)

- `evidence/step2-rule-choice.md` exists. It states rule (a) kept, and its table matches the raw `step2-rule-measure.txt`: instant hold: base rest 164 shift 524.6 reports [200]; (a) rest 725 shift 36.4 reports [200,725]; (b) rest 689 shift 0.4 reports [200]. Smooth, pass during the animation: base 590-594 shift 95-99; (a) 725 shift 36.4, not cut; (b) 689 shift 0.4, not cut. Smooth durations 142-159 ms in `step2-smooth-duration.txt` back `READER_INPUT_MARK_MS = 400` (`scrollCore.ts:30`).
- Note for the owner: the measured numbers favour (b) (0.4 px against 36 px, no cut key scroll). The file says so itself and chooses (a) on the unmeasured wheel case and the spec's "keep (a)" tie-break, calling it a judgment the maintainer may reverse. The evidence supports (a) as stated (a judgment, flagged), not (a) as the measured winner. Not counted as a failure.
- `evidence/inbox-item-page-own-scrolls.md` and `step3-page-own-scrolls.txt` (+ `.cjs`) exist. The txt header names the earlier head 5f2f3bb8; I re-ran the script at a11aef25 (`node --import ./scripts/register-myst-patches.mjs step3-page-own-scrolls.cjs`, exit 0): same result, find bar Enter in the frame of the height change rests at 164, log `layout@200+1p ... key Enter@200+1p ... scroll@4834+1p pass@4834(402ms) scroll@164` (`evidence/page-own-scrolls-at-head.txt`). The inbox item's claim holds at the head.

## 5. CI at the head from the forge (judged at a11aef25)

`gh run view 46773564622 --json headSha,conclusion` = headSha a11aef2597808375502d06e181f14a0cdcf75284, conclusion success.
`gh pr checks 564`: `visual pass 7m16s`, `visual-2 pass 8m37s`, `static pass`, `static-windows pass`, `viewer-graph pass`, `report pass`, `checks pass`; the real-VS-Code jobs (acceptance, integration, stress ...) skipping, as the spec allows (no real-window behaviour asserted). The visual jobs run the Chromium test with STUDIO_REQUIRE_CHROMIUM=1 per the brief; I did not read the job log for that line (only the green status), so that detail is carried from the brief, not proved here.

## Not run / notes

- Long gate: the Coder's `work/scratch/preflight-a11aef2.log` ends `ci-static: passed`, `preflight: visual, ... skipped on Windows`, `.done` = `exit 0`; its first line is `rm -rf out .artifacts`, not a SHA, so it is cited only as a note. The static stage at that head is proved by CI (`static`, `static-windows` pass on a11aef2). I did not re-run `just preflight`.
- No manual run in a real VS Code window (the spec makes it optional); the PR body says it was not tried.
- PR description: Summary, Deliverables, Changes, Impacts ("No visual change" with the reason), Known gaps match what I found; its Test plan boxes are unchecked (draft).

VERIFIED
