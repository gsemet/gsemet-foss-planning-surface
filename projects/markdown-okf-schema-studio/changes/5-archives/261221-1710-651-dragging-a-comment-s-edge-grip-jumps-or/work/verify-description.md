# Description pass CR-651, PR 760 (body as posted, head c1d2f6f34dab9796b7090b8aedc6bb7fb980cfe7)
Result: NOT VERIFIED
Head: c1d2f6f34dab9796b7090b8aedc6bb7fb980cfe7

## Failed
1. Checked box without recorded proof. Test plan, "[x] New or changed tests ... the four text cases of the new test fail before the fix from the first move": verify.md records this as UNVERIFIED (not run at base; counts are the coder's, work/coder/r1.md). Known gaps says so, yet the box is checked and the sentence is a flat fact. Fix: uncheck the box (or reword to "[ ] ... UNVERIFIED") until a base run is recorded.
2. Stated fact without proof. Summary: "A release during a jump would also have saved the wrong edge": only the spec's reasoning (03-change-spec.md line 36); no run or evidence in verify.md. Mark it UNVERIFIED or drop it. Same for the observed jump behaviours ("went to the end of the block and back", "shrank to one character"), which rest on the coder's counts only; add "as the author observed" or UNVERIFIED.

## Checked OK
Renders (sections, table, details). Deliverables and Changes match the diff (rule, test, pinned size and digest, SwRS-082 S9, 061 list, log entry, changelog); textRetarget.ts unchanged. Real-window and count gaps declared in Known gaps. Review box matches log (r2 approved at 5d8b92ee, committed as c1d2f6f3). CI box true (see verify.md). English; no internal reference outside text (no CR/batch/round/path of .agents/changes).

## Wording
Wording: Known gaps: "the verifier could not rerun it at the base on its machine" -> "it was not rerun at the base"
Wording: Known gaps: "seen failing from the first move by the author" -> "seen failing from the first move in the author's run"
