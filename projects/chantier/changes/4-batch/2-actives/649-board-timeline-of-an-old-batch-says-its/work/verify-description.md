# CR-649 description pass (PR 681 at daadf41df99bc1901b2f1bfe8b57239303037248)

Verdict: VERIFIED

Body read again from `gh pr view 681 --json body,headRefOid`; headRefOid = daadf41df99bc1901b2f1bfe8b57239303037248 (the head did not move).

## Failed item of the last pass
- Impacts clause on the lead's counts: removed. Impacts now holds two bullets (running batch lanes and colours; batches 17 to 35 not rewritten), both backed by verify.md as in the earlier pass.
- The claim sits in Known gaps as `**UNVERIFIED:** the lead's started/returned counts on a running batch were not measured; they follow from the single lanes.` The gap is stated, not hidden.

## Wording lines from the last pass
- Review line now reads "Review: approved at `5a5d76b` (committed as `daadf41`; the earlier round at `90de810`)": applied.
- Evidence line now reads "(the first five images at `5a5d76b`, the closed Gantt at `daadf41`, after the labels fix)": applied.

## Nothing else broke
- Sections, fold (`<details>`), Internal references (CR-649, batch-36 only) unchanged.
- Six images still present, all https user-attachments URLs, captions unchanged (images already looked at in the earlier pass, none new or changed).
- No STALE mark, no unproven stated fact left, Test plan boxes unchanged and proven as before.

Wording: 0
