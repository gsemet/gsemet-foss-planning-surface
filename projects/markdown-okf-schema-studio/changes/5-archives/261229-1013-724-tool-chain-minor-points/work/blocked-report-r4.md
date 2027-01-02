# CR-724 blocked after round 4 (2026-12-28)

Nothing committed, pushed or opened: no PR, no CI run. The worktree is dirty (rounds 1 to 4), base 2567b41b,
14 commits behind origin/main (`requirements/tiers/log.md` will likely conflict).

## Left to do (inspector-r4.json), one small round

1. `plantUmlIncludes.ts:689`: a drawn sprite (`sprite $a [16x16/16] {`) is refused when the workspace is the home folder with restricted reads; main accepts it.
2. `plantUmlIncludes.ts:360`: `!include <C4/C4_Context>` followed by a block comment is refused (computed, or in restricted home); main accepts it.
3. Minor: DIAG-048 known limits omit some forms of `removed-bypasses.md`.

Both blockers are false refusals (condition 2), not bypasses. The review found nothing that main refuses and the new code accepts
(coder differential run: 1,017,120 cases, 0).

## Done

Update tool and catalogs (passed review from round 1), PlantUML cut back to option B, DIAG-048 `~/` row corrected with a log entry.
`plantUmlJarLines.ts` and `plantUmlJarReads.ts` deleted. Targeted tests 84/84 and quick checks pass (coder r4).

## Removed bypasses, for the follow-up change

53 reproductions, each with diagram text, expected and actual: `work/removed-bypasses.md` (all pass the final code and origin/main;
`work/scratch/bypasses.cjs` reruns them; round 3's code is in `work/scratch/r3/`).

## Newly refused by choice, for the CoS to confirm

`<img:~/x.png>`, `!theme x from ~/dir`, `!include ftp://h/$x`.

## Not run

C2, C5, C6 (JAR, real installs), C12 walk, C13 (`just check`, CI).
