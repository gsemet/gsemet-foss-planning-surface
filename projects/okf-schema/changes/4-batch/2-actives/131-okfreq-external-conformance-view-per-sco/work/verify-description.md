# CR-131 description check

Result: VERIFIED
Head: f49f4bdc0b07f48ac65215710dfc9befefd8767c
Text: PR 110 as posted (updated 2026-12-27T02:09:17Z), equal to `work/pr-body.md` and `work/scratch/pr-body.checked-1.md`
open: none
Wording: 3, at the end of this file

## Checks (all judged at f49f4bd)

D1 PASS, renders: `gh api repos/gsemet/okf-schema/pulls/110` with `application/vnd.github.full+json` gives the
    headings, the text block, four bullet lists, seven images, both checklists with the boxes as written and the
    commit links. No fold is written, and the template's empty "Related Issues" is left out.
D2 PASS, images resolve: `curl -sSL https://github.com/user-attachments/assets/<id>`, seven times `200 image/png`.
    `sha256sum`: the seven are byte for byte `verifier/evidence/{before,after}-area-1280`,
    `{before,after}-requirement-1280`, `{before,after}-onepage-1280` and `five-area-1280`, in that order.
D3 PASS, look: each of the seven opened. Each shows what its caption says (no section before; one deviation after;
    five on `core`). No user name and no home folder.
D4 PASS, matches the diff (`git diff 011a1c0..HEAD`, 56 files; `verify.md` C1 to C17): each bullet of Changes,
    Impacts (C4, C9, C10) and Deliverables (C13) is delivered. No delivered behaviour is absent; the error for a
    wrong `known_deviation` (C7) is only implied, see Wording.
D5 PASS, stated facts: preflight box from `work/gates/20261227-023428.log`, `result: pass at f49f4bdc...`; tests and
    docs boxes from C1 to C18; "did not run ... no runner took the job" from
    `gh api .../check-runs/160906060166/annotations`: "The job was not acquired by Runner of type hosted even after
    multiple attempts", conclusion `cancelled`. No `STALE` mark; `gh pr view 110`: head still f49f4bd.
D6 PASS, Review box: `log CR-131` has "r2 approved at 011a1c0, committed as 19ea612" and
    "move 19ea612..f49f4bd (changelog) inspector approved at f49f4bd".
D7 PASS, gaps: `verify.md` has no `UNVERIFIED` claim and no accepted failure; `before-after.md` names no pair left
    out. Its one note for a reader (raw Markdown in the summary) and the macOS check are under Known gaps.
D8 PASS, decisions: the four match `02-answers.md` (the user's answer to Q1, then Q1 to Q3 of the specification,
    shown with the approval). No `issue:` line and no ticket.

## Note (no wording change needed beyond the third line below)

The footer of the two "before" captures of the example pages reads commit 72565a90, a commit of the planning
repository that held the copy (`git -C <surface> log -1 72565a90` finds it; the project does not have it).
`before-after.md` explains it. It names no person and no folder.

## Wording

Wording: Changes: "- Requirements: `known_deviation`, a one or two sentence text in inline Markdown. A new warning `W008` reports it in a scope that follows no standard." -> "- Requirements: `known_deviation`, a one- or two-sentence text in inline Markdown. An empty or non-text value is an error. A new warning `W008` reports the field in a scope that follows no standard."
Wording: Changes: "- Docs, packaged skills, requirements and the okfreq example follow; the published specification page gains a short section on a standard and its deviations." -> "- Docs (the okfreq configuration, frontmatter, CLI and report format references), the packaged skills `okfreq`, `okfreq-setup` and `okfreq-gardening`, the new requirement `SwRS-OKFSCHEMA-OKFREQ-023` and the okfreq example (rebuilt with `just refresh-okfreq-examples`) follow; the published specification page gains a short section on a standard and its deviations."
Wording: Deliverables: "" -> "In the two \"before\" pictures of the example's pages, the commit in the footer is that of the folder that held the copy of the example, not 011a1c0."
