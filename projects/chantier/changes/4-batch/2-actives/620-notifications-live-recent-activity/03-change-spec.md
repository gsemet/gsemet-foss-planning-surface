# Notifications: a live Recent activity card, like the TUI's Flow

## Goal

On the web board's Notifications page, the owner keeps what needs them at the top, and below it
follows, live and without the TUI, what happens in the current batch: a Recent activity card richer
than the Home's, which updates by itself. On a project it shows that project's activity; on All
projects, every project's. Its model is the central Flow panel of `chantier live`
(`clients/tui/`). Request: `intake/request.md`; decisions: `02-answers.md`.

## Decisions (from `02-answers.md`)

- D1. Priority P1. Destination: the running batch, batch-35 (the 2026-12-11 entry; the
  2026-12-10 entry had said "after batch-35, not in it").
- D2. Depth: the current batch only, as the TUI: the last events of the open batch's record and
  the journal lines. Closed batches stay in History; the card shows none of them.
- D3. Grilled enough: specify (activity-Q1). No spec critic (one card, one place).

## What changes

All paths below are under `skills/chantier/scripts/cli/src/chantier/clients/web/`. The server, its
API and its topics do not change: the card reads two topics the public key may already watch
(`READ_TOPICS` in `board/api/topics.py`: `project` and `events`).

### 1. The card's place

`js/views/inbox.js`'s `render(state)` keeps its markup as it is (lead, notification button, kind
filter, list, hidden entries) and adds, after it, one Recent activity card, a `.block` section with
the heading `activity.heading` ("Recent activity" / "Activité récente") and, on a project, the
batch's id beside it, as the Home's `activityBlock` does. The kind filter of the inbox does not
filter the card; the card has its own filter (4).

### 2. What one line says (the TUI's Flow)

Newest first. One line per record event or journal line, with these columns:

- **Time**: the event's local time, `HH:MM:SS` (the Home shows `HH:MM`), with the date before it
  when the line is not of today's local day (`MM-DD HH:MM:SS`, as the TUI's `stamp`).
- **Project**: only on All projects while the card shows more than one project (the TUI's
  `several`).
- **Who**: a record event's `actor`; a journal line's `source`.
- **Event**: a record event's mark and wording as `js/model/events.js`'s `eventLine` gives them
  (kind, CR, PR), followed by every detail the TUI's `record_text` shows and the Home leaves out:
  the `result`, the round (`r<n>`), the `order_kind`, the `reason` and the `note`'s text. A `note`
  (and a `pause`, which shares it) therefore shows its author and its text, not "note" alone. A
  journal line shows its `text` (the sentence the server adds to a published type, `_told` in
  `board/api/topics.py`), else its `type`, with its `cr` when it has one.

`eventLine` itself, and so the Home's feed, do not change; the card builds its detail in its own
model (5) from the same event fields.

### 3. Live, and the current batch only

- **Record events**: the `events` of the `project` topic (the batch in `4-batch/`, open or paused,
  its last `EVENTS_SHOWN` = 40 events of `EVENT_KINDS`, `board/state.py`). As the TUI's
  `Model._records`: at the first value the recorded events fill the card; at each later value only
  the events after the last one already shown are added (matched as whole objects). With no batch
  in `4-batch/` the project has no record line (D2).
- **Journal lines**: the `events` topic of the project, which starts at the journal's end when it
  is subscribed (no backlog), as the TUI. While the page stays open the card resumes with `after:
  <the last seq seen>` of each project when it subscribes again (a project switch and back, the
  page left and reopened within the same tab), so no line is lost or doubled.
- **On a project**: the record events come from the store's `data.events` (the `project`
  subscription `js/core/refresh.js` already holds for the shown project); the card subscribes only
  to that project's `events` topic.
