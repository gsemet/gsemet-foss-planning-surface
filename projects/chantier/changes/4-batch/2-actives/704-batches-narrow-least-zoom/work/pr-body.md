## Summary

On a phone or in a narrow side pane, the Batches page of "All projects" was hard to read: it opened on one column filling the box, showed half columns, had heads of unequal height, and cut names, state icons and titles. It now opens with as many projects in view as can be read, and what is in view is whole.

## Deliverables

At 760px of page width or less, with several projects, the Batches page:

- opens at the narrowest column step, unless a width was chosen or the address says one;
- shows whole columns only, sharing the box's width;
- has a three-line head of the same height in every column, so the bands line up;
- keeps the CR number and state icon on one line, gives a title up to three lines, and leaves no card under the head when it places itself;
- replaces the open legend with dots, a swipe hint and a folded **Legend** button.

## Blast radius

The change is in the web client, but it touches the card and the Batch graph scripts that the wide Batches page and the Graph tab also use. A plain `git revert` restores the previous behaviour.

Grade: 2

## Autonomous decisions

- Where the columns are fitted to the box, arrow lanes may be closer than 2px, so that none leaves its column; under 16px of room the arrowheads are shorter, so that no line runs through one.
- On opening, no card sits under the head even when that leaves the In progress middle well off centre.
- Some rules and scripts moved to new files (`batch-graph-narrow.css`, `card-paper.css`, `graph-lanes.js`) because the files were at the project's length limit; the time card's rules moved unchanged.

## Known gaps

- When the page opens, it rests on the In progress middle of the longest column, so a project with few cards can look empty until scrolled. That rule for where the page rests is unchanged.
- In windows of about 761 to 800px that still count as a narrow page, a card's priority chip can sit after the state icon or drop out of view, unlike what the design notes say.

<details>
<summary>Details</summary>

## Changes

- `js/model/graph-widths.js` and the Batch graph views: a step now gives a column count on a narrow page, and 540 stands for the former "fill" choice.
- `css/views/batch-graph-narrow.css` and `css/components/card.css`: heads and cards of the narrow page.
- New English and French words for the swipe hint and the legend button.
- `DESIGN.md`, `docs/chantier-web.md` and the phone screenshot of the docs say the new behaviour.

## Human decisions

- The layout follows a mock approved by the user: three columns on a phone, a head of three short lines, a folded legend. The project's coloured mark stays before the name, with one dot per project.
- The number of columns is the nearest whole number: three on a 375px phone, four in a wider sidebar.
- "No card under the head" applies when the page places itself, not while the user scrolls.

## Impacts

- A narrow Batches page with no chosen width now opens at the least zoom instead of one filling column.

## Test plan

- [ ] New or changed tests (they fail on the previous code)
- [x] Local gates at `f14594c`: None: the PR's CI is the pre-push gate
- [ ] Evidence: before at `27bee4c`, after at `f14594c`
- [x] Review: approved at `f14594c`
- [ ] Verified at `f14594c`
- [ ] CI green at `f14594c`

</details>

## Internal references

CR-704, batch-38.
