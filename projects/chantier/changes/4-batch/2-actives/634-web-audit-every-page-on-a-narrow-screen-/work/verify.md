# Verify CR-634 at 368b450

Head: 368b450b903fada603bf5569a4ddb4cdb04bca1c

Base for before: 4933875 (detached worktree at a short path, removed after). Notes and scripts in `verifier/`
(this pass: `verifier/r4/` reports and logs, `verifier/scratch/r4/` raw pictures); pairs in `verifier/evidence/`
with `before-after.md`. Previous pass: NOT VERIFIED at 47e88bb (F1 French by-eye gap, F2 no pictures comment, F3 Home id).

## Claims proved (judged at 368b450 unless carried)

1. Gates, 368b450. `chantier handoff CR-634`: long gate scenario pass; gate log first line
   `gate CR-634 branch chantier/batch-36/cr-634-... head 368b450b903fada603bf5569a4ddb4cdb04bca1c`, last line
   `result: pass at 368b450b903fada603bf5569a4ddb4cdb04bca1c` (work/gates/20261215-215054.log). `gh pr checks 664`:
   just check (macos 1/2, 2/2, ubuntu, windows 1/2, 2/2), eval-dry-run (ubuntu, windows), scenario (ubuntu): 8 of 8 pass.
   Review: `chantier log CR-634`: "r3 approved at 47e88bb9, committed as 368b450b". Pass.
2. F3 re-proved (Home id whole). `uv run --script verifier/scratch/home830.py scripts <out> 830,900` at head: no CR id
   taller than 30px (the probe prints `[]` for 830 and 900); pictures `evidence/home-w830-recent-after.png`,
   `home-w900-recent-after.png` (Recent activity, All projects, sidebar shown): "CR-144" .. "CR-141" whole on one
   line in every row at 830 and 900; full pages `home-w830-after.png`, `home-w900-after.png`; base
   `home-w830-before.png`, `home-w900-before.png` show "CR-" over "144". Pass.
3. Evidence 2, 3, 5, 6, the measure at head, `uv run --script scripts/web_narrow_audit.py` (logs `verifier/r4/*.log`):
   - `--widths 375,600,760,830,900,1000,1100 --lang en`: "217 page and width pairs measured, 0 with a defect", exit 0.
   - same `--lang fr`: "217 page and width pairs measured, 0 with a defect", exit 0.
   - `--widths 761,830,900,1000,1100 --hide-sidebar --lang en`: "145 page and width pairs measured, 0 with a defect", exit 0.
   The 1000px threshold is in all three. The measure now also fails on a CR id or figure broken over two lines
   (diff 47e88bb..HEAD of `scripts/web_narrow_audit.py`). Pass.
4. Evidence 3, the base: carried from 47e88bb: `--checkout <base> --widths 830 --lang en` gave "8 with a defect"
   (`verifier/base-en-830.md`); the script gained only the split check since (diff above), so the base result stands.
5. Evidence 4, Costs at 830, re-run at head: `verifier/scratch/costs830.py scripts <out> 830`: main area 248..830; both
   Recompute 359..478 and 408..527, "Copy as image" 537..661, "by model" 639..716 and "by role" 716..778, six
   figure cards 280..798: all inside; the switch click moved "by model" -> "by role"; copy and recompute enabled,
   recompute click left the page whole. Pass.
6. Evidence 7, 1400px, `docs_screenshots.py --out` default run, base vs head (`verifier/scratch/cmp.py`, result in
   `verifier/scratch/r4/cmp-d.txt`): 35 files each, same list; of 17 `-pc.png` (1400x860) 14 are pixel-identical;
   the three that differ (`home-pc`, `writer-pc`, `costs-pc`) differ only where the base broke a CR id over two lines
   ("CR-" over "141", "CR-" over "33") and the head keeps it whole (crops `evidence/home-pc-id-*.png`,
   `costs-pc-id-*.png`, each looked at). That is the CR's own fix of the id defect, reaching 1400 too; nothing else
   moved. Pass, with a Wording on the description ("meant to look as before").
