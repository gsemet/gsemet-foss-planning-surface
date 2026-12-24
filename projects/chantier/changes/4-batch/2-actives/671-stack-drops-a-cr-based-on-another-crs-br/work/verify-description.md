# CR-671 description check, PR 718
Result: NOT VERIFIED (one item: the Review box names SHAs that no Driver's note of an approved pass records)
Head: 1e52a7c583e40235d19aed215d2706605ac79771
failed: Review box: no approved-pass note at 46a4422 or 1e52a7c
open: the Review box item

## Failed
- Posted: "Review: approved, committed as `46a4422`; the later move of the refusal to its own module approved, committed as `1e52a7c`".
- `chantier log CR-671` has these approvals only: `r3 inspector approved at 19ec4d0d...`, `r3 approved at 19ec4d0, committed as f214b49a`, `r4 inspector approved at 2996046178f2...`, `move f214b49..fcb339c (restack) inspector approved at fcb339c6ddef...`. No note names 46a4422 or 1e52a7c (no `committed as`, no `carried from`): the card refuses the box.
- The substance holds: `git range-diff 030746f8..fcb339c6 eb06a9e0..1e52a7c5` shows both commits `=` (29960461 = 46a4422a, fcb339c6 = 1e52a7c5); `git patch-id --stable` gives 28838e54da70 for both 030746f8..29960461 and eb06a9e0..46a4422a.
- Fix, no body or code change needed: a Driver's note recording the carry, e.g. `46a4422 carried from 2996046, 1e52a7c carried from fcb339c: clean rebase, identical patches`.

## The rest, against the copy of the last check (pr-body.checked-1.md), holds
- As posted: `gh pr view 718 --json body` differs from `work/pr-body.md` by one trailing empty line; head 1e52a7c; `bodyHTML` renders headings, one `<details>` fold, six checked boxes; no image.
- Diff: the `foreign_head.py` bullet matches `git show 1e52a7c5`. The four earlier wording points are applied.
- Times: `scenario/results/`: 693.8 s last (also `verify.md`), 594.6 s, 601.5 s, 718.9 s earlier; 863.5 s unfixed.
- No macOS check: `gh pr checks 718` lists none; commit 226aac3a, below this branch, moved the macOS jobs to `.github/workflows/macos.yml`.
- `gh pr checks 718`: all 6 pass at 1e52a7c. Verified box: `verify.md` at 1e52a7c. Local gates box: AGENTS.md. Evidence box: `evidence/scenario-before.md`, `scenario-after.md`.

## Wording
Wording: Test plan: "carried from the pass before the restack" -> "carried from the pass before the restack, the later commits touching no reminder or watcher file"
