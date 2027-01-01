# CR-766 description pass: VERIFIED
Result: the failed item D3 now holds and the five Wording lines are applied as written, on the body posted on PR 939.
Head: 49dd731f3d53258e37ba7114313dddcc9fb420d7
open: none

All claims are judged at 49dd731f3d53258e37ba7114313dddcc9fb420d7. This is a short pass: D3 and the posted change only.

## D3. Stated facts, the failed bullet: pass
Posted: "Some direct reads and actions on a frame in `tall-block-scroll` are still unguarded (opening the tall block's editor, the wheel scrolling, the pasted-text case); a frame replaced there would still fail the step."

`cat -n test/integration/tallBlockScroll.test.ts` in the worktree (HEAD 49dd731f3, `git status --short` empty):
- Opening the tall block's editor: `live` taken once at line 244, then used outside any guard at 246, 248 and 266.
- Wheel scrolling: `live` taken once at line 210 of `wheelDown`, then used at 211 and 213.
- Pasted-text case: `emptyFrame` at 312-313, the direct calls at 315 and 342.
- The words "Some direct reads and actions" leave out the guarded ones: `sample` (180), `editorOpen` (181-182) and the `waitFor` predicates, where `test/shared/replacedFrame.ts:22-28` asks again.

## D6. The five Wording lines and the posted change: pass
- `gh pr view 939 --json body --jq .body | diff - work/pr-body.md` (CR removed): one trailing empty line only.
- `diff work/scratch/pr-body.checked-1.md work/pr-body.md`: six changes, the five Wording lines word for word and the D3 bullet; nothing else.
- Deliverables sentence above the diagram, Impacts, Test plan and both Known gaps lines read as asked.
- "about twice its 15 s deadline": `closeEditor` (188) waits with the 15 000 ms default around `editorOpen`, which has its own 15 000 ms default (`replacedFrame.ts:16`, `39-41`).
- "in one run of the heavy CI ... integration parts 1 to 3": `work/verify.md` claim 2, run 53158666546 at this head.
- "one green run does not show that a race is gone": `work/verify.md` claim 6.
- `gh api .../pulls/939 -H "Accept: application/vnd.github.html+json"`: the same seven sections plus Internal references as headings, six checked boxes, one mermaid section, no image.
- `gh pr checks 939`: every run check passes, the others skip (run 53158602110).

## D1, D2, D4, D5: pass
- Carried from 49dd731: the head did not move, the diff is the same, and the body changed only in the six lines above (the mermaid block is unchanged; no gap, decision, box or image was removed or added).
