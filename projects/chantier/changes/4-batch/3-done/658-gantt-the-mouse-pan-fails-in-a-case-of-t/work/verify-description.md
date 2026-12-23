# CR-658 description pass: VERIFIED

Head: 73b3a987a043ad20f75657580239a05eb01d6dd2
open: none
PR 699's posted title and body match the diff and the proofs. Wording: 3 (below), none changes the verdict.

All claims judged at `73b3a987a043ad20f75657580239a05eb01d6dd2`. No image captured or carried.

## Renders

`gh api repos/gsemet/chantier/pulls/699 -H "Accept: application/vnd.github.html+json" --jq .body_html`, parsed
(`scratch/pr-body.rendered.html`): 12 headings, two folds nested and both closed, tables of 289 x 12, 13 x 13 and 61 x 7 cells
(header included), 6 checkboxes, 0 images, no raw markdown left.

## Posted text

`gh pr view 699 --json body` equals `work/pr-body.md` but for one trailing blank line. Title:
`test(web): cover a Gantt drag started on an arrow's pill`.

## Matches the diff

`git diff origin/main...HEAD`: `test_web_pan_drag.py` (`pill` among the moved parts, docstring) and `web_pan_drag.mjs`
(one `pill` case). Both are claimed; nothing else is delivered or claimed. "Test files only" holds.

## Facts and checked boxes

- Nothing failed, matrix, CR row, zoom 1 widths, file panel, repaint: `verify.md`. The zoom 1 wording asked there is in.
- The posted tables equal those of `work/matrix.md` (366 table lines, identical); `grep -c "| failed"` gives 0.
  577 characters selected: `scratch/run-x.log` line 20.
- Matrix at `1c95153`: the notes log, `round=1 ... wt_head=1c95153...`, and `matrix.md` ("at the base").
- `pill` passes on the previous code: the web client is not in the diff, and `verify.md` has `pill: 500` on the shipped files.
- Local gates "None": the form the template gives where the PR's CI is the pre-push gate (the project's rules).
- Review: notes log, "r1 inspector approved at 1c95153", "r1 approved at 1c95153, committed as 73b3a987".
- Verified: notes log, `verdict result=VERIFIED head=73b3a98`.
- CI green: `gh pr checks 699`, the eight jobs pass (`just check` x5, `eval-dry-run` x2, `scenario`).

## Gaps, decisions, tickets, names

- No `**UNVERIFIED:**`, no `STALE`, no accepted failed claim. Known gaps has the unreproduced case, zoom 1 and the CR row.
- `02-answers.md` holds only the Chief of Staff's default (D1), so no Human decisions section is right; the two
  autonomous decisions match D1, the specification's Q1/Q2 and `coder/r1.md`. No `issue:` line in the specification.
- Scan of the body for the user name, drive and home paths: none. The only CR name is under Internal references.

## Wording

Wording: Summary: "No combination failed to follow the pointer by the definition used here, so behaviour is unchanged." -> "No drag that started on the chart, with something to scroll that way, failed to follow the pointer (clickable CR rows, PR links and the open file panel keep their press), so behaviour is unchanged."

Wording: Deliverables: "the one start the existing drag test did not cover" -> "a start the existing drag test did not cover"

Wording: Impacts: "## Impacts None for users. The drag test now also covers the pill." -> ""