- **On All projects**: the card subscribes to `project` and `events` of each project of the
  `board` topic, at most 15 (the TUI's `WATCHED`), in the board's order; when the board serves more,
  the card says how many it leaves out (`activity.more`). A project the server refuses is dropped
  from the card, as the TUI's `_refused`.
- The subscriptions run only while the Notifications page is shown, and stop when it is left or
  the project changes (the mount's cleanup). Nothing asks on a timer: each line arrives with the
  server's push (WebSocket, or the HTTP long-poll, through `js/core/transport.js`'s `subscribe`).
- The card keeps at most 2000 lines in all (the TUI's `FLOW`), the oldest dropped first, kept in
  memory for the tab's life, by scope, and never in `localStorage`.

### 4. Filter, scroll hold and the new-lines count

- **Filter**: one text field above the list (`activity.filter`, placeholder
  `activity.filter_hint`). A line shows when the text, in any case, is in its project, CR, who or
  event text (the TUI's `Line.holds`). Empty shows all. The filter lives for the session (store),
  not in `localStorage`.
- **Scroll hold**: the list is a scrolling box of bounded height (`data-scroll="activity"`, so the
  page's redraw keeps its position). While the reader is at the top, new lines show at once. Once
  the reader has scrolled down, new lines do not move what they read: the card counts them in a
  button above the list, `activity.new` ("{n} new lines" / "{n} nouvelles lignes"), which scrolls
  back to the top and clears the count. Back at the top by hand, the count clears too.
- **Empty**: with no line yet, the card says so (`activity.none`; on a project with no batch,
  `activity.no_batch`).

### 5. Files

- `js/model/activity.js` (new, pure: no store, no transport, no DOM, no `localStorage`): the line
  of a record event and of a journal line, the new record events after the last shown, the merge
  by time (stable), the 2000 cap, and the filter's match.
- `js/views/activity-feed.js` (new): the subscriptions of 3 and their cleanup, writing the lines
  into the store (`activity`: `{ scope, lines, seen: { <project>: seq }, held, unseen }`, and
  `activityFilter`, both declared with a comment in `js/core/store.js`). It sits outside
  `js/inbox/` and is not imported by `js/model/inbox.js`, so the inbox's own files keep importing
  no transport (`tests/test_board_inbox_design.py`).
- `js/views/activity.js` (new): the card's markup and its `mount` (filter input, the new-lines
  button, the scroll listener), called from `js/views/inbox.js`'s `render` and `mount`.
- `css/views/inbox.css`: the card's layout only, on the existing tokens, `.block` and `.feed`
  components: no new colour, size or side border. At 375px a line wraps to two lines (time, project
  and who above, the event below) with no horizontal page scroll.
- `js/i18n/en-inbox.js`, `js/i18n/fr-inbox.js`: every `activity.*` word in both languages.
- `DESIGN.md`, "The Inbox page": the card's section (what it reads, the two topics, the scope, the
  hold and count, the filter, the 2000 cap), and the sentence "It reads only the project line's
  `needs_you`" corrected to say that the list does, the card reading `project` and `events`.

## Out of scope

- The server, its topics, ops, protocol and `protocol.json`: unchanged.
- The Home's activity block (`js/views/home-feed.js`), All projects' Home blocks
  (`js/views/overview.js`) and `js/model/events.js`'s `eventLine`: unchanged.
- Closed batches (History keeps them) and journal lines older than the card's subscription (D2).
- The TUI: unchanged.
- Any write: the card reads only, marks nothing, sends nothing.

## Evidence

- A new test file, `skills/chantier/scripts/cli/tests/test_board_activity_client.py`, reading the
  shipped files at the head under test (no copy), as `test_board_dashboard_client.py` does:
  - `js/views/inbox.js` draws the card after its list and mounts it;
  - `js/views/activity-feed.js` subscribes to the `events` topic (and, on All projects, to
    `project`), with `after` on a new subscription, and stops every subscription in its cleanup;
  - `js/model/activity.js` imports no `core/store.js`, `core/transport.js`, `core/api.js` and uses
    no `document` or `localStorage`; it reads `actor`, `source`, `result`, `round`, `order_kind`,
    `reason` and `note`, and caps at 2000;
  - every `t('activity.…')` key used in the three new files is in `en-inbox.js` and `fr-inbox.js`;
  - `DESIGN.md` has the card's section.
- `tests/test_board_inbox_design.py` still passes unchanged (the inbox's files import no transport).
- `just check` green, Biome included.
- Screenshots, by `.agents/guidelines/screenshots.guidelines.md`, in the PR: the Notifications
  page before and after, on a project and on All projects, at desktop width and at 375px, with a
  note line showing its author and its text, and the new-lines count while scrolled down.
- The Verifier, on a served board at the pushed head: a `chantier note` (or any recorded event) and
  a journal line appear in the open card within the server's push, without a reload; on All
  projects they carry their project.

## Questions for the Chief of Staff

None: the answers settle the behaviour, scope and depth; the rest above follows the TUI's Flow.
