# CR-712 description check 2, PR #854

Result: NOT VERIFIED (description pass; the full pass is `verify.md`)
Head: 071b7e3f58809168820e159d8d2f544941442c56
Failed: D4 ("Internal references" differs from the diff: tests named in a file they left, 24 marker lines missing, 4 wrong)
Failed: D5 (three rows of the "Each walk fails" table state breaks that nobody ran at 071b7e3)
Passed: D1, D2 (both failed last time), D3, D6. Wording: 14, at the end.

## Judged text

`gh pr view 854 --json body,headRefOid,isDraft,title` at 071b7e3f: head `071b7e3f58809168820e159d8d2f544941442c56` (same by `git ls-remote origin`; worktree clean), draft, body 46840 characters, equal to `work/pr-body.md` but for one trailing blank line (`scratch/verifier/pr-body.posted2.md`).

## Claims

D1 MET (071b7e3). Impacts holds two before/after pairs, says before is `7f437c1`, after `071b7e3`, and that they are the bench, not a VS Code window. The four images downloaded from the posted URLs (HTTP 200, `image/png`) have the `sha256sum` of the four pairs in `verifier/evidence/`; each opened: table, link, tooltip, toolbar; each shows what its caption says; no user name, no home folder. Side note, no effect: they are attachments, not the side-branch raw URLs of the project guideline.

D2 MET (071b7e3). The items the specification gives to the pull request are present: C4 (breaks table, but see D5), C5 (the search), C10 (run link, times, limits), C11 (six completed tests, equal to `evidence/walks.md`), C12 (63 rows, marker block, but see D4), C14 (times).

D3 MET (071b7e3). `gh api graphql ... bodyHTML` (`scratch/verifier/bodyhtml.json`): 8 headings, 6 tables, 4 images, 2 folds, 6 checked boxes, no raw table row left. The Mermaid block is unchanged: carried from 071b7e3: rendered by the earlier description pass. `grep` for the user name, drive paths and home folders in the body: no match.

D4 NOT MET (071b7e3). Command: `python -I scratch/verifier/bodycheck.py <worktree> 7f437c17 071b7e3f scratch/verifier/pr-body.posted2.md`. Output: `marker block: listed=160 from the diff=180`, `listed, not in diff: 4`, `in diff, not listed: 24`; `63 table: rows=63 unmarked at base=63 ... same set=True`, `test references checked=102, without the marker at head=4`.
- The page tooltip tests moved to `test/page/runtimeFrontmatterTooltips.test.ts` (Changes says so), but the body still names `page/runtimeScroll.test.ts`: table row FM-010 S4 (one test) and row FM-016 S7 (three tests). `git grep -n "FM-010#S4" 071b7e3f -- test`: only `runtimeFrontmatterTooltips.test.ts:92` for this id.
- The marker block, titled "against the base", lists those four lines as added where they are not, and misses 16 added and 8 removed lines, among them the Escape walk and `test/page/linkTooltipPending.test.ts`.
- To fix: in both rows of the table, `page/runtimeScroll.test.ts` -> `page/runtimeFrontmatterTooltips.test.ts`; replace the content of the `text` block with `scratch/verifier/markers-071b7e3.txt` (180 lines, same format); fix `evidence/scenarios-63.md` too, `scratch/post/build.py` reads it.

D5 NOT MET (071b7e3). The table is headed "at `071b7e3`". The runs at that head are `verifier/evidence/breaks.txt` and `scratch/verifier/breaks.py`; these three rows instead repeat `evidence/walks.md`, round 1, on an uncommitted tree over `31a7bcad`:

| Walk | Posted | What ran at 071b7e3 |
| --- | --- | --- |
| FM-002 S2 | a column title is renamed; the column titles differ | the rows are sorted by name; the keys are no longer in the order of the source |
| FM-003 S1 | the badge ignores error rows | the badge click no longer gives the value the focus (what failed: as posted) |
| FM-007 S1 | the edit eats one more byte | the saved value gets one trailing space (what failed: as posted) |

To fix: put the right column's text in the "Break" cell of the three rows, and for FM-002 S2 "the keys are no longer in the order of the source" in "What failed". The other eight rows match `breaks.py`.

D6 MET (071b7e3). No CR number, batch, role or planning path in title or body; no `issue:` ticket; no `UNVERIFIED` claim in `verify.md`; no uncaptured pair in `before-after.md`; no `STALE` mark. Other figures checked: 11/1 to 11/11 paths, 245 and 63 scenarios (`counts.py` rerun); walk times 1.07 to 2.74 s (PR run 52330276764 log); `visual-3` 282 s on `main` (run 51917245573, `gh run view`) and 352 s at head, limit 540 s (specification); C5 search rerun: no line without `.evaluate(`. Boxes: all checks of run 52330276764 success or skipped; the rest carried from 071b7e3: same head, earlier description pass.

## Wording

The 4 lines of the last pass are applied.

Wording: Evidence: "FM-001 S1 (fold the properties)" -> "Fold the properties"
Wording: Evidence: "FM-001 S2 (value changed in the text)" -> "Value changed in the text"
Wording: Evidence: "FM-002 S1 (nearest schema)" -> "Nearest schema"
Wording: Evidence: "FM-002 S2 (no type)" -> "Document without a type"
Wording: Evidence: "FM-003 S1 (schema order, badge)" -> "Schema order and badge"
Wording: Evidence: "FM-004 S1 (follow a link)" -> "Follow a link"
Wording: Evidence: "FM-004 S2 (missing file)" -> "Link to a missing file"
Wording: Evidence: "FM-005 S1 (edit a text field)" -> "Edit a text field"
Wording: Evidence: "FM-006 S1 (rename a key)" -> "Rename a key"
Wording: Evidence: "FM-006 S2 (add a field)" -> "Add a field"
Wording: Evidence: "FM-007 S1 (CRLF document)" -> "Save in a CRLF document"
Wording: Evidence: "[heavy run]" -> "[CI run with the real VS Code jobs]"
Wording: Evidence: "`visual-3` took 282 s" -> "`visual-3`, the CI job that runs the bench walks, took 282 s"
Wording: Evidence: "with the walks of the whole series" -> "with the bench walks of this pull request and of those it is stacked on"
