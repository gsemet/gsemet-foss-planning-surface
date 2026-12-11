## Summary

The web board's Notifications page lists what needs the user, but following what happens in the running batch meant opening the terminal client (`chantier live`). The page now ends with a Recent activity card, richer than the Home's, which updates by itself.

## Deliverables

- A Recent activity card under the Notifications list, on a project and on All projects: the current batch's last 40 record events, then each new one, and the journal lines from the moment the page is opened, newest first, with its time, who, and the event with its details (a note shows its author and text). On All projects it names the project when more than one is watched.
- A text filter, and a scroll hold: while scrolled down, new lines are counted in a button instead of moving what is being read.

## Blast radius

The web client only: the server, its API and its topics are unchanged. One change is shared by every view: the redraw now keeps a text field's caret. Roll back with a plain `git revert`.

Grade: 2

## Autonomous decisions

- A "No line matches the filter" word, so a filtered-out list does not read as "no line yet".
- A text field's caret and selection are kept across redraws for the whole client, since any new line redraws the page while the filter is being typed.
- Each scope (a project, or All projects) keeps its own lines for the life of the tab.

## Known gaps

- If the batch changes and empties the list while the reader is scrolled down, new lines may wait until the new-lines button is clicked.
- Over HTTP, a project the server refuses fails the whole long poll instead of being dropped from the card (it is dropped over the WebSocket); this is how every topic behaves today.
- On All projects, a GitLab project's pushed line reads "PR !n", where the project's own page reads "MR !n".
- A line that arrives while an input method is composing drops the filter's uncommitted characters (seen with an emulated composition).
- **UNVERIFIED:** typing with a real input method (only Chromium's emulated composition was tried).

<details>
<summary>Details</summary>

## Changes

- `js/model/activity.js` (new, pure): the lines, the merge by time, the 2000 cap, the filter.
- `js/views/activity-feed.js` (new): the `project` and `events` subscriptions, resume with `after`, held lines, the 15-project limit.
- `js/views/activity.js` (new): the card's markup, filter, new-lines button and scroll listener.
- `js/views/inbox.js`, `js/core/store.js`, `css/views/inbox.css`, the English and French words: the card's wiring and layout.
- `js/core/paint.js`: the caret and selection survive a redraw.
- `DESIGN.md`, `docs/web-board.md`: the card described.
- `scripts/docs_screenshots.py`: views that show the card; the two Notifications pictures of the docs retaken.
- `tests/test_board_activity_client.py` (new).

## Human decisions

- The card follows the current batch only, as the terminal client does; closed batches stay in History.

## Impacts

The Notifications page opens one more subscription per project shown (two on All projects), only while it is shown.

## Test plan

- [x] New or changed tests (they fail on the previous code): `tests/test_board_activity_client.py`
- [x] Local gates at `20e09d6`: `just scenario` pass; none other before the push: the PR's CI is the pre-push gate
- [x] Evidence: before at `2b2a9bc`, after at `20e09d6`
- [x] Review: approved at `2b2a9bc` (the reviewed working tree, committed as `20e09d6`)
- [x] Verified at `20e09d6`
- [x] CI green at `20e09d6`

</details>

## Internal references

CR-620.
