## Summary

On a phone or in a narrow side pane, the Batches page of "All projects" was hard to read: it opened on one column filling the box, showed half columns, had heads of unequal height, and cut names, state icons and titles. It now opens with as many projects in view as can be read, and what is in view is whole.

## Deliverables

At 760px of page width or less, with several projects, the Batches page:

- opens at the narrowest column step, unless a width was chosen or the address says one;
- shows whole columns only, sharing the box's width;
- has a three-line head of the same height in every column, so the bands line up;
- keeps the CR number and state icon on one line, gives a title up to three lines, and leaves no card under the head when it places itself;
- replaces the open legend with dots, a swipe hint and a folded **Legend** button.

On a 375x812 phone, before (`27bee4c`) and after (`f14594c`), on made-up data:

| Before | After |
| --- | --- |
| ![before phone](https://github.com/user-attachments/assets/e079c728-5ad7-47c9-b8d3-da71a36edb47) | ![after phone](https://github.com/user-attachments/assets/8f06b140-b17d-492b-bd3c-0df3ea19e5d3) |

On a page about 700px wide, before (`27bee4c`) and after (`f14594c`):

| Before | After |
| --- | --- |
| ![before 700px](https://github.com/user-attachments/assets/0b75a022-6943-409b-9c99-6bf5be9e5d14) | ![after 700px](https://github.com/user-attachments/assets/0d0c7d41-c211-4ab9-97f7-8cb41930d684) |

## Blast radius

The change is in the web client, but it touches the card and the Batch graph scripts that the wide Batches page and the Graph tab also use. A plain `git revert` restores the previous behaviour.

Grade: 2

## Autonomous decisions

- Where the columns are fitted to the box, arrow lanes may be closer than 2px, so that none leaves its column; under 16px of room the arrowheads are shorter, so that no line runs through one.
- On opening, no card sits under the head even when that leaves the middle of the In progress band well off centre.
- Some rules and scripts moved to new files (`batch-graph-narrow.css`, `card-paper.css`, `graph-lanes.js`) because the files were at the project's length limit; the time card's rules moved unchanged.
- The project's coloured mark stays, small, before the name, and there is one dot per project.
- The number of columns is the nearest whole number: three on a 375px phone, four in a wider sidebar.
- "No card under the head" applies when the page places itself, not while the user scrolls.

## Known gaps

- On a short phone (375x667) or a 360px-wide one, the side columns can be empty when the page opens; this comes partly from the new rule that keeps cards out from under the heads, together with resting on the longest column.
- On busy batches, the page can open with the middle of the In progress band far off centre, so that no card is under a head.
- In windows of about 761 to 800px, and about 1001 to 1040px with the sidebar, a card's priority chip can be hidden or sit after the state icon, unlike what the design notes say.
- **UNVERIFIED:** that the new or changed tests fail on the previous code.

<details>
<summary>Details</summary>

## Changes

- `js/model/graph-widths.js` and the Batch graph views: a step now gives a column count on a narrow page, and 540 stands for the former "fill" choice.
- `css/views/batch-graph-narrow.css` and `css/components/card.css`: heads and cards of the narrow page.
- New English and French words for the swipe hint and the legend button.
- `DESIGN.md`, `docs/chantier-web.md` and the phone screenshot of the docs say the new behaviour.

## Human decisions

- The layout follows a mock approved by the user: three columns on a phone, a head of three short lines, dots with a swipe hint and a folded legend.

## Impacts

- A narrow Batches page with no chosen width now opens at the least zoom instead of one filling column.

## Test plan

- [ ] New or changed tests; **UNVERIFIED:** that they fail on the previous code
- [x] Local gates at `f14594c`: `just scenario`: pass
- [x] Evidence: before at `27bee4c`, after at `f14594c`
- [x] Review: approved at `f14594c`
- [x] Verified at `f14594c`
- [x] CI green at `f14594c`

</details>

## Internal references

CR-704, batch-38.
