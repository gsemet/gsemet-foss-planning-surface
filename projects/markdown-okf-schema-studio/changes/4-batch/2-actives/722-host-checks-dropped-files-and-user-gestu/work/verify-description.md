# CR-722 description check (PR 864, as posted)

Result: VERIFIED (D1 fixed, the three Wording lines applied)
Head: d8d5c6856a85dcd51b154a221c2e05193121d848
open: none
Passed: D1; D2 to D7 carried
Wording: none.

## Judged in this pass (d8d5c685)

Posted body = `work/pr-body.md`: `gh pr view 864 --json body --jq .body | diff --strip-trailing-cr - work/pr-body.md` shows one extra trailing empty line and nothing else. `headRefOid` is d8d5c6856a85..., as is the worktree's `git rev-parse HEAD`.
Changes since the last check: `git diff --no-index work/scratch/pr-body.checked-1.md work/pr-body.md` shows four changed lines (Summary, two under Deliverables, one under Test plan) and no other.

D1: VERIFIED at d8d5c685. The Summary now reads "a disguised path (an encoded `..`) or a workspace link leading outside could make it read a Markdown file outside the workspace." The network path is gone from that sentence. The encoded `..` is proven by verify.md C2 and C5, the link by C3. The refusal of network paths, still stated under "Changes" and in the diagram, is proven by C1.

Wording lines, all applied (same diff):
- Deliverables, "For a document in a workspace folder, a dropped file is now kept only when...": applied as written.
- Deliverables, "Without the fix, a drop of such an address in a real VS Code window...": applied as written.
- Test plan, "New or changed tests: those of the fix fail on the previous code; the embedded Studio one passes on both...": applied as written. Proof: base failures in verify.md C1 to C4; the embedded Studio test on the previous code in `coder/r1-base-fail.log` line 8 (`base sources: ✔ a dropped project file stays inside the workspace folder by its real path too`), at the head in verify.md "Host matrix". The base run is the Coder's log, not run again here.

## Carried

D2 (renders), carried from d8d5c68: same head; only the text of four lines changed, no section, block or image.
D3 (look), carried from d8d5c68: same two image URLs, not opened again.
D4 (diff), carried from d8d5c68: same head; no delivered change added to or removed from the text.
D5 (`..drafts` and shared callers), carried from d8d5c68: that text is unchanged.
D6 (gates, CI), carried from d8d5c68: head not moved, the "CI green" and "Local gates" lines unchanged.
D7 (boxes), carried from d8d5c68: the same six boxes are checked.

The base branch has moved since; not part of this pass.
