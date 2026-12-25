# CR-678 description pass, PR 725: VERIFIED
Head: 44914f4c6ff8786d3a0d55ee07a23fe6435034f0
Checked: the title and body as posted on the forge (open, draft, base main)
open: none; 2 wording points (heading "Wording")

## Render and images, judged at 44914f4
- `gh api repos/gsemet/chantier/pulls/725` (body_html): 10 h2, 1 `details` fold, 1 table of 11 rows, 20 images, 6 checkboxes; no empty section.
- `work/scratch/desc_images.py`: the 20 images download, and each is byte-identical (sha256) to the PNG of `work/verifier/evidence` that its alt text names (before/after, English/French): 20 distinct matches. Unchanged since the full pass opened them and found no username or home folder (`verify.md` C12), so not opened again. The text of the body holds no path of this machine.

## Against the diff and the proofs
- `gh pr view 725`: head 44914f4c, the verified head; no `STALE` mark. `git diff ed0efd8 44914f4c`: each listed deliverable and change is there; no `issue:` line in the CR folder.
- CI green: `gh pr checks 725`: check x3, eval-dry-run x2, scenario, all pass.
- Review and verdict boxes: `log CR-678`: "r4 approved at 3e5aa98, committed as 44914f4c"; verdict VERIFIED at 44914f4c. `just mod`: "before first push at 44914f4: just mod: pass (137/137)".
- Sizes: references 730,953 to 739,127 bytes (`verify.md` C13); brief budgets 8,200 to 8,300 and 11,100 to 11,300 (`git diff ed0efd8 44914f4c -- .../tests/test_brief_bytes.py`).
- "New or changed tests (they fail on the previous code)": `verify.md` held no run on the base, proved here. `work/scratch/base_tests.py` (the head's three test files on a `git archive` of ed0efd8, `chantier` imported from that export): `test_order_handover.py` and `test_order_handover_records.py` exit 2 on `ImportError: cannot import name 'orders_handover'`; `test_a_handed_over_cr_asks_the_user_nothing` exit 1 (`1 CR waits for you: CR-1 (approval, answer).`). The scenario's handover case calls the order the base does not have.
- "writes no git history": `commands/orders_handover.py` runs only `git rev-parse` and `git log` (diff read).
- Gate waiver dropped at a return: `orders_handover.give_back` (diff read) and `test_the_slot_is_freed_...[parallel-blocked-O-1-False]`, in CI's passed `just check`.
- Waits in Chantier Web: `semantics.js` `shownWaits` and `test_a_handed_over_cr_asks_the_user_nothing` (pipeline stays, approval and answer left out).
- Pane gap: `work/scratch/probe_desc.py` at 44914f4, part A: a returned CR given an `answer` wait keeps `blocked: returned: order O-2`, and `status` says `waits for the user | waits: answer`. `hooks/register.tsx` `isWaiting` leaves out that prefix; `board/needs.py` `_waits` and `semantics.js` `givenBack` count the open wait.
- Study gap: same probe, part B, on a prepared record: `order handover` exit 0, `order return` exit 0, `take` exit 2 (`is a study, and a batch runs no study`), `order drop` exit 0.
- `cr-handover` page: its text (diff read) says nothing of the waits `order return` clears.
- Timing race: `evidence/long-gate-42386ad-repro.txt` (the same swap at the head and on the base of that time, with a delayed record); `work/gates/20261224-171858.log` (`gates` 178/179, E2) then `20261224-183431.log` (`gates` 179/179). `git diff --stat 2b48d4b5 ed0efd8` touches neither `gate.py` nor `gate_lock.py`.
- Long gate: `log CR-678`: local `scenario` pass at d6ad733 only; CI `scenario` pass at 44914f4.
- Known gaps: C9 and the linked environment, the two `UNVERIFIED` of `verify.md`, are there, as is its "Noted" `met` line. No failed claim was accepted.

## Wording
Wording: Known gaps: "The pane does not read waits" -> "Chantier Pane, the in-session board, does not read waits"
Wording: Known gaps: "it failed once here and passed on the next run" -> "its check failed once here with the order this race gives (cause inferred, that run's workspace is gone) and passed on the next run"
