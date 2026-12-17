## Summary

On a batch's Timeline in Chantier Web, the hours and the lead's line scrolled away with the lanes, and a lane's start and end lines lit only while the pointer was on it. The user could not read the hours far down the view, nor keep a run marked to see when it started and ended.

The hours and the lead's lane now stay at the top of the Timeline, and a click keeps one or several runs lit.

## Deliverables

- A band at the top of the Timeline holds the hours, the slot lines and the lead's lane. It scrolls sideways with the view and its height follows what is drawn.
- A click on a block selects its run; Ctrl or Cmd+click adds or removes one; a click on the background or Escape clears. Enter and Ctrl or Cmd+Enter do the same from the keyboard.
- A selected run has outlined blocks, lit start and end lines, and a light tint of its lane's colour on the hour ruler between those lines (an open run's stops at now).
- The mouse drags the Timeline from a block or a lane's head too; under 5px it is still a click. The Gantt, the Kanban and the Batches page keep their rule.
- Lines at rest are slightly paler (0.42).
- Screenshots (Chromium, demo board): before at `da98f24`, after at `8478b20` (the later commit changes a key handler, not the look), attached below: the Timeline scrolled down, two runs selected, and scrolled down on a phone. The picture in the docs is retaken.

## Blast radius

Grade: 1. The web client's Timeline view, its styles and the shared drag option (off by default); a plain `git revert` restores the previous behaviour.

## Known gaps

- Firefox and WebKit were not run: **UNVERIFIED** there.
- The checks ran on the demo board, not on a live batch's board; the 0 and 2 slot-line bands were driven in the browser with patched board data.

<details>
<summary>Details</summary>

## Changes

- `batch-timeline.js`, with `batch-timeline-top.js` (the band) and `batch-timeline-pick.js` (the selection), and the lanes' views mark each block and curve with its run.
- `pan-drag.js` and `pan.js` get an option, off by default, that lets a drag start on a block or a head.
- Styles, the two languages' hint, the Escape order, `DESIGN.md` and `docs/chantier-web.md`.

## Test plan

- [ ] New or changed tests (they fail on the previous code): Timeline render, selection, keyboard and drag cases; **UNVERIFIED** that they fail on the previous code
- [x] Local gates at `1487427`: `just check-changed` pass (4797 passed); long gate `scenario` pass on Windows
- [x] Evidence: before at `da98f24`, after at `8478b20`
- [x] Review: approved at `8478b20` (first round) and at `1487427` (fix of Ctrl or Cmd+Enter)
- [x] Verified at `1487427`
- [x] CI green at `1487427`

## Internal references

CR-653, batch-36.

</details>

![Before: scrolled, hours gone](https://github.com/user-attachments/assets/aafc8871-120d-46b0-99de-403dcae19f08)

![After: band pinned](https://github.com/user-attachments/assets/82cdc3de-3ec3-44f1-bd8d-1505740e3aaf)

![After: two runs selected](https://github.com/user-attachments/assets/228407a9-dd97-470d-8985-a7e92491917d)

![Before: phone](https://github.com/user-attachments/assets/71bf733f-7dfb-48b6-93cc-06fdd51f1ec0)

![After: phone](https://github.com/user-attachments/assets/ccac14b6-6bfd-4965-b162-90d935b301ae)
