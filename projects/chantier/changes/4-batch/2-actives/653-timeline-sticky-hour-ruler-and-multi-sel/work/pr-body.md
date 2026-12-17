## Summary

On a batch's Timeline in Chantier Web, the hours and the lead's line scrolled away with the lanes, and a lane's start and end lines lit only while the pointer was on it. The user could not read the hours far down the view, nor keep a run marked to see when it started and ended.

The hours and the lead's lane now stay at the top of the Timeline, and a click keeps one or several runs lit.

## Deliverables

- A band at the top of the Timeline holds the hours, the slot lines and the lead's lane. It scrolls sideways with the view and its height follows what is drawn.
- A click on a block selects its run; Ctrl or Cmd+click adds or removes one; a click on the background or Escape clears. Enter and Ctrl or Cmd+Enter do the same from the keyboard.
- A selected run has outlined blocks, lit start and end lines, and a light tint of its lane's colour on the hour ruler between those lines (an open run's stops at now).
- The mouse drags the Timeline from a block or a lane's head too; under 5px it is still a click. The Gantt, the Kanban and the Batches page keep their rule.
- Lines at rest are slightly paler (0.42).
- No screenshot yet: **UNVERIFIED** until the Verifier's pass.

## Blast radius

Grade: 1. The web client's Timeline view, its styles and the shared drag option (off by default); a plain `git revert` restores the previous behaviour.

## Known gaps

- The picture `docs/chantier-web/batch-timeline-pc.png` is retaken after review.

<details>
<summary>Details</summary>

## Changes

- `batch-timeline.js`, with `batch-timeline-top.js` (the band) and `batch-timeline-pick.js` (the selection), and the lanes' views mark each block and curve with its run.
- `pan-drag.js` and `pan.js` get an option, off by default, that lets a drag start on a block or a head.
- Styles, the two languages' hint, the Escape order, `DESIGN.md` and `docs/chantier-web.md`.

## Test plan

- [ ] New or changed tests (they fail on the previous code)
- [ ] Local gates at `<sha7>`: none yet
- [ ] Evidence: before at `<sha7>`, after at `<sha7>`
- [ ] Review: approved at `<sha7>`
- [ ] Verified at `<sha7>`

## Internal references

CR-653, batch-36.

</details>
