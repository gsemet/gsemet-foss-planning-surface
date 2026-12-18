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

---
## Short description pass at 0e1b3d737cfd7a5d050358437414a321b40a8bad (PR body re-read from the forge)

Head: 0e1b3d737cfd7a5d050358437414a321b40a8bad (PR headRefOid equal)

- UNVERIFIED gap: gone from the body. Pass.
- Images: the six user-attachments images downloaded and compared by sha256 with verifier/evidence (before-ended, after-ended: costs-open-pc, costs-open-phone, copy-pc): all six identical to mine (e.g. 3bc08848b1a5, 85b85546be23, 80355bb334f1, 45c7e96d4f8f, 9f7fd4f17654, 8bfee294bb9b); same views, already looked at: no username or home folder. Pass. The description's "copied image" shows laptop width only; fine.
- Deliverables, Changes, Impacts: match the diff 03d375f..0e1b3d7 (8 files, as listed) and claims 1-5 above. Pass.
- Review box: log has "r1 approved at 0e1b3d7 (carried from 817571b, rebases left the patch unchanged)". Pass.
- CI box: gh pr checks 665: 8 jobs pass. Long gate: pass at 0e1b3d7. Pass.
- FAILED: "`just check-changed` (361 passed, release notes ok)": the log shows only "before first push at 0e1b3d7: just check-changed: pass"; no record of the figure 361 or of "release notes ok" (only the body's own text). A stated fact with no proof.
- Wording: Test plan: "`just check-changed` (361 passed, release notes ok)" -> "`just check-changed` (pass)"  [or record the output in the CR's notes]

NOT VERIFIED

---
## Short description pass 2 at 0e1b3d737cfd7a5d050358437414a321b40a8bad (PR body re-read: `gh pr view 665`, headRefOid equal)

Head: 0e1b3d737cfd7a5d050358437414a321b40a8bad

- The earlier failure is fixed: the body now says "`just check-changed` (pass)"; the log has "before first push at 0e1b3d7: just check-changed: pass". Pass.
- "5 of them fail on the base": claim 2 above (`5 failed, 26 passed` at 03d375f). Pass.
- Review box: log "r1 approved at 0e1b3d7 (carried from 817571b ...)". Pass. CI box: 8 jobs pass at 0e1b3d7 (log note). Long gate: pass at 0e1b3d7 (log, gate result). Pass.
- Evidence box: images identical to verifier/evidence (pass 1). Changes list matches the 8-file diff. Pass.
- Wording: Autonomous decisions: "None." -> ""

VERIFIED
