# CR-725 description check (PR 873, body as posted)

Result: NOT VERIFIED
Head: c104449ca617a1b4286d59994e01cff5ed5d9e52
Failed: D1 (Test plan, "edit equality" failed in `just check`: it did not); D2 (Human decisions: one bullet was not the owner's).
open: D1, D2

`<work>` is the CR's work folder. Posted body = `<work>/pr-body.md` (`diff` with `gh pr view 873 --json body`: one trailing
newline only) = `<work>/scratch/pr-body.checked-1.md`; `headRefOid c104449ca...`.

## Failed

D1: not met (c104449). Test plan, Local gates: "unit tests failed in diagram element picking and edit equality".
`<work>/gates/just-check-r4b.log`, the finished `just check` at c104449: `fail 17`, and its `✖` lines are the 17 tests of
`diagramElementsInChromium` (2) and `diagramPickInChromium` (15). Its edit equality entries are marked `⚠` with a reason
(todo tests, expected, counted in `todo 16`), not failures. Edit equality `✖` lines exist only in
`<work>/gates/unit-interrupted-c104449.log`, a run that was not finished (`tests 7603` of 9279, `fail 358`), not `just check`.
`verify.md` C11 quotes the same note and says the r4b log confirms it: it does not for edit equality.
Fix: "- [ ] Local gates: `just check` at c104449 **failed** on this machine. Every other step passed. One release test of the
review skill failed, and 17 unit tests of diagram element picking failed, in files this change does not touch. They also
fail when run alone here; their cause was not found."

D2: not met (c104449). Human decisions, second bullet (the 100 ms condition). `02-answers.md`: the owner answered the first
question only (the late tooltip); the 100 ms rule is "Chief of Staff:", and `work/investigator/investigation.md` says the same.
The project rule (`.agents/guidelines/pull-request.guidelines.md`: "A decision an agent took without the user is listed in
the PR body under \"Autonomous decisions\"") refuses it.
Fix: move the bullet under "## Autonomous decisions"; "## Human decisions" keeps the first bullet only.

## Checked and met (c104449)

- Renders: sections, table, checkboxes; no image and no fold. Diagram rendered with the repository's Mermaid
  (`verifier/render-mermaid.cjs`, `verifier/evidence/pr-body-mermaid.png`, looked at once: draws; no user name or home folder).
- Changes against `git diff origin/main...HEAD` (18 files): kept searches, the click, the older check, `.md` and watched
  folders, the limit (500), the find bar's reads, Close, Next/Previous, placing after a split, requirements: all in the diff.
  The rename drop is in the diff and under Autonomous decisions.
- Deliverables figures: C1 recomputed in `verify.md`; C2 figures match `coder/measure/c2-before-68d0e104.txt` and `c2-after.txt`.
- "kept wiki searches and the find bar's block reads fail without the change": `verify.md` C3, C5.
- "Replace after added lines also passes without it": run here on base `c83b861` with the head's test file, detached
  checkout removed after: `tests 8, pass 8, fail 0`, that test included (`verifier/evidence/replace-after-lines-on-base-c83b861.txt`).
- "The diagram tests also fail when run alone here": run here, the two files only: `tests 19, pass 2, fail 17`
  (`gates/verifier-desc-diagram-alone-c104449.txt`).
- "the same tests pass in CI": each of those 17 names has a `✔` line in the `visual` job 162103699358; `static` shows
  `release-tests passed`. "Every other step passed": the summary of `just-check-r4b.log`.
- Review box: `$CHANTIER log CR-725`: "move 6c183e2..c104449 (clean) inspector approved at c104449...".
- CI box: `gh pr view 873` checks all success or skipped; run 52406928360 (`workflow_dispatch`, head c104449): success,
  integration 1 to 3, acceptance, perf, stress 1 and 2 included.
- Requirements and Changelog boxes: the diff; requirements lint passed in `just-check-r4b.log`. No `issue:` line, no ticket.
- No process of this worktree left, `git status --short` clean, the background test run ended (exit line in its file).

## Wording

Wording: Deliverables: "Medians on one machine, before (`68d0e10`) and after, measured before the branch was rebased on newer changes of `main`." -> "Medians on one machine, before (`68d0e10`) and after (an earlier version of this branch, before its last fixes and the rebase on newer changes of `main`). A second run at c104449, against `c83b861`, on a slower run of the machine: each next character about 220 ms -> 65 ms, search after an edit about 223 ms -> 97 ms, first character about 203 ms -> 190 ms."
Wording: Deliverables: "  search --> answer" -> "  kept -- no --> search --> answer" and draw the click apart: "  click[Click on a wiki link] --> fresh[Search again, open the file]" (as drawn, a click ends on "Tooltip and warning icon").
Wording: Changes: "A result is kept only for a `.md` name, in a trusted workspace, when every searched folder is watched." -> "A result is kept only for a `.md` name, for a document inside a trusted workspace, when every searched folder is watched."
Wording: Changes: "- Requirements updated for both behaviours." -> "- Requirements updated for both behaviours. The row \"a request after the search ended: a new search runs\" is now true of a click only; its test keeps its assertions."
