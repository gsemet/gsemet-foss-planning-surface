## Summary

On the web board's all-projects Home, a click on a line of "Open PRs" opened the project instead of the PR. Both Home pages also move their blocks so each one is where you look for it.

## Deliverables

- All projects: a line of Open PRs with a web address is one link to the PR or MR, in a new tab. A line with no web address still opens the project.
- All projects: the Project card sits under the title, full width; below the table, Recent activity is on the left (wide) and Open PRs on the right (narrow).
- A project's Home: three rows, wide left and narrow right: Project card and Open PRs, Current batch and Earlier batches, Recent activity and Pipeline with Last merged. On a phone the blocks stack in that order.
- On a phone, Open PRs and Pipeline with Last merged are no longer hidden on the Home pages: a rule meant to hide the sidebar also matched them.

## Blast radius

Local to two pages of the web board; no server, CLI or data change. A plain `git revert` restores the previous layout.

Grade: 1

## Autonomous decisions

- An Open PRs line with no web address keeps opening the project, as before.
- The English merge-request note says "a line of Open MRs", matching the block's own heading in merge-request mode.
- `docs/web-board.md` is updated with the new layout and click, since its text described the old ones.

## Known gaps

- On a project's Home the rows stay aligned, so a long Open PRs list leaves a blank under the Project card.
- The committed screenshots of `docs/web-board/` still show the previous layout.
- Not yet checked in a browser, phone width included.

<details>
<summary>Details</summary>

## Changes

- `js/views/overview.js`: the Open PRs line is an anchor; the blocks' order.
- `js/views/home.js`, `home-history.js`, `css/views/home-project.css`: the project Home's three rows.
- `css/shell.css`, `css/sidebar.css`: the phone rule that hides the sidebar is limited to the sidebar element.
- Page notes in the four string files, `DESIGN.md`, `docs/web-board.md`.
- `tests/test_board_home_layout.py`: static checks of the shipped files.

## Human decisions

- A project's Home shows Project card and Open PRs, then current and earlier batches, then Recent activity and Pipeline with Last merged.
- A click on an open PR's line of the all-projects Home opens the PR.
- On All projects, Recent activity is on the left (wide) and Open PRs on the right (narrow).
- The two columns keep their unequal split (7/12 and 5/12).
- The all-projects Project card goes right under the title, above the table.
- The aligned rows and their blank are accepted; the phone follows the new reading order.

## Impacts

Users of the web board see the blocks of both Home pages in a new order.

## Test plan

- [x] New or changed tests (they fail on the previous code)
- [x] Local gates at `b4629c1`: None: the PR's CI is the pre-push gate
- [ ] Evidence: before at `<sha7>`, after at `<sha7>`
- [x] Review: approved at `b4629c1`
- [ ] Verified at `<sha7>`
- [ ] CI green at `<sha7>`

</details>

## Internal references

CR-619 `home-open-pr-click-opens-the-pr`.
