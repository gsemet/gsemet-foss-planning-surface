Head: 0e1b3d737cfd7a5d050358437414a321b40a8bad

# CR-636 verification at 0e1b3d7

1. Stamp tests cover the spec table at 0e1b3d7: `pytest tests/test_cost_shares_web.py tests/test_board_design.py -q` -> `69 passed`. Parametrized cases in the diff: ended (merged, done, cancelled, abandoned) green; all cancelled green; pending (no figures) green; one `ready` red; no CR red; running all merged red; closed none; French "PRÊT À CLORE" with no "PAS FINI". Each asserts the other stamp's words are absent.
2. They fail on the base: new test file copied into a detached worktree at 03d375f, `pytest test_cost_shares_web.py` -> `5 failed, 26 passed` (ended, cancelled, pending, French, CSS variant); the red/none rows pass, as they are unchanged.
3. CSS test (`test_the_stamp_variant_is_green_and_the_base_stamp_stays_red`) passes at head (in the 69); diff of costs-stamp.css: `.to-close` sets only border-color and color to `var(--ok-ink)`; no new token.
4. Screenshots by the real flow: see verifier/before-after.md. After (0e1b3d7) the paused batch with all CRs ended shows the green stamp, whole inside the ticket, laptop and phone, and in the copied PNG; the before (03d375f) is red. Control: paused with open CRs stays red at head. Images looked at: no username or home folder.
5. Docs: DESIGN.md "Protected features" and docs/web-board.md name both stamps and when each shows (diff checked).
6. Gates: `gh pr checks 665` at 0e1b3d7: all 8 jobs pass (check x5, eval-dry-run x2, scenario ubuntu); long gate scenario local: `result: pass at 0e1b3d737cfd7a5d050358437414a321b40a8bad` (log 20261215-234743.log, `handoff CR-636`). Head of PR = 0e1b3d737cfd.

PR description (as posted):
- Failed: "Known gaps: **UNVERIFIED:** screenshots of the green stamp (laptop, phone, copied image) are not yet taken." The description carries an UNVERIFIED claim and no images, while the project's screenshots rule asks a visible change's PR to carry its before and after in Deliverables. The pairs now exist (verifier/evidence/, before-after.md): the Driver attaches them (SHAs 03d375f, 0e1b3d7), removes the gap.
- Wording: Known gaps: "- **UNVERIFIED:** screenshots of the green stamp (laptop, phone, copied image) are not yet taken." -> ""
- Wording: Deliverables: "" -> "Before (03d375f) and after (0e1b3d7) of the Costs page on a paused batch whose CRs have all ended, laptop and phone, and of the copied image"

NOT VERIFIED
