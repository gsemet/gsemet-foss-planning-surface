# CR-727 description check: VERIFIED

Head: 3c37a9b5719ffeb6633fc1bd36add586a9f4df4c

The posted title and body of PR #869 pass; both earlier wording fixes are applied; no new wording fix.

open: none

## Checks (3c37a9b)

- Head and text: `gh pr view 869` gives head 3c37a9b5719ffeb6633fc1bd36add586a9f4df4c; the posted body equals `scratch/pr-body.checked-1.md` (line ends ignored: `True`).
- Rendering: every template section is there, in order; the two code fences are closed; no image, fold or `STALE` mark.
- Diff: `git diff HEAD~1 HEAD` (7 files) matches Summary, Deliverables, Changes and Impacts; nothing under `src/`. The WORK-009 block is an abridged quote (`...`) of the new S1 text.
- "Commit 1b846272 ... exactly the three paths": `verify.md` C4; `git merge-base --is-ancestor 1b846272 origin/main` is true, so a reader can find it.
- Test plan: "26 passed", "fail on the previous code" and "earlier tests unedited": `verify.md` C1, C7. `just requirements-update`: C5. "No user-facing change": diff. `just check` at 3c37a9b: Driver's note `before first push at 3c37a9b: just check: pass`.
- "CI green at 3c37a9b": `gh pr checks 869` run again in this pass: every job that ran passes; acceptance, integration, perf, stress and the other push-only jobs are skipped, as the line says.
- "Review: approved at 3c37a9b": log note `r2 inspector approved at 4a0406b`, then the rebase moves to 3c37a9b; content carried (`verify.md`, `verifier/evidence/review-carry.txt`). The body gives the reason and no earlier SHA: 4a0406b is not in the head's history, which `ship` reports as a fault in a body.
- Autonomous decisions match the code; the Human decision matches `02-answers.md`; no `issue:` ticket.
- Gaps: no `UNVERIFIED` claim, no failed claim, no before and after pair (no visual change).
- Project rules: `pull-request.guidelines.md` "PR body for an external reader": CR-727 only under "Internal references"; Impacts has "No visual change" with its reason. "path S1" is the id in the repository's own requirement and in the lint's message, given with its title, so not read as an internal reference.
