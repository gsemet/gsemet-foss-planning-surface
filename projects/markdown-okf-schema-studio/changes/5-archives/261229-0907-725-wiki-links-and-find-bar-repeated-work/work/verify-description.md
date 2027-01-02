# CR-725 description check (PR 873, body as posted), second pass

Result: VERIFIED
Head: c104449ca617a1b4286d59994e01cff5ed5d9e52
open: none

Scope: D1, D2 and the lines changed since `scratch/pr-body.checked-1.md`. No test run. `<work>` is the CR's work folder.
Posted body = `<work>/pr-body.md` (`gh pr view 873 --json body`, trailing whitespace aside: True);
`headRefOid c104449ca...`; worktree HEAD the same, `git status --short` empty.

## Failed before, now met

D1: met (c104449). Local gates now names only the release test and 17 diagram element picking tests, no edit equality:
matches `fail 17` of `gates/just-check-r4b.log` and the files-alone run `gates/verifier-desc-diagram-alone-c104449.txt`.
D2: met (c104449). The 100 ms condition is under "## Autonomous decisions"; "## Human decisions" keeps the owner's
answer only (`02-answers.md`).

## Changed lines

- Second run figures: means of the two runs of `verify.md` C2 (c104449 against `c83b861`): next 220.4/222.1 -> 64.5/65.8,
  edit 220.6/225.4 -> 94.5/99.4, first 200.8/205.5 -> 190.1/189.9. "An earlier version of this branch": `coder/measure/c2-after.txt`,
  the first round's code (`verify.md`, Limits).
- Diagram: changed, rendered again (`verifier/evidence/pr-body-mermaid-2.png`, looked at once: draws, the click apart; no
  user name or home folder).
- "for a document inside a trusted workspace": the SwRS-MDOKFSTUDIO-PREVIEW-058 S7 row "of a standalone document ... a new
  search runs each time" in `git diff origin/main...HEAD`.
- Requirements row: the same diff shows the row now names a click; its existing test changes only the assertion's message.

## Wording

None.
