# CR-761 description pass

Result: VERIFIED (posted text of PR 929 with the one Wording fix applied)
Head: ae641793cb221572d9fb3b94bd01998ac605b8c9
open: none

## Checks (judged at ae641793cb221572d9fb3b94bd01998ac605b8c9)

Wording fix applied: `gh pr view 929 --json body` holds "One of its unit tests leaves two card templates in `out/site-cards/`"; "Its unit tests and site tooling" is gone. Proof of the sentence: claim C2 of `verify.md`.

Posted text: identical to `work/pr-body.md` and to `work/scratch/pr-body.checked-1.md` (compared after line-end normalisation: True, True).

Head: `gh api repos/gsemet/markdown-okf-schema-studio/pulls/929` gives head ae641793cb221572d9fb3b94bd01998ac605b8c9, so no proof is passed by; the text holds no `STALE` mark.

Renders: `body_html` of the same call has the six headings, the three-column table with two rows, the two lists and six task boxes. No image, so no look.

Review box: `chantier log CR-761` has "r1 inspector approved at e1b58718693199fa4136a93ba81be385123ab311" and "r1 approved at e1b5871, committed as ae641793cb221572d9fb3b94bd01998ac605b8c9".

CI box: unchecked, as it must be. `gh pr checks 929`: security, static, embed and visual-scope pass; static-unit, static-windows, static-windows-unit and viewer-graph pending. The `UNVERIFIED` CI claim (C6) shows as that unchecked box.

Rest of the text (other claims against the diff, no issue line, no invented or dropped decision, template sections): carried from ae64179: the interdiff is the one Summary sentence, and `verify.md` ("PR description") judged the rest PASS at this head.

Wording: none.
