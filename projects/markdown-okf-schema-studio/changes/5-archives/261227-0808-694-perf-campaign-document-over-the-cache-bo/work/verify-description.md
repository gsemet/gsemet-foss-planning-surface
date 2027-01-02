# CR-694 description check, PR 839

Result: VERIFIED
Head: defc8a0122648b276c5ff67d6e55ed030b3d11f6
open: none
No test, build or campaign run in this pass. 1 wording note below.

All judged at defc8a0122648b276c5ff67d6e55ed030b3d11f6.

## Posted text

`gh pr view 839 --json body` against `work/scratch/pr-body.checked-1.md` (equal to `work/pr-body.md`, `diff` rc=0): one trailing blank line only. `headRefOid` = defc8a01...: the head has not moved past a proof. No image (`grep -c '!['`: 0), no `STALE`, no `UNVERIFIED` mark. Headings, tables and lists are well formed; no fold.

## Against the diff (`git diff origin/main...HEAD`)

- Every claimed change is there: `chunks` document, default run ending with `live` launches, `export` of `MAX_CACHED_CHUNKS` only in `src/`, `CONTRIBUTING.md`, `docs/how-we-test.md`, `justfile` comment, `CHANGELOG.md` "Test-only:" line. The other edits (`perfCampaignReport.ts`, `perfComplex.ts`) are comments; budget unchanged.
- The five changed assertions match the diff of `test/build/perfCampaign.test.ts`.
- `--profile` gap (not in `verify.md`, read here): `perfCampaign.ts` runs `measure(AFTER_KPIS...)` (line 324) before the profile loop (from line 338), under the default budget (line 124). True.

## Facts and proofs

- Figures: `gates/campaign-summary.md` (131.2 / 159, 264.2 / 440.8, 24 samples, machine, three noisy launches, `2m` KPIs noisy); `verify.md` C7 (839.3 / 861.1, 8 samples, 87315de). `git grep` at 87315de: bound 256.
- Times 05:35:33, 06:02:07, 06:06:27, total 30 min 54 s: `verify.md` C6. Load 13 to 90 %, one sample a minute: `gates/load.log`, `gates/` script `timed-run.sh`.
- "160 chunks": the specification's table.
- Human decision: matches `02-answers.md` "When the timed runs happen"; Driver's note "wait cleared".
- Checked boxes: tests (`verify.md` Commands run here), requirements and changelog (the diff), `just check` (note "before first push at defc8a0"), Review (log: "move 58042f7..defc8a0 (conflict) inspector approved at defc8a0..."), CI (`verify.md` C8).
- Gaps: no `**UNVERIFIED:**` claim, no `before-after.md`, no accepted failed claim; the idle-machine one is disclosed. No `issue:` ticket. "No visual change" carries its reason.

## Wording

Wording: Human decisions: "no other change of the same series running tests" -> "no other change prepared alongside this one running tests"
