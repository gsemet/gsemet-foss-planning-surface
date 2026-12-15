# Verify CR-634 at 47e88bb

Head: 47e88bb9dc30310dbb918e2a475a3a51f19d0739

Base for before: 4933875 (detached worktree, removed after). Notes and scripts in `verifier/`;
pictures in `verifier/evidence/` with `before-after.md`.

## Claims proved (judged at 47e88bb)

1. Gates. `chantier handoff CR-634`: long gate scenario pass; gate log first line
   `gate CR-634 branch chantier/batch-36/cr-634-... head 47e88bb9dc30310dbb918e2a475a3a51f19d0739`, last line
   `result: pass at 47e88bb9dc30310dbb918e2a475a3a51f19d0739` (work/gates/20261215-193321.log). `gh pr checks 664`:
   just check (macos 1/2, 2/2, ubuntu, windows 1/2, 2/2), eval-dry-run (ubuntu, windows), scenario (ubuntu): all pass.
   Review: `chantier log CR-634`: "r2 approved at 4933875a, committed as 47e88bb9"; the Review box is unchecked.
2. Evidence 1, the audit report: `work/audit/report.md` lists every page and state of spec section 1 (defects per
   page, "Pages and states with no defect", "Not audited" with reasons: PRs list, Griller conversation, Dashboard of a
   project with closed batches, long names, touch states, write-dialog errors). 186 pictures per language in
   `work/audit/en`, `fr`. Pass.
3. Evidence 2, 3, 5, 6, the measure at head. `uv run --script scripts/web_narrow_audit.py ...` (reports in
   `verifier/head-*.md`, logs `head-*.log`):
   - `--widths 375,600,760,830,900,1100 --lang en`: "186 page and width pairs measured, 0 with a defect", exit 0.
   - same `--lang fr`: 186 pairs, 0 defects, exit 0.
   - `--widths 761,830,900,1100 --hide-sidebar --lang en`: 116 pairs, 0 defects, exit 0; `--lang fr`: 116 pairs, 0 defects, exit 0.
   Pass. Not run: 1000px (the threshold itself; spec evidence 5 says "at the threshold"): the plan's widths were
   761, 830, 900, 1100; 1000 lies between 900 and 1100 and is not measured (not a failure of a plan item).
4. Evidence 3, the base: `web_narrow_audit.py --checkout <detached base> --widths 830 --lang en`
   (`verifier/base-en-830.md`): "31 page and width pairs measured, 8 with a defect", exit 1; Costs 830
   `div.kpi +11px ... (+13 more)`, `.main 951>582`; costs-open 830 `.main 967>582`. The check sees the defect.
5. Evidence 4, Costs at 830, batch not finished (`verifier/scratch/costs830.py`, run on the head, a copy of the demo):
   main area x 248..830; the receipt 329..749; Recompute (receipt) 359..478 and (age line) 408..527, "Copy as image"
   537..661, the switch "by model" 639..716 and "by role" 716..778, six figure cards 280..798: all inside the main
   area, none cut. The switch click moved "by model" -> "by role"; "Copy as image" enabled; Recompute enabled and its
   click left the page whole. Picture `evidence/costs-open-w830-controls.png`. Pass.
6. Evidence 7, 1400px: `docs_screenshots.py --out` default run, base vs head: 35 files each, same file list;
   all 17 `-pc.png` (1400x860) pixel-identical (`verifier/scratch/cmp.py`). The `-phone.png` (375) ones that differ
   are Configuration (legend and Models blocks), Triage selection bar, and 74px (the language button) on the others.
7. Claim 7 of my plan, the default run: same 35 file names at base and head (`diff` of the folder lists: no output).
8. Evidence 9 / plan 6, DESIGN.md vs code: DESIGN.md "Layout organisation" names `STACK = 760`, `WIDE = 960`,
   the menu at `@media (max-width: 760px)` and the threshold 1000px; `js/core/page-width.js` has `STACK = 760`,
   `WIDE = 960`; the sheets hold 32 `max-width: 760px`, one 960px and one 1100px rule; `shell.css:139`,
   `sidebar.css:100`, `crumbs.css:45` still move the menu at `@media (max-width: 760px)`; `store.js` and `cr-column.js`
   use 760px of window. `pytest tests/test_board_layout_steps.py tests/test_board_phone.py tests/test_board_graph_arrows.py
   tests/test_board_design.py tests/test_board_home_layout.py tests/test_board_title_row.py tests/test_board_pan_web.py`:
   116 passed. The threshold 1000 (> 760) is written in DESIGN.md. Pass.
9. Pictures (evidence 8 for my pairs): every picture in `verifier/evidence/` opened as an image: made-up paths only
   (`/home/demo/...`), no user name, no home folder. The pictures I did not look at are not kept.

## Failed

- F1. The description leaves an `**UNVERIFIED:**` gap ("a French pass of every page by eye"). The rule makes
  that `NOT VERIFIED`. (I measured French: 0 defects at all widths, claim 3, but the pass by eye is not done, and the
  description still says so.)
- F2. The description says "Before and after pictures: see the comment below this description", and PR 664 carries
  no comment (`gh pr view 664 --json comments`: none): a stated fact with no proof, and the pairs
  `verifier/evidence/before-after.md` are not posted.
- F3. Evidence 2 "no new defect appeared": Home, All projects, 830 and 900 with the sidebar: in "Recent activity" the
  CR id breaks over two lines ("CR-" / "144", in every row) because the column is squeezed: spec's defect list,
  "a column squeezed until its text runs to a few words per line or its figures break". The measure does not see it
  (`verifier/scratch/probe/home-w830-bottom.png`; the audit report lists Home as fixed). The same id stays whole
  in "Open PRs" below it.

## Wording

Wording: Test plan: "- [ ] Local gates at `<sha7>`: none yet" -> "- [x] Local gates at `47e88bb`: long gate scenario pass; just check green in CI"
Wording: Test plan: "- [ ] Evidence: before at `<sha7>`, after at `<sha7>`" -> "- [x] Evidence: before at `4933875`, after at `47e88bb`" (after F2 is fixed)
Wording: Test plan: "- [ ] Review: approved at `<sha7>`" -> "- [x] Review: approved at `4933875`, committed as `47e88bb`"
Wording: Test plan: "- [ ] CI green at `<sha7>`" -> "- [x] CI green at `47e88bb`"
Wording: Test plan: "- [ ] Verified at `<sha7>`" -> "- [ ] Verified at `47e88bb`"
Wording: Deliverables: "With the sidebar beside it, a window under 1000px leaves a page under 960px of room." -> "With the sidebar beside it, a window of 1001px leaves a page of about 689px, under the 760px step." (the description's reason and DESIGN.md's differ; make them say the same)
Wording: Autonomous decisions: "(the window width under which a page has less than the 960px step with the sidebar beside it)" -> "(DESIGN.md's reason, in the same words)"

## Notes for the Driver

- Processes: my probe servers and browsers ran inside scripts that stopped them; the background tasks ended; the
  detached base worktree was removed.

NOT VERIFIED
