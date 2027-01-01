# CR-701 verification

Result: VERIFIED (C1-C8 proved; C9 is the Driver's, not judged here)
Head: c4cce63beb92dcf6adadef8c7b509594df62a7ca
open: C9 local Windows long gate UNVERIFIED (see C9)

## Claims (all judged at c4cce63beb92dcf6adadef8c7b509594df62a7ca)

Targeted runs (R1, R2), not the suite: asked by the brief, and the only way to show the new tests
fail on the base. R1, at the head: `uv run --locked --group dev pytest -q -p no:cacheprovider
test_board_dashboard.py test_board_dashboard_all.py test_dashboard_share_web.py` -> `44 passed in
22.54s`. R2: the same head test files copied into a detached checkout of e7160890, its package
imported (`chantier.__file__` under that checkout) -> `12 failed, 32 passed`: every new test fails,
`test_the_other_charts_read_as_before` passes.

C1: proved. R1 `test_the_orchestration_share_is_each_record_s_own_and_weighted_by_cost_over_the_range` passes (values [30, 33, 10], floors, covered 3, headline 28 where the plain mean is 24); fails in R2.

C2: proved. R1 `test_a_record_without_a_usable_share_...` passes for no shares, pct null, wrong type, no chief, no cost, cost zero (null, not covered; a recorded 0 stays 0; headline null with none); all six fail in R2.

C3: proved. R1 `test_all_projects_weights_a_shared_batch_s_orchestration_share_by_cost` passes (25 not 30, floor when one is, single project's own value, 30.5 -> 31); fails in R2.

C4: proved. The C1 test then changes every record's `chief` share to 55/floor and asserts the same answer; passes in R1.

C5: proved. R1 `test_dashboard_share_web.py` (Node v24.22.2) passes in en and fr: title, headline, "at least" on a floor only, cut line and "no figure", the few-batches line; the four tile tests fail in R2. Real records render in both languages: `verifier/probe-output.txt`.

C6: proved. `verifier/probe.py` renders e7160890's and c4cce63's web client on the same answers over the real records, ranges 10, 20, all, en and fr: `per-cr same=True spend same=True tiles base=2 head=3` on all six (whole tile markup, "by model" view).

C7: proved, read only (`Repo.find(readonly=True)`, the board's history reader, `dashboard_page.answer`): 36 closed records, `covered 3 headline 30 floor True`; points batch-35 30 floor, batch-36 33 floor, batch-37 28 not a floor; batch-34 and earlier none. Rendered: "at least 30 %", "Foreman + CR Drivers · 3 of 10 batches", readings "at least 30 %", "at least 33 %", "28 %" (`verifier/probe-output.txt`). No batch closed after batch-37 yet.

C8: proved. `verifier/shots.py` (the project's screenshot script, made-up closed records with shares in its temporary demo copy) at e7160890 and c4cce63; pairs in `verifier/evidence/before-after.md`. Phone: page overflow 0, tile from x=12 to x=363 of 375, no inner overflow.
Look, all eight images opened: before shows two tiles then the ranking; after adds the tile between "Spend per batch" and the ranking (cut at batch 2 on shop-api, four points on All projects), legible, fits the phone. No username or home folder; the only path shown is `/home/demo...`.

C9: UNVERIFIED in part, the Driver's to close. `gh pr checks 763` at head c4cce63: check ubuntu, check windows 1/2 and 2/2, eval-dry-run ubuntu and windows, scenario ubuntu: all pass. The local Windows long gate did not pass at this head: `work/gates/20261228-183755.log`, first line `gate CR-701 branch ... head c4cce63beb92dcf6adadef8c7b509594df62a7ca`, last `result: FAIL just scenario (exit 1) at c4cce63`. Not run again here, as the brief says.

## Notes

- `$CHANTIER` was used for `help` and `verdict` only. The base checkout under `work/scratch/b` was removed. No board or background task left: the screenshot script stops the server it starts.
