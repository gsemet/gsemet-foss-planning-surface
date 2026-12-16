Head: df1cebc91448b8ef91302ad65a9af2c07db72b6d

# CR-638 verification at df1cebc (PR 674, draft, base: CR-642's branch)

Method: the real board (`chantier board`, the project's own `scripts/docs_screenshots.py` helpers) on a temporary copy of `docs/demo/` (outside the live planning folder), served on loopback, driven in Chromium at 1400 px and 375 px, fixed clock 2026-06-18T10:30Z. Probes: `work/verifier/probe.py`, `probe2.py`, `probe3.py`; outputs and images in `work/verifier/evidence/` (`lim5`, `lim3`, `mutnone`, `mut3`, `*.out`). The board of each run is stopped by its script (`taskkill /T`), temp copy removed.

## Claims that hold (judged at df1cebc)

1. Tests of the CR: `uv run --no-sync --project skills/chantier/scripts/cli python -m pytest tests/test_board_timeline_slots_web.py tests/test_board_timeline_web.py tests/test_board_design.py tests/test_board_times.py -q` -> `85 passed`.
2. Gate: `work/gates/20261216-135330.log` first line `gate CR-638 branch ... head df1cebc91448b8ef91302ad65a9af2c07db72b6d`, `result: pass at df1cebc9...` (also in `handoff CR-638`). CI at the head: 8 jobs SUCCESS (`gh pr view 674`, statusCheckRollup).
3. Project line from the real server, no surface limit: `lim-none` (probe run 1): `project` boxes `1/4 .. 5/4 ..` , legend `['none running','some free','full']` (three entries), no `.slotline.surface`.
4. Surface line from the real server (`surface.slots: 5` and `3` in the copy's root `chantier.yaml`, other projects' batch of the demo as the other workers): `evidence/lim3.out`: Surface boxes `2/3, 4/3 (cap), ... 3/3 · full: 1 in other projects (cap)`; project boxes of the same moments `2/4 · held back`, legend has four entries (`surface limit reached`). A plain "full" Surface box where the project is full too (docs-portal, `4/3 full`). The orange look is on the cap boxes only (`evidence/lim3/lim-3-pc-shop-api.png`).
5. Looks and words: `3/2` and `5/2` are `full`; `4/0` and `2/0` are `full`; `x/?` with the tooltip "the total was not recorded" (`evidence/mutnone/mut-pc-boxes.json`); a box too narrow shows no text and keeps its tooltip (`3/2 09:20 -> 09:20 under 1 min`).
6. Order: axis, Project slots, Surface slots, lead, lanes; no line overlaps another, none overlaps the lead lane, rail y equals every fork/join cy, the lead line is inside the lead lane, first lane below the lead (probe2 `problems` lists hold only the box-overlap item below), at zoom min, zoom max, scroll 0/.33/.66/1, over a folded pause (`pause fold` band, 150 px, mutated data with `pause`/`reopen`, `order slots 2/0/4`), at 1400 px and 375 px.
7. The labels stick left while scrolling (`LABELS [[0,[5]],[0.5,[5]],[1,[5]]]`, same as the lane head); the hover read-out says the tooltip (`readout on hover: Project slots · 2/? · the total was not recorded · 08:05 -> 08:09 · 3 min`); 40 ArrowRight + 40 ArrowDown visit only `blk` and `lhead`, never a box (`arrow navigation visited classes: ['blk|', 'lhead|']`); a closed batch shows its usual notes, no slot line.
8. Images: `evidence/lim3/lim-3-pc-shop-api.png`, `lim-3-narrow-shop-api.png`, `mut3/mut-pc-zoommin.png`, `mut-narrow-zoommax.png` opened as images: no user name, no home folder path (the pages show the made-up `/home/demo/...` only).

## Claims that FAIL

F1. "In a box wider than the window the text stays in view while the view scrolls." (spec, "On the canvas"). `evidence`: probe3, `.slot` at zoom max, box `Project slots · 4/? ...` 1699 px wide in a 686 px window, 51 scroll positions. Command: `uv run --script work/verifier/probe3.py <worktree>`, lines `WIDE BOXES TEXT IN VIEW`:
   `[0.28, 1699, 685, 844, '...4/?...', False]`, `[0.30, 1699, 688, 758, ..., False]`, `[0.48, 1699, 688, -20, ..., False]`, `[0.50, ..., -106, False]`, `[0.60, ..., -538, False]` (columns: scroll fraction, box width, visible width, text's left edge from the view's left, text inside view). The text is out of the view in most positions where the box fills the view (left edge -20 .. -797 px). Cause in `css/views/batch-timeline-slots.css`: `.slot { overflow: hidden }` makes the box the scroll container of its `span`, so `position: sticky; left: 4px` on the span has no effect. Seen in `evidence/mut3/mut-narrow-zoommax.png`: a full-view box with no text. The tests do not catch it (Node render, no scroll).
F2. "A box is never made wider than its stretch." A stretch shorter than 2 px renders 2 px (the two 1 px borders; `batch-timeline-slots.js` gives `width = max(span-2, 1)`, `.slot` is `box-sizing: border-box` with a 1 px border). probe3 at zoom min: the stretch `3/2 · 09:20 -> 09:20 · under 1 min` has `--w: 0.5px` and renders x 374..376 while the next box starts at 374.39: overlap 1.6 px; probe2 reports `boxes overlap in project: 657 > 655.39` at every zoom (a stretch in a folded pause stays sub-pixel at all zooms). Also at zoom min with ordinary data a stretch of a few minutes is under 2 px.
F3. Spec "What changes / Docs": `docs/web-board/batch-timeline-pc.png` (now `docs/chantier-web/batch-timeline-pc.png`) "taken again with the `batch-timeline` view". `git diff origin/chantier/batch-36/cr-642-surface-slots-a-cap-on-drivers-across-a-..HEAD --stat` lists 13 files, no PNG; the docs picture is not retaken.
F4. Spec evidence 5 and 6: `scripts/web_narrow_audit.py` "finds no new defect against the base" is not shown (the PR itself says **UNVERIFIED:** zoom, a folded pause and `web_narrow_audit.py`); the before/after screenshots (wide and phone) and the picture with both lines are not in the PR (the description says "attached by the verifier"; `work/shots/after` holds the two after pictures only). I did not run `web_narrow_audit.py`.
F5. PR description (posted): an `**UNVERIFIED:**` gap is left; the Test plan keeps `<sha7>` placeholders ("Local gates at `<sha7>`: ", "Evidence: before at `<sha7>`, after at `<sha7>`", "Review: approved at `<sha7>`", "Verified at `<sha7>`", "CI green at `<sha7>`") and all boxes unchecked although the gate and CI are green at the head.

## Not mine / carried context

- The server series and the Surface data are CR-642's (in the base); the `open` event's `slots` and the series tests were not judged here.
- Eval of the CI jobs: cited from the forge's check list at df1cebc, not re-run.

## Wording
- Wording: Deliverables: "Not drawn today: no server gives this data yet." -> "Drawn when the server gives `timeline.slots.surface` (the surface-limit setting does, in the PR below)."
- Wording: Known gaps: "The server's slot series comes from the PR below this one." -> "The server's slot series and the Surface data come from the PR below this one; the Surface line was seen on that server's data."
- Wording: Summary: "as soon as the server gives it data" -> "when `surface.slots` is set"
- Wording: Test plan: "Local gates at `<sha7>`: " -> "Local gates at df1cebc: long gate pass"
- Wording: Test plan: "Evidence: before at `<sha7>`, after at `<sha7>`" -> "Evidence: before at <base sha7>, after at df1cebc"
- Wording: Deliverables: "Screenshots of the Timeline on the demo folder (before on the base, after at the head) are attached by the verifier." -> ""

## Left behind (for the Driver)

Temporary copies of the demo, made by my probe scripts under the user's temporary folder, that my shell was not allowed to remove: `C:\Users\gaeta\AppData\Local\Temp\chantier-vq-l0y9kr2j` (a demo surface with a `chantier.yaml`; no process holds it). The `chantier-vp-*` folders there are emptied by the scripts' own cleanup where it ran. No board of mine runs (each script stopped its own board in `finally`; no port of mine is open).

NOT VERIFIED
