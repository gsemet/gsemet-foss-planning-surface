# CR-712 description check 3, PR #854

Result: VERIFIED (short description pass on D4, D5 and the wording lines; the full pass is `verify.md`)
Head: 071b7e3f58809168820e159d8d2f544941442c56
open: none
Wording: 2, at the end (no effect on the result).

## Judged text

`gh pr view 854 --json body,headRefOid,isDraft,title` at 071b7e3f: head `071b7e3f58809168820e159d8d2f544941442c56` (same by `git ls-remote origin`; worktree clean), draft, body 50216 characters, equal to `work/pr-body.md` (`scratch/verifier/pr-body.posted3.md`). `diff` with the body of check 2 (`pr-body.posted2.md`): only the eleven rows of the breaks table, the two lines "Real VS Code" and "Times", the rows FM-010 S4 and FM-016 S7, and the marker block; title unchanged.

## Claims

D4 MET (071b7e3). Command: `python -I -B scratch/verifier/bodycheck.py <worktree> 7f437c17 071b7e3f pr-body.posted3.md`. Output: `marker block: listed=180 from the diff=180`, `listed, not in diff: 0`, `in diff, not listed: 0`; `63 table: rows=63 unmarked at base=63 scenarios=245 same set=True`, `test references checked=102, without the marker at head=0`. The block: 180 lines, 180 distinct, identical to `scratch/verifier/markers-071b7e3.txt`. Rows FM-010 S4 and FM-016 S7 name `page/runtimeFrontmatterTooltips.test.ts`.

D5 MET (071b7e3). The three rows now read as `scratch/verifier/breaks.py` applies them and `verifier/evidence/breaks.txt` records them: FM-002 S2 rows sorted by name (`AssertionError ... the keys in the order of the source`), FM-003 S1 `cell.focus` removed from the badge click (timeout on the first problem value's focus), FM-007 S1 one trailing space on a value edit (document differs). The other eight rows, renamed only, match their breaks.

D1, D2, D3, D6 carried from 071b7e3: same head, check 2; their text is unchanged except as listed above. Rechecked on the new body: `gh api graphql ... bodyHTML` (`scratch/verifier/bodyhtml3.json`): 8 headings, 6 tables, 4 images (same URLs), 2 folds, 6 checked boxes of 6, no raw table row; search for the user name, drive and home paths, batch and roles: no match.

## Wording

The 14 lines of check 2 are applied (`diff` above; no `(FM-0.. S.)` row name, `[heavy run]` or "whole series" left). The added statement "`visual-3`, the CI job that runs the bench walks" holds: `justfile:667`, part 3 runs `test:walks`.

The `CR 025:` prefixes in the table and the marker block are the titles of existing tests, quoted as they are: not listed.

Wording: Evidence: "(written; round 3 sets up the info row)" -> "(written; the info row is set up)"
Wording: Evidence: "Round 3, for the two rows added to S7:" -> "For the two rows added to S7:"
