# Verify CR-639

Head: 34507ea09a628514eda7f3efec1aba30362b8309

Judged at 34507ea (PR 669 head, read from `gh pr view 669 --json headRefOid`; worktree `git rev-parse HEAD` same).

## Claims

1. Items 1-5, the named tests, at 34507ea: PASS.
   Command: `uv run --locked --group dev pytest -q -p no:cacheprovider skills/chantier/scripts/cli/tests/test_web_triage.py .../test_board_running_lane.py .../test_running_batch.py .../test_board_design.py .../test_board_phone.py`
   Output: `113 passed in 16.66s`.
   test_web_triage.py has the cases the spec lists (marked, stages, pending cards and four counters, empty paused and no batch, drops table, banner cells b-quiet/b-one/b-two/b-both/b-ready/b-pending/b-ended, blocked, no-cr-yet, running/none, French).
2. Item 6, real browser (Chromium via Playwright on `chantier serve --clock`, made-up demo copy, batch-03 running, inbox CR `csv-product-import` given an `02-answers.md`, no specification), by real HTML5 drags, command `uv run --script work/verifier/capture639.py <worktree> evidence/after browser`: PASS.
   - before: `{'col': 'inbox', 'chip': None}`, lane `batch-03 · running`
   - drop on Current batch: `{'col': 'inbox', 'chip': '→ batch-03'}`, lane `batch-03 · running · 1 marked, waiting for order`
   - drop back on Inbox: `{'col': 'inbox', 'chip': None}`, lane `batch-03 · running`
   Image: evidence/after/browser-1-marked-pc.png.
3. Item 7, before (0e1b3d7, detached base) and after (34507ea) captures, laptop 1400x860 and phone 375x812, Triage with a marked CR, and Batch of a paused batch with and without CRs waiting, on Kanban (fill) and Graph tabs: CAPTURED, see before-after.md. After shows banner "batch-03 is paused 2 CRs wait for you: CR-144 (approval), CR-145 (answer)." and, with none waiting, "batch-03 is paused"; before has none; Triage after shows dots, chip "→ batch-03", "Current batch"/"Next batch"; before shows "Running batch" holding the Inbox CR with "spec written: joins soon". Look: no username or home folder in the images opened.
   Not captured: the banner with "No CR is ready" (no ready or pending CR): the render test only.
4. Item 8, gates: long gate `scenario` at 34507ea passed locally: log `work/gates/20261216-063045.log` first line `gate CR-639 branch ... head 34507ea09a628514eda7f3efec1aba30362b8309`, `$CHANTIER handoff CR-639` shows `[x] long gate passed`. The forge's check list at 34507ea: `just eval-dry-run (ubuntu-latest)` SUCCESS; the five `just check` jobs, `just scenario (ubuntu-latest)` and `eval-dry-run (windows-latest)` still IN_PROGRESS when read. Not proven yet.
5. Spec section 7, "The images of `docs/web-board/` that show Triage are retaken with `just docs-screenshots`": FAIL. `git diff --stat <base> HEAD` lists no PNG; `docs/web-board/triage-pc.png`, `triage-phone.png`, `triage-selection-phone.png` are unchanged and still show the old lane.
6. PR description as posted (claim): FAIL. The change can be seen, but the description carries no before/after captures ("No screenshot yet"); the Test plan section posts the literal placeholders `<sha7>` and every box is unchecked although proofs now exist; the `**UNVERIFIED:**` gap is left (it closes with this run's captures, to be added).

## Wording
Wording: Known gaps: "**UNVERIFIED:** the behaviour in a real browser and the before and after captures, until the Verifier has run." -> "" (remove, once captures are in Deliverables)
Wording: Test plan: "Local gates at `<sha7>`" -> "Local gates at 34507ea"
Wording: Test plan: "Evidence: before at `<sha7>`, after at `<sha7>`" -> "Evidence: before at 0e1b3d7, after at 34507ea"
Wording: Test plan: "Verified at `<sha7>`" -> "Verified at 34507ea" (after a VERIFIED)
Wording: Test plan: "CI green at `<sha7>`" -> "CI green at 34507ea" (after the forge's check list is green)
Wording: Deliverables: "No screenshot yet: they are taken before the PR is posted." -> "" (add the before/after pairs of before-after.md with captions 0e1b3d7 and 34507ea)
Wording: Internal references: "CR-639, batch-36." -> unchanged (fine)

Note, not a fault: the banner reads "batch-03 is paused 2 CRs wait for you: ..." with no separator after the bold part; the specification asks for exactly this.

NOT VERIFIED
