# CR-753 verification: VERIFIED (the clip, C9 and C10, not judged)

Head: e247771b227b6f59e39499fe3a3d04e8b27ae120

VERIFIED covers C1 to C8 and C11 to C14.
UNVERIFIED C9, C10: the clip is not made (it waits for a granted round); not part of this pass.
Failed claims: none. Closed since b6c4dc6: C8 (PR CI green).
Not to be marked ready or merged as a whole CR on this verdict: the clip and its GIF are still owed,
and adding them moves the head, so a new pass is needed.

## Scope of the run

- Third pass. PR 914, draft, mergeable, head `e247771b227b6f59e39499fe3a3d04e8b27ae120`, base `main` at
  `f14a3f469e56a3bf2b0335653e224a49756afa5c`. Two commits: `3e3bf59a6` and `e247771b2`; CR-751's left.
- Delta since b6c4dc6 (`git range-diff`): the rebase onto a newer main (PlantUML element comments,
  dependency updates), one adaptation (a field only on a Mermaid diagram of the document), its tests and
  wording. The planner and the session handler are as before.
- Run here at this head (`compile`, `bundle`, `bundle:web-host`, `STUDIO_REQUIRE_CHROMIUM=1`): core
  `diagramTextEdit` 9/9, page `diagramTextEditInChromium` 9/9, one probe (`plantuml.cjs`). Nothing else.
  No local VS Code window, no background task. `git status` clean after.
- Gate: `work/check.log` `check: passed`, with the note `before first push at e247771: just check: pass`.
- Logs and probe: `work/scratch/verifier3/`. Previous report kept there as `verify-b6c4dc6.md`.

## Claims

C1 VERIFIED (e247771). Core `diagramTextEdit` 9/9, the three "every written form" tests included
(`test-core.log`). The nine-type probe `verifier2/types.cjs`: carried from b6c4dc6, planner unchanged.

C2 VERIFIED (e247771). Core "CR 753 C2" tests pass here; CI `visual` (job 163982252744, success):
`CR 753 C2 C13: Mermaid draws the typed text, and keeps the order of the boxes`. The 92-text probe
(2277 drawn, 0 wrong) is carried from b6c4dc6: planner unchanged, Mermaid path untouched.

C3 VERIFIED (e247771). Core "CR 753 C3: what cannot be written leaves the document as it is" passes; it
now also refuses every PlantUML element as out of date. `order.cjs` and `edges2.cjs`: carried from
b6c4dc6, planner unchanged.

C4 VERIFIED (e247771). Page 9/9 here (`test-page.log`): open with the bare label, Enter, Escape, press
outside, refusals, no field on an out-of-date drawing, readable reason. Contrast and after-save probes:
carried from b6c4dc6.

C5 VERIFIED (e247771). The five "CR 753 C5" page tests pass here. PlantUML case, `plantuml.cjs` on one
document with a Mermaid and a PlantUML diagram, exit 0, `page errors 0`:
- double-click on a PlantUML box, and on an arrow label: `field false`, `comment 1`, `changes 0`;
- **Comment** pressed: `textareas 1` (the comment box opens); Escape closes it;
- double-click on the Mermaid box: `field true`, value `Request`; after Escape, a double-click on
  another PlantUML box: `field false`, `comment 1`.

Pick still works on the existing surfaces: CI `visual` at this head, 256 pass, 0 fail; real VS Code
`comment-diagram-pick` and `comment-plantuml` passed (job 163982268468).

C6 VERIFIED (e247771). CI `static-unit` (job 163982111365, success): `check: unit passed`, which holds
`test/session/diagramTextEdit.test.ts`. Handler and test as at b6c4dc6 (range-diff).

C7 VERIFIED (e247771). Run 52963627496, job `integration (2)` (163982268468), success:
`passed: real-input/diagram-text-edit (3731 ms)`.

C8 VERIFIED (e247771).
- `requirements-lint` passed: `check.log`, and PR job `static` (163982111169).
- `just check` passed: `check.log` and the Driver's note at this SHA.
- PR CI run 52963581776, same commit: every job success or skipped (`checks`, `static*`, `security`,
  `embed`, `visual` to `visual-4`, `equality (1)` to `(4)`, `viewer-graph`, `report`).
- Real VS Code jobs run on the branch: run 52963627496 (`workflow_dispatch`, same SHA), finished. All
  `acceptance` shards, `integration (2)` and `(3)`, `stress (2)` and `perf` succeeded. Two jobs are red
  (below), with `report` and `checks` after them. Judged not this CR's.

C9 UNVERIFIED. No clip: `docs/demo-video/clips/` has no clip for this change. Not part of this pass.

C10 UNVERIFIED. Same reason. `docs/user/mermaid.md` has its section, without the GIF the specification
asks for.

C11 VERIFIED (e247771). Page test `CR 753 C11 C12` passes here (shown, thread, covering popover, hidden,
off).

C12 VERIFIED (e247771). Same test; `grep -rn "Edit text" src` finds nothing.

C13 VERIFIED (e247771). Core `CR 753 C1 C13` tests and page `CR 753 C4 C13` pass here; CI `visual`
`CR 753 C2 C13`.

C14 VERIFIED (e247771). Core "CR 753 C14" tests (2) pass here; the session test "one write, its own undo
step" is in CI `static-unit`.

## The two red jobs of the heavy run

Neither was re-run (project rule: a flake is fixed, not retried). Both are judged timing faults that
this CR does not cause. This is a judgement from the logs, not a proof of cause.

- `integration (1)` (163982268459): `comment-anchors`, "Timed out waiting for the document to be saved",
  after Ctrl+S in `keepsThreadsOnTheirText`.
  - Its document has no diagram. The CR's page listeners act on diagrams and on its own field only, with
    no key listener on the document.
  - The `File Modified Since` save errors of the log belong to an earlier step (`comments-*/review.md`).
  - Green on this branch at b6c4dc6 (run 52945413127).
  - The same scenario fails without this CR, at another wait ("the undo to restore the buffer"): main at
    f14a3f469 (run 52957190884, attempt 1, job 163961094986) and the CR-733 branch (job 162647072021).
    I found no earlier failure at the save wait itself.
  - Filed in the inbox: `fix-two-flaky-integration-tests` (names the undo wait; add the save wait).
- `stress (1)` (163982268389): `find-in-preview`, round 3 of 11, `locator.getAttribute: Frame was
  detached`.
  - The same error on 2026-12-29, before this CR, on the CR-733 branch at 1258c04e2 (run 52566495965,
    job 162647072216, round 1 of 11).
  - Green on this branch at b6c4dc6. `stress` is not part of the required `checks` job.
  - Not in that inbox item: it should be added.

## Images

One new image, opened: `verifier/evidence/after-plantuml-dblclick.png` (double-click on the PlantUML box
`Square`: outline and **Comment**, no field). Made-up document, no user name, no home folder. The other
images are as in the earlier passes and were not opened again.

## Security

No security finding. PR `security` job (163982111587) succeeded.
