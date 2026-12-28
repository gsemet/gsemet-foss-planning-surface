# CR-712 description check, PR #854

Result: NOT VERIFIED (description pass; the full pass is `verify.md`)
Head: 071b7e3f58809168820e159d8d2f544941442c56
Failed: D1 (Impacts has neither before/after screenshots nor a "No visual change" line)
Failed: D2 (what the specification says the pull request gives is absent: C4, C5, C10, C11, C12, C14)
Passed: D3 to D6. Wording: 4, at the end.

## Judged text

`gh pr view 854 --json body,title,headRefOid` at 071b7e3f: head `071b7e3f58809168820e159d8d2f544941442c56`, draft. The posted body equals `scratch/pr-body.checked-1.md` but for one trailing blank line (`diff`, `scratch/verifier/pr-body.posted.md`).

## Failed

D1 NOT MET (071b7e3). `.agents/guidelines/pull-request.guidelines.md`, "PR body for an external reader": "Impacts holds the evidence of the change: the before/after the Verifier produced (screenshots ...), or one line "No visual change" with the reason [...] the Verifier fails a body whose Impacts has neither." The posted Impacts is one paragraph of prose. `grep -cE "Before/after|No visual change|raw.githubusercontent|..."` on the posted body: 0. The change is visible (focus ring and tooltip kept), and the pairs exist: `verifier/evidence/link-after-edit-before.png` / `-after.png`, `scrolled-link-before.png` / `-after.png` (walk bench, built page in Chromium, not a VS Code window; the caption should say so). Opened in the full pass, no user name or home folder; unchanged.

D2 NOT MET (071b7e3). `03-change-spec.md`, "Evidence", says the pull request gives the items below; `verify.md` left them to this pass. The same command finds no `visual-3`, run id, `postMessage` or "Internal references" in the posted body, which holds no other section for them; `gh pr view 854 --json comments,reviews`: both empty. The walk pull request #851 of the same series gives them in Test plan and in a folded "Internal references".

- C4: each walk's temporary break and the assertion that failed (source: `verifier/evidence/breaks.txt`, or `evidence/walks.md`).
- C5: the search showing no walk posts a message, sets a hook or calls a controller or session.
- C10: the heavy run's link (https://github.com/gsemet/markdown-okf-schema-studio/actions/runs/52306897971, at e1277d26), measured times (acceptance frontmatter-schema 70 s; integration 552, 566, 248 s; stress 478, 532 s) and the limits (unchanged from the base).
- C11: what was added to each of the six completed tests (`evidence/walks.md`, table).
- C12: the table of the 63 scenarios, and the markers corrected (`evidence/scenarios-63.md`; section 5 of the specification). Scenario ids go in "Internal references", not the body text.
- C14: `visual-3` time before and after (352 s at 071b7e3f) and the time of each walk.

## Passed

D3 MET (071b7e3). Rendering. `gh api graphql ... bodyHTML`: the five headings, the table, the nested list and six checked boxes render. `scratch/verifier/mermaid-check.js` renders the Mermaid block with the project's Mermaid: five nodes, as written; `scratch/verifier/mermaid.png` opened, no user name or home folder. No image in the body.

D4 MET (071b7e3). Against the diff (`git diff 7f437c17 071b7e3f`): each claimed change is there (walk and acceptance files, bench additions, CI matrix, three product fixes in 4 `src/` files, three corrected rows FM-003 S2, FM-006 S6, FM-034 S9, FM-016 S7/S8, moved tooltip tests). `scratch/verifier/counts.py` rerun: base paths without `tests_req` 11 and frontmatter accepted 1; head 11 and 11; `scenarios=245`, unmarked 63 then 0.

D5 MET (071b7e3, heavy run carried from e1277d2: the 4 `src/` files and the acceptance file are unchanged, `verify.md`, Scope). Stated facts and boxes: three fixes fail before and pass after (`verifier/evidence/walks-before.txt`, `walks-head.txt`); `just requirements-update` output is in the diff (`tested_in_files`, log entry); `just check` pass at 071b7e3f (`work/check-rebased.log`, Driver's note); review approved at 071b7e3f (`log CR-712`: "move 8d9eb3a..071b7e3 ... inspector approved at 071b7e3f..."); PR CI run 52330276764 all success or skipped (`statusCheckRollup`); `gh run view 52306897971`: success at e1277d26, integration, acceptance, stress included.
The clause "unless the mouse pointer rests on the link" had no proof in `verify.md`; proven here: a temporary test appended to a copy of the built walk (`scratch/verifier/hover-probe.js`, `hover-probe.log`, copy removed after): `after Escape, pointer on the link: tooltips 0`, `after the update, pointer resting: tooltips 1 focus true`, pass 1.

D6 MET (071b7e3). No CR number, batch, role or planning path in title or body; no `issue:` ticket (origin verbal); no `UNVERIFIED` claim in `verify.md`; no uncaptured pair in `before-after.md`; no `STALE` mark; no decision found that an agent took outside the owner's series rule (fix found defects).

## Wording

Wording: Changes: "plus tests of the generic table in Restricted Mode and of the box of an object field" -> "plus tests of the generic table in Restricted Mode, of the box of an object field, and of the focus and tooltip of a frontmatter link across table updates"
Wording: Changes: "" -> "One visual scenario (a schema error in the cream preview theme) and checks on existing ones are added."
Wording: Changes: "" -> "The contributor documentation lists `frontmatter-schema` among the groups with acceptance tests."
Wording: Summary: "once on the in-memory bench" -> "once on a test bench (the Studio's real host logic over files in memory, the built page in Chromium)"
