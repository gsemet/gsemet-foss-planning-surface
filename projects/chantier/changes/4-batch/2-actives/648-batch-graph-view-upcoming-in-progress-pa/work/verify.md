# Verifier: CR-648, PR 680 (delta pass, restack)

Head: 26e8ff627b0fc05f3e477decdf3d8e918a7640f4
Judged before: ac7b6fe7 on base f3b9b2b. Now: 26e8ff6 on base 146558d (CR-647). Interdiff: `git range-diff f3b9b2b..ac7b6fe 146558d..26e8ff6`:
commits 2 and 3 are `=` (identical, carried); commit 1 (7ae7f5bc) differs in batch.js (the conflict resolution with the base's closed-batch times,
`recorded()` and the `./batch-figures.js` import), docs/chantier-web.md and DESIGN.md.

## Delta claims (head 26e8ff6)
D1. batch.js `recorded()` reads right: Graph tab = graphView (closed, single, paged when not wide), Kanban = note, other tabs = lazyTab; `fill` = timeline, gantt, or the wide Graph.
D2. Probe `verifier/p20.py` (demo board served from the worktree head, `serve.py`): Batches page and live Graph tab arrows: CR-141>CR-148 `met`, `3px, 3px`, the seven others `''`/`none`;
    closed batch (CR-31>CR-32 written in the throwaway surface): `met`, `3px, 3px`. Narrow cards at 260, 180, 124 px: 13 cards, 13 chips, 0 bad, at most 2 title lines.
    One project (9 cards): 8 steps ran, 0 bad but one step reported 2 cards with a one-line title cut by an ellipsis (in bounds, scrollWidth-clientWidth 0); the step is the same title truncation,
    not an overflow of the card. PASS.
D3. Probe `verifier/p30.py` on the closed batch (mobile-app batch-01), at 1400x860 and 375 touch: Graph tab draws 2 cards in the Finished band; at 1400 it fills (`.batch.fill`, page scroll 0), at 375 it does not;
    Timeline and Gantt fill (the record has no times: the base's "does not hold its CRs' times" line shows), Time cards and Kanban do not fill, Kanban says the batch is closed; no page error. PASS.
D4. Docs/DESIGN.md text: read the interdiff hunks; the Gantt/Timeline/Closed-batches text of the base is kept and the Graph tab text added; consistent with the code. PASS.
D5. CI at 26e8ff6 (`gh pr checks 680`, read now): `just check (ubuntu)` pass, `eval-dry-run` ubuntu and windows pass, `just scenario (ubuntu-latest)` pass, `just check` macos 1/2, 2/2 and windows 1/2, 2/2 pass at the end of the pass (all `check` jobs green).
D6. Long gate (Windows, local): `gate CR-648 scenario` -> "pass just scenario at 26e8ff6", log work/gates/20261217-031228.log, `result: pass at 26e8ff627b0fc05f3e477decdf3d8e918a7640f4`.

## Carried from ac7b6fe (commits 2 and 3 are identical by range-diff)
All round 4 claims (dashed arrow class, narrow columns, centring, band tops, following, drag, shades, widths, hover, phone, empty column, Gantt, narrow audit) are carried from ac7b6fe:
the code of cards, arrows, pan and the web client files other than batch.js is unchanged by the restack; D2 re-proved the dashed and narrow claims at the new head.
Images: carried from ac7b6fe (opened once then); I took none this pass.

## PR description
Not judged (a delta pass; the description pass was VERIFIED at ac7b6fe). Its "Review" and "Verified at" SHAs name ac7b6fe: the Driver updates them at the new head.

## UNVERIFIED
Those of the earlier pass, carried: refused column (item 11), no Gantt before picture, five-step ladder above 2200 px, committed docs pictures not opened.

## Background task
`serve.py` was started from a shell subshell, not as a host background task; stopped with the stop file (port 58162 silent, curl refused).
