Head: 77d217243d7f280dcdee1f265da9e1e253454232

# CR-638 re-verification at 77d2172 (PR 674, draft, base: CR-642's branch c1e22aeb)

Round 1 report (NOT VERIFIED at df1cebc): `work/verifier/verify-r1-df1cebc.md`. Method as then: the real board on a temporary copy of `docs/demo/` outside the live planning folder, Chromium at 1400 px and 375 px, fixed clock 2026-06-18T10:30Z, probes `work/verifier/probe.py`, `probe2.py`, `probe4.py` (probe3 with width and limit arguments); outputs in `work/verifier/evidence/r2/`. Each script stops its own board; no process of mine runs.

## Round 1 failures, re-judged at 77d2172

F1 (text of a box wider than the window stays in view): HOLDS.
  Command: `uv run --script work/verifier/probe4.py <worktree> 1400 3` and `... 375 3` (mutated demo with a folded pause, `order slots 2/0/4`, `surface.slots: 3`, zoom max, scroll 0..1 in steps of 1 %, every box wider than the window, text required to lie inside the view whenever the box shows at least text width + 12 px).
  Output (`evidence/r2/probe4-1400.out`, `probe4-375.out`): `WIDE BOXES: rows 126 not in view []` (1400 px), `rows 229 not in view []` (375 px); boxes seen include Project `4/?`, Surface `4/3`, `2/3`, and at 375 px twelve boxes of both lines. `LABELS [[0,[5,5],[25]],[0.5,[5,5],[5]],[1,[5,5],[5]]]`: both slot labels stick at 5 px like the lane head while scrolling. Round 1 had `False` at 0.28..0.60 (probe3).
  Same at zoom max with no Surface line: `evidence/r2/probe3.out` (1400 px, limit none): every row `True`.
  (probe2's own "wide boxes text in view ... False" lines are its old, scroll-blind check of boxes not in the view at that scroll; probe4 is the scroll-aware one.)
F2 (a box wider than its stretch): HOLDS for what the spec says (no 2 px floor). CSS now `border: 0` + `box-shadow: inset`, `.slot` `box-sizing: border-box`; `evidence/r2/probe3.out` zoom min: the sub-pixel stretch `3/2 09:20 -> 09:20` renders x 374..374.5 (`--w: 0.5px`), round 1: 374..376. Residual, not a visible defect: probe2 still lists `boxes overlap in project: 655.5 > 655.390625` (zoom min) and `3241.6875 > 3241.59375` (zoom max, all scroll positions, 1400 and 375 px): 0.09-0.1 px, the 0.1 px rounding of `--x`/`--w` in `pos()` (`num()`), on the stretch of under 1 minute only. Noted for the Driver, not held against the CR.
F3 (docs picture retaken): HOLDS. `git diff origin/chantier/batch-36/cr-642-...-a-..HEAD --stat` lists `docs/chantier-web/batch-timeline-pc.png | Bin 215489 -> 212580 bytes`; `cmp docs/chantier-web/batch-timeline-pc.png work/shots/after/batch-timeline-pc.png` -> `IDENTICAL` (my capture at 77d2172). Opened as an image: shows Project slots line, no user name, no home folder.
F4 (`web_narrow_audit.py`, screenshots): HOLDS.
  Commands (head, and the detached base worktree at c1e22aeb, since removed): `uv run --script scripts/web_narrow_audit.py --checkout <tree> --views batch-timeline --widths 375,600,760,900,1100 --lang en --report <file>`. Both exit 0, `5 page and width pairs measured, 0 with a defect`; `diff evidence/r2/audit-head.md evidence/r2/audit-base.md` -> identical tables (no defect, none new).
  Screenshots by `uv run --script scripts/docs_screenshots.py --checkout <tree> --out <dir> --views batch-timeline`: `work/shots/before/` (base c1e22aeb) and `work/shots/after/` (head 77d2172), each `batch-timeline-pc.png` (1400x860) and `batch-timeline-phone.png` (375x812). Both lines: `work/shots/both-lines-pc.png`, `both-lines-phone.png` (from `probe.py`, temporary demo copy, `surface.slots: 3`; Project `3/4 · held back`, Surface `5/3`, `4/3` and `3/3 · full: 1 in other projects` orange, four legend entries). All six opened as images: no user name (`gaeta`), no home folder path; the pages show the made-up demo only.

## The rest of the spec, still holding at 77d2172

1. Tests: `uv run --no-sync --project skills/chantier/scripts/cli python -m pytest tests/test_board_timeline_slots_web.py tests/test_board_timeline_web.py tests/test_board_design.py tests/test_board_times.py -q` -> `85 passed in 4.17s`.
2. Order, no overlap of lines/lead/lanes, rail y = fork/join cy, first lane below lead, zoom min and max, scroll 0/.33/.66/1, folded pause, 1400 and 375 px: probe2 at head with limit none and 3 (`evidence/r2/limnone.out`, `lim3.out`): the only `problems` entry is the 0.1 px item above; `mut-narrow zoom-min ... []`.
3. Project line only with no surface limit, Surface line and orange `cap` boxes, `held back`, legend four entries with the limit (`evidence/r2/both.out`: `('3/4 · held back','some')`, `('5/3 · full: 2 in other projects','cap')`; the plain `full` Surface box where the project is full, docs-portal). Unchanged code paths from round 1 (diff since df1cebc: only `batch-timeline-slots.css`, `DESIGN.md` line, docs PNG).
4. `x/?` with its tooltip, `readout on hover: Project slots · 2/? · the total was not recorded · 08:05 -> 08:09 · 3 min`, `arrow navigation visited classes: ['blk|', 'lhead|']`, closed batch: usual note and no slot line, empty batch: no line (`limnone.out`).

## Gates at the head

- Long gate at 77d2172: running (`work/gates/20261216-144800.log`, first line `gate CR-638 branch ... head 77d217243d7f280dcdee1f265da9e1e253454232`, last line `waiting for the long gate of CR-642 pid 41148`): no pass yet. The pass in `handoff CR-638` is at df1cebc, behind the head.
- CI at 77d2172 (`gh pr checks 674`): `just eval-dry-run (ubuntu-latest)` pass 3m39s; the five `just check` jobs, `just scenario (ubuntu-latest)` and `just eval-dry-run (windows-latest)` pending.

## Claims that FAIL

F5. PR description as posted on the forge, at 77d2172:
  - an `**UNVERIFIED:**` gap is left ("zoom and a folded pause with the lines drawn, and `web_narrow_audit.py`"): proved above;
  - the Test plan keeps `<sha7>` placeholders on every line and all boxes unchecked;
  - "Screenshots ... are attached by the verifier" with none attached: the images are in `work/shots/` (before, after, both-lines) for the Driver to attach and caption with SHAs `c1e22ae` and `77d2172`; the both-lines caption must say the Surface data is prepared (a temporary demo copy with `surface.slots: 3`);
  - "Not drawn today: no server gives this data yet" is untrue on this base: the Surface data and the `surface.slots` setting come from the PR below.

## Wording
- Wording: Deliverables: "Not drawn today: no server gives this data yet." -> "Drawn when the server gives `timeline.slots.surface` (the surface-limit setting does, in the PR below)."
- Wording: Known gaps: "The server's slot series comes from the PR below this one." -> "The server's slot series and the Surface data come from the PR below this one; the Surface line was seen on that server's data."
- Wording: Known gaps: "- **UNVERIFIED:** zoom and a folded pause with the lines drawn, and `web_narrow_audit.py`; the demo Timeline was seen at laptop and phone size with one line." -> ""
- Wording: Summary: "as soon as the server gives it data" -> "when `surface.slots` is set"
- Wording: Deliverables: "`docs/web-board.md`" -> "`docs/chantier-web.md`"
- Wording: Deliverables: "Screenshots of the Timeline on the demo folder (before on the base, after at the head) are attached by the verifier." -> "Screenshots of the Timeline on the demo folder, before (c1e22ae) and after (77d2172), laptop and phone, and both lines (temporary data copy, `surface.slots: 3`, Surface data prepared)."
- Wording: Test plan: "Local gates at `<sha7>`: " -> "Local gates at 77d2172: long gate pass (when it ends)"
- Wording: Test plan: "Evidence: before at `<sha7>`, after at `<sha7>`" -> "Evidence: before at c1e22ae, after at 77d2172"
- Wording: Test plan: "Review: approved at `<sha7>`" -> "Review: approved at <sha7 of the Driver's approved-pass note>" (the note says `r2 inspector APPROVE at df1cebc (uncommitted diff)`: record the SHA it was committed as)
- Wording: Test plan: "Verified at `<sha7>`" / "CI green at `<sha7>`" -> the head's SHA once the verdict and the CI are in

## Description re-read at 77d2172 (forge, `gh pr view 674 -R gsemet/chantier`, after the Driver's edit)

Fixed: UNVERIFIED gap gone, `<sha7>` placeholders gone, Known gaps and Summary reworded, `docs/chantier-web.md` named, six images attached (links under the body), Verified and CI boxes left unchecked.
Still wrong (judged at 77d2172):
- Deliverables, Surface slots bullet still says "Not drawn today: no server gives this data yet." The Surface line is drawn on the base's data when `surface.slots` is set (`evidence/r2/both.out`, `lim3.out`); the sentence contradicts the Summary. Wording below.
- Deliverables carries six relative image links (`![Before, laptop](./before-pc.png)` and five more) that do not resolve on the forge, and the same six images again as attachments after the Details block: the pictures are shown twice and the first set is broken. Wording below.
- Review box checked "approved at 77d2172 (round 2 diff approved before it was committed)": the record holds `r2 inspector APPROVE at df1cebc (uncommitted diff ...)` and no `committed as <sha>` or `carried from` note at 77d2172 (`log CR-638`); the box needs that note first.
- Wording: Deliverables: "Not drawn today: no server gives this data yet." -> "Drawn when the server gives it: the surface-limit setting in the PR below does."
- Wording: Deliverables: "![Before, laptop](./before-pc.png) ![After, laptop](./after-pc.png)\n![Before, phone](./before-phone.png) ![After, phone](./after-phone.png)\n![Both lines, laptop](./both-lines-pc.png) ![Both lines, phone](./both-lines-phone.png)" -> the six attached images, once, each with its caption (the `user-attachments` links now at the end of the body)

## Left behind
No board, port or background task of mine runs. The detached base worktree was removed. `C:\Users\gaeta\AppData\Local\Temp\chantier-vq-l0y9kr2j` (a demo copy of round 1 that my shell could not remove) remains; other `chantier-vp-*`, `chantier-vprobe-*` and `chantier-audit-*` folders under the temporary folder are not all mine.

## Description re-read again at 77d2172 (forge, `gh pr view 674 -R gsemet/chantier`): the three faults are fixed

- The "Not drawn today" sentence is gone; the Surface bullet reads "drawn when the server gives `timeline.slots.surface` (the surface-limit setting does, in the PR below)", true on this base (`evidence/r2/both.out`, `lim3.out`).
- The six images appear once, by their `user-attachments` URLs, with captions naming c1e22ae and 77d2172 and "temporary data copy, `surface.slots: 3`". Downloaded with `curl -L`: six `200 image/png`, and the md5 of each equals my image in `work/shots/` (before/after pc and phone, both-lines pc and phone), which I opened as images: no user name, no home folder. No second set, no relative link.
- Review box: `log CR-638` now holds `2026-12-16T13:54:31Z driver note r2 inspector APPROVE at df1cebc on the uncommitted diff, committed as 77d2172 after the rebase (carried from df1cebc)`. The diff since df1cebc (CSS sticky/clip, inset shadow, docs PNG) is the one I judged.
- Facts stated (Summary, Deliverables, Blast radius, Known gaps, `docs/chantier-web.md`) match the diff and my proofs; Verified, CI and gate boxes are unchecked and say why ("long gate running"), no `STALE` mark, no `UNVERIFIED` gap.

For the Driver: the long gate at 77d2172 and the CI jobs were still pending when I judged (the first `eval-dry-run (ubuntu-latest)` had passed); they are not mine to run and the description does not claim them.

VERIFIED