7. Evidence 9 / plan 6, DESIGN.md vs code: carried from 47e88bb: the diff 47e88bb..HEAD touches no DESIGN.md, no
   `page-width.js`, no shell, sidebar, crumbs or step rule (only `costs.css`, `dashboard.css`, `home.css`,
   `costs-history.js`, the audit script: `git diff 47e88bb..HEAD --stat`), so the step and threshold agreement
   (116 passed on the layout tests) stands.
8. Dashboard ids. The demo Dashboard has no ranked table (probe: 0 `.dash td b`), so no picture can show it. A
   synthetic row, `<table style="width:30px"><td><b>CR-144</b> a long title...` injected in `.dash` at head, 830px
   (`verifier/scratch/dash830.py`): one client rect, `white-space: nowrap`. The rule works; the real table is not
   drawn by the demo (a gap, see Wording: Known gaps).
9. Pairs (`evidence/before-after.md`): Home 830 and 900, Costs 830 and 900, History 830, Batch 830, Triage 830,
   Triage selection 830, Project Home 830, Configuration 830 and 375, Triage selection 375, Costs 375, Home 375, 1400
   id crops. The pairs not re-taken (Project Home, Configuration, Triage selection) are from 47e88bb and the files
   they show are unchanged since. Batch 830 and Triage 830 show the narrow layouts of DESIGN.md ("hide secondary
   detail": the figure cards lose their second line, Triage columns swipe): by design, same as at 47e88bb.
10. The look. Every picture kept in `verifier/evidence/` opened as an image: made-up paths only (`/home/demo/...`,
    `-home-demo-tmp-surface`), no user name, no home folder. Not looked at, not kept: none.
11. Description (`work/pr-body.md`, judged; the forge still holds the old one, to be replaced by it): renders (sections,
    fold, no image link); its Deliverables match the diff at the head (page container, scrolling `.main`, per-page
    fixes, menu threshold, the two scripts, DESIGN/docs, tests; the id rules are in the CR-id bullet); its Known
    gaps hold the French language button; the old UNVERIFIED line is gone; every stated fact is proved above or
    in the gates; Autonomous and Human decisions match the spec's. Only Wording below.

## Failed

None.

## Wording

Wording: Test plan: "- [ ] New or changed tests (they fail on the previous code)" -> "- [x] New or changed tests (they fail on the previous code)" (only if the Driver's record proves it; `tests/test_board_layout_steps.py` is new in the diff)
Wording: Test plan: "- [ ] Local gates at `<sha7>`: none yet" -> "- [x] Local gates at `368b450`: long gate scenario pass (Windows)"
Wording: Test plan: "- [ ] Evidence: before at `<sha7>`, after at `<sha7>`" -> "- [x] Evidence: before at `4933875`, after at `368b450`"
Wording: Test plan: "- [ ] Review: approved at `<sha7>`" -> "- [x] Review: approved at `47e88bb`, committed as `368b450`"
Wording: Test plan: "- [ ] Verified at `<sha7>`" -> "- [x] Verified at `368b450`"
Wording: Test plan: "- [ ] CI green at `<sha7>`" -> "- [x] CI green at `368b450`"
Wording: Blast radius: "A window of 1400px is meant to look as before." -> "A window of 1400px looks as before, but for a CR id that the board broke over two lines in Home's feed and Costs' tables and now keeps whole."
Wording: Known gaps: "" -> "- The Dashboard's ranked table of a project with closed batches is not drawn by the demo, so its CR ids kept whole by a rule were checked on a made-up row only."
Wording: Deliverables: "Before and after pictures are attached below." -> "Before and after pictures: in the comment below this description (post the pairs of `before-after.md` before the ask)."
Wording: Human decisions: "Widths 375, 600, 760, 900 and 1100px." -> "Widths 375, 600, 760, 830, 900 and 1100px (the audit also measured 1000px, the menu threshold)."

## Notes for the Driver

- Post the description (`pr-body.md` with the Wording applied) and a comment with the pairs of
  `verifier/evidence/before-after.md` (the files are in `verifier/evidence/`, each looked at: no user name, no home folder).
- Processes: my probe servers and browsers ran inside scripts that stopped them; no background task of mine runs;
  the detached base worktree was removed (`git worktree list` no longer names it).

VERIFIED
