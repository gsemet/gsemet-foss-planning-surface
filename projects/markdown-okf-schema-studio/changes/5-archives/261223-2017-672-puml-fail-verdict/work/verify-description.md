# Verify CR-672, description pass 2 (failed items only)

Result: VERIFIED
Head: 2a1908b932e71ab2cf935a71f64a112927e614f7
open: none
Judged: the body posted on PR 788, saved in `verifier/posted-body.md`, equal to `pr-body.md` (`diff` prints "same").

## 1. The posted body changes only the failed items

Judged at 2a1908b932e71ab2cf935a71f64a112927e614f7. `gh pr view 788 --json title,body,headRefOid,isDraft`: head is this SHA, title unchanged.
`diff scratch/pr-body.checked-1.md pr-body.md`: the added section "Autonomous decisions", one sentence of "Known gaps", two Test plan lines; nothing else.
The new section is a heading and four bullets, well formed; no image, home path, username or CR number in it.

## 2. Decisions (failed last pass): met

Judged at 2a1908b932e71ab2cf935a71f64a112927e614f7. Four bullets under "Autonomous decisions", each with its record:

- "Among them": `coder/r2.md` item 2 (after the round 1 review, `inspector-r1.json`); more forms in the state error: `verify.md` claim 1, extra 10 of 10;
- "1421 cases, one source each": `coder/r2.md` item 1; identical sources (1287 distinct texts): `verify.md` claim 3;
- code comment left: `02-answers.md`, Chief of Staff's own decision. `plantumlDiagram.ts` line 161 reads "SwRS DIAG-032". Former number:
  `git grep -l "A failed diagram counts as drawn" 56795d35 -- requirements` (the commit that added the comment) finds only DIAG-032;
  at the head that known issue is in DIAG-008;
- record of the earlier investigation not corrected: same line of `02-answers.md`.

`02-answers.md` records no other decision taken without the owner; "Human decisions" is unchanged.

## 3. The three wording lines: applied

Judged at 2a1908b932e71ab2cf935a71f64a112927e614f7, on the posted body:

- Known gaps: "so those 4 tests failed, in files this change does not touch";
- Test plan, Local gates: "Unit tests with the bundles built, in each of 2 runs: 8308 of 8361 passed, 1 failed, and its file passed when run alone";
- Test plan: "- [x] New or changed tests: no behaviour change, so none".

## Carried

- carried from 2a1908b: rest of the body unchanged since pass 1 (render, match with the diff, stated facts; its claims 1, 2 and 4).

No gate was run.
