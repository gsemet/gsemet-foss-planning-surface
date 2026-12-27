# CR-124 description pass 2 (PR 100, posted text)

Result: VERIFIED
Head: 6740cb91d7db0cc407d3cb3888cbf564d11c561a
open: none (D2a and D2b of pass 1 are fixed)
Wording: 1 (below); it changes no verdict.

## Claims, judged at 6740cb9

Scope: the items pass 1 failed (D2a, D2b) and the text changed since `scratch/pr-body.checked-1.md` (`git diff --no-index`: two bullets of Description, nothing else).

Posted text: `gh pr view 100 --json body` to `verifier/pr-body.posted-2.md`; `diff -B --strip-trailing-cr` against `work/pr-body.md`: "same". PR `headRefOid` = 6740cb91d7db0cc407d3cb3888cbf564d11c561a, the head of pass 1.

D1 PASS, renders. `gh api -H "Accept: application/vnd.github.html+json" repos/gsemet/okf-schema/pulls/100 --jq .body_html`: the two changed bullets render as list items with inline code; the six sections and both task lists render; no image, no fold.

D2a PASS. The body now says that bundle rule 6 and the `W4` row "now say that the `index.md` rule is for folders below the root; rule 6 also names a folder that holds only a `log.md`". `git diff origin/main...6740cb9 -- docs/spec`: rule 6 is "A folder below the bundle root that holds a concept SHOULD hold an `index.md`. `W4` is given when such a folder, or one that holds a `log.md`, does not."; the row is "A folder below the root has no `index.md`". Both as stated.

D2b PASS. The body now says that the page corrects two statements about the tool and that its OKF link points to a fixed commit. Diff of `docs/source/reference/okf-schema-vs-spec.md`: the "Scan" step reads concepts only; the `type` row says `W6`; the `SPEC.md` link is at 527e81a. Proof of the facts: `verify.md` C12 (links from concepts only), C4 (`W6`), C11 (link).

D3 to D7 carried from 6740cb9 (pass 1): same head, and their text is unchanged in the diff of the two copies.

## Wording

Wording: Description: "and a `type` with no schema is accepted with `W6`." -> "and a `type` with no schema is accepted with `W6`, given only when the bundle has schemas."

`verify.md` C4: no `W6` without `_schema/`; the page's own `type` row states the condition.
