# Hub missed merges: find the cause, add a safety net and a status line

One Driver, one PR, in the running batch (batch-33). Code read: `main` at `5776b305` (chantier
0.15.1). Short forms: `src/` is `skills/chantier/scripts/cli/src/chantier/`, `tests/` is
`skills/chantier/scripts/cli/tests/`. Issue: none. Order: this CR edits a watcher page of the cards
(`references/topics/watcher-lines-p2.md`, Part 4), so the Chief of Staff declares it `after: CR-520`
(answers, defaults for the night).

## Goal

In the owner's terms (answers 1 and 2): a merge on the forge must never be lost between the
forge and the steering session. In batch-09 of markdown-okf-schema-studio (parallel shape) the
forge hub wrote `merged@1` for CR-480 (PR 498, journal seq 63), then wrote nothing for CR-481
(PR 499), CR-483 (PR 500) and CR-482 (PR 501): three merges in a row missed, with a Chief of
Staff watcher (`watch --after 63`) running, which ended on "no event for batch-09 in 2 h". The
owner found the first by hand and asked "tu ne reçois pas les événements ?". The Chief of Staff
recorded each with `order merged` by hand. Three outcomes, as the owner restated them:

1. Find why the hub missed them (the cause is unknown today) and fix it.
2. A safety net: when a watcher ends on its quiet timeout, or the hub is idle, the open PRs of the
   batch are checked on the forge and a merge the journal missed is reported, not lost.
3. `status` names a CR whose PR is merged on the forge while the journal has no `merged` event
   for it.

Scope A (answer 2, hub-Q1): the cause, the safety net and the `status` line. If the cause stays
unfound after a time-boxed look, the net and the `status` line still ship and the PR says so, in
Known gaps, in these words: "the cause of the three missed merges was not found".

## What the code does today (read at `5776b305`)

The hub (`src/hub/cycle.py`, `loop.py`) cycles every 20 s only while `PushLoop.observed()`
(`src/board/api/push.py`) is true (a subscription or a long-poll held, or a long-poll within two
holds), else it marks its `hub` entry `idle` and reads nothing. Per project, `Hub._project` asks
the registry (`src/hub/interests.py`: `batch_prs.PROVIDER`, `waits.PROVIDER`, `issue_refs.PROVIDER`)
for the PR links, reads them in one `connectors.read`, lets each provider judge, and appends the
accepted events. Its entry in `server.json` holds, per project, only `read_at`, `error`,
`error_at` and `waits_unseen` (`src/hub/state.py`). `batch_prs.followed_batch`
(`src/hub/batch_prs.py`) decides which batch is followed (running, or paused with a CR whose PR
link the record holds and has not ended: `to_read`), and returns `None` for a `batch.json` it
cannot read, with no word anywhere.

The watcher (`src/hub/watch.py`) never reads the forge or the journal file: it links to the
server's `events` topic. At the head it ends with `IDLE` only when `followed_batch` was `None` for
the whole `idle_end_s()` (2 h); a batch in flight never ends it (commit `2b812690`, "keep it up
while a batch is in flight", changed the end the same day as the incident, so the incident's end
line, "no event for batch-09 in 2 h", proves nothing about the build that wrote it, and nothing is
inferred from it here: not that the record held no followable PR link, not that `batch.json` was
readable). The incident ran an older build than the head, and the hunt (Part 1) starts from that
build.

The server already has one read of a batch's PRs on the forge that any client may ask: the
published op `prs.get` (`src/board/api/ops.py`, `src/board/prs.py` `answer`), the board's PRs
page's own, behind the public read key as well as the private one. It reads the PRs the record
holds for the batch in `4-batch/`, running or paused or not, once per 10 s per project and batch
(`ForgeReads`), and answers one row per PR (`state`, `why`, `merged_at`, `merged_into`) and an
`error`. A row whose `why` is `merged` is a PR merged on the forge that the record does not hold
merged. On a fresh read, `answer` appends a `merged@1` line for each such row (the board's named
write, `AGENTS.md`: the PRs page's read). `status` (`src/hub/lines.py`, `watch_lines`; `src/commands/batch_status_rows.py`
`_seen_lines`) tells the hub's last read and the journal's lines, and reads no forge.

## What changes

### 1. The cause: hypotheses to prove or clear, each by a test

The Driver does not guess a fix, and time-boxes the look. The incident ran the 0.15.1 build, not
the head, so each hypothesis is first tried against the 0.15.1 behaviour: the `v0.15.1` tag, its
record and journal formats (the Driver reads the tag's code with `git show v0.15.1:<path>` or a
throwaway read-only checkout outside the repository, never in the main checkout), then, if the
hypothesis holds there, whether it still holds at the head. Order: H5 first, then H2, H3, H4 and
H6; H7 and H1 are ranked only after those (nothing about the build is inferred from the incident's
end line, see above). For each hypothesis, the Driver writes a test on a prepared state (the
`World` of `tests/forge_world.py`, `connectors.read` replaced, as `tests/test_forge_hub.py` does)
that fails at the build under test if the hypothesis is true. A hypothesis proven by a failing
test at the head is fixed in this CR, with that test as its guard; one proven only at 0.15.1 and
already gone at the head is named in the PR as fixed since, with the commit that fixed it and its
test kept as a regression. One whose test passes is cleared and stays as a regression test,
parametrized with the others. One the Driver cannot
try is named in the PR as not tried. The PR's description says which hypotheses were proven,
cleared or not tried, and, if none was proven, "the cause of the three missed merges was not
found". The incident's own data (another project's journal, `server.json`, `batch.json`) is not
available (answers to the spec-writer's questions, 4): the cause comes from these tests only, and
"not found" is an accepted result; the rest of the CR ships.

- H5, first: a hub of another build. The hub is the surface server, started by whichever
  session's watcher or board started it, and keeps running that build until a version bump or a
  restart (`AGENTS.md`). The incident's journal had an `arrived@1` line "unknown to this
  chantier" (`status` of that session), the sign of processes of different builds on one surface.
  Check what the 0.15.1 hub does with a batch record, journal and `merged@1` payload written by
  another build (`Merged1`, `set_aside`: a refused event is set aside and only named in the
  entry's `skipped:` error), and the reverse.
- H2, one bad link poisons a project's whole read. `connectors.read` (`src/connectors/__init__.py`)
  raises `NOT_ONE_REPOSITORY` when the links are not of one repository, `connectors/run.py` raises
  when the answer holds any GraphQL `errors`, and `node()` raises "the forge does not show #n" for
  one PR it cannot see. Any of these fails the read of every PR of that project, so no
  `merged@1`, with only the hub entry's `error` as trace. The batch's own PR links are not
  filtered by repository (only waits are, `hub/waits.py` `split`).
- H3, one failure starves the cycle. `Hub.cycle` runs `_project` for each project with no guard
  around a non-`ChantierError` exception, and `_project` calls `interests.collect` (not
  `collect_each`): a provider that raises (the waits or issue provider, on a CR folder or wait it
  cannot read) skips the batch provider's events for that project, and an exception skips the
  projects after it in the same cycle.
- H4, a hub that sees no client while a watcher runs. `PushLoop._send` unsubscribes a subscription
  whose sink raised once ("a watcher that is gone"), while the watcher's link (`hub/feed.py`
  `LinkFeed`) goes on believing it is subscribed; `status` then says `idle (no client subscribed)`
  with a watcher lock held, as in the incident. Also: a watcher linked to a process that is not
  the hub's (`hub/watch_confirm.py`) and a long-poll client that stops polling.
- H6, a duplicate key that hides a new merge. `merged@1`'s key (`hub/schemas.py`) is
  `("merged", batch, cr, bool(landed_with))` and `journal.append` skips a line "already there":
  it does not include `pr`, so a CR that comes back with a new PR in the same batch never gets a
  second line. Lower probability for CR-481, CR-482 and CR-483 (each their first PR as far as the
  report says); prove or clear it.
- H7, ranked only after the five above: a batch the record does not let anyone follow. The hub
  reads only the PR links the record holds for CRs that have not ended. A CR handed back, or a PR
  opened, with no `pr` link in `batch.json` (`ship` not run, or its record lost), or a batch
  `paused` whose every recorded link belongs to an ended CR, gives `followed_batch` `None`: no
  read, no event and no word. The Driver reads `ship`, `handback` and `round` for whether a CR can
  reach a ready hand-back with no PR link in a batch whose PRs are the merge path, and states the
  answer in the PR. If it can, the fix is a refusal or a `next:` word in the rails that already
  gate the hand-back (`rails.py`), never a new tool.
- H1, ranked with H7: a silent unreadable batch. `batch_prs.followed_batch` swallows `OSError`,
  `ValueError` and `ChantierError` from `read_batch_json` and answers "no batch". The hub then
  reads nothing for the project, and the watcher's `_flight` also sees no batch. A batch record
  written by a newer build that an older hub's models refuse is the case to build the test from.

Whatever is proven, the fix meets these, so the failure is never silent again:

- A project whose batch record cannot be read, or whose forge read fails, says so in the `hub`
  entry's `error` (the field `status` already prints as `last read failed at <t>: <text>`), not
  as "no batch". A batch record that cannot be read is reported, never read as "no batch", in
  `status` too (answers to the spec-writer's questions, 2).
- One project's failure, one provider's failure and one unseen PR never stop the events the
  other projects, the other providers and the other PRs of the same read can give; the one failing
  is named in the entry's `error`.
- A watcher that runs, linked to the recorded server, is counted by the hub as a client until it
  ends or the link is lost.
- No published journal type or payload changes (`merged@1` stays as published).

### 2. The safety net: the watcher asks the server for one read, when the hub may have missed one

The watcher does not read the forge itself, and `AGENTS.md` gets no new exception (answers to the
spec-writer's questions, 1). It asks the surface server it is linked to, for the batch's PRs read
on the forge: the existing op `prs.get` (project = this project, no batch id, so the batch in
`4-batch/`), with the key it holds. The call goes through `Board` (`src/hub/feed.py`, the one class
of the watcher's reaches, which tests replace whole: a new method there), over HTTP, with a wait of
30 s of its own. Each check is one ask; no retry. No op is added, no forge reader is added to the
watcher, no published API changes (answer to the spec-writer's last question: keep `prs.get`).

When it asks (answers to the spec-critic's findings, 2). A batch in flight never ends the watcher
on `IDLE` (`Watch._idle`, commit `2b812690`), so the net cannot wait for that end alone; it asks:

- at the `IDLE` end (`src/hub/watch.py`, `Watch.lines`, reason `IDLE`), the Chief of Staff's and
  the Foreman's watcher alike, before the end line, always (nothing is gated: that end is the
  watcher's last word);
- and, only while the hub is idle (`state.live_entry(git_dir, HUB)` has `idle`) or its last read of
  the project is stale (the project's `read_at` in that entry absent, or older than three cycles,
  `3 * hub_times.cycle_s()`, the same bound as Part 3, taken for the owner): once at each `--stream`
  `still watching` telling (`Watch.tell`), and once at each `events.wake_every` wake (the moment
  `Watch.poll` passes `since + wake_every`, the Foreman's watcher timer included), and no sooner
  than `events.wake_every` after the last check. A plain (non-`--stream`) watcher that passes such a
  wake with its batch still in flight keeps running; the line it has for the steering session is
  held and printed with its next block or its end line, never dropped. A merge already told by a
  check is not told again by a later one in the same run of the watcher.

What the watcher prints, and nothing else:

- For each row of the answer whose `why` is `merged` (merged on the forge, not held merged by the
  record), one line, before the end line at an end and before the `still watching` line at a
  telling: `watch: forge check: <cr> <pr> merged on the forge at <t> into <base>, not recorded:
  check the forge, then order merged <cr> --epoch <n>` (`into <base>` as `schemas.merged_text`
  words it, the `into_cr` form included). One constant in `src/hub/watch_lines.py`, as the other
  lines are.
- When the check cannot be made, one line and never silence: `watch: forge check not made: <why>`,
  `<why>` being, in one line, the failing link (no live recorded server, the server not answering
  in 30 s, a refusal with its sentence) or the answer's own `error` (the forge read failed: no row
  of that answer is told, as the rows are then the last good read's). A batch the answer does not
  show (none in `4-batch/`) prints nothing.
- Nothing when the check finds nothing.

The check is never made at an `EVENTS` end, a `SEAT` end or an `END` (a refusal), nor in `--once`;
at a `--stream` telling or an `events.wake_every` wake it is made only under the gate above. The net
appends nothing to the journal of its own and records nothing in the batch (answers to the
spec-writer's questions, 3): it prints. One consequence is the server's, as it is today and
unchanged by this CR: the server's own read for `prs.get` leaves one `merged@1` line for a merge
the record does not hold (`prs.answer`, the board's named write), so the watcher started again
from its cursor may tell the same merge once more, which the steering session reads as it reads
any `forge saw merged` line (`references/topics/wakes-forge.md`): check the forge first, then
`order merged`; `not landed` records nothing.

### 3. The `status` line: the hub's recorded reads, no forge call

`status` makes no forge call (answers to the spec-writer's questions, 2). It reads what the hub
recorded of its last reads and the batch record. For that, the hub's project entry in
`server.json` (`src/hub/state.py`, the `hub` entry's docstring and `hub_record`) gains one field,
`merged`, replaced at each successful read of the project and cleared with the batch: one item
`{"batch", "cr", "pr", "merged_at"}` for each PR of the followed batch that the read showed merged
on the forge. An entry without the field reads as an empty list (an older hub writes none). No
other file or journal type changes.

`status` (`src/hub/lines.py`, `hub_line`, for the batch the hub follows, as today; the lines of
`watch_lines` that `commands/batch_status.py` and `batch_status_since.py` print) adds:

- one line per CR in that `merged` list whose PR is the CR's recorded link, that the record does
  not hold merged (`ENDED`) and for which `journal.seen_merged` finds no `merged@1`:
  `forge hub: <cr> <pr> merged on the forge at <t> in the hub's last read, the journal has no
  merged line for it`, then the sentence for the steering session the hub's `forge saw merged`
  line carries (check the forge, then `order merged`). The Driver reads the journal as
  `_seen_lines` does; this adds no second read where one is already made.
- on the hub's own line, when the batch is followed and the hub's last read of the project is
  absent (the hub is `none running`, `idle`, or the entry has no `read_at`) or older than three
  cycles (`3 * hub_times.cycle_s()`, 60 s at today's 20 s; a value taken for the owner), a clause,
  in one line: `; its last read of the forge is <t> (none yet), so a merge since then is not
  shown here`. The existing `idle (no client subscribed)` wording stays.
- a `batch.json` that `status` cannot read is a line of its own naming the error, never "no batch"
  (the command already holds the record `d` for the hub's lines; the Driver checks what it does
  for an unreadable one and keeps it a reported error).

No new field in `STATUS.json` (so the board pane's screenshot rule of `AGENTS.md` does not
apply); the lines go where `watch_lines`'s lines go today (the Driver reads `status/write.py` and
says in the PR whether `STATUS.md` carries them).

### 4. Documents (keep each true; add a sentence only where an old one becomes false)

- `src/hub/state.py`'s module docstring: the `hub` entry's per-project fields gain `merged`.
- `src/hub/watch.py`'s module docstring: "It reads no journal file and no forge" stays true; it
  gains that, at its `IDLE` end and, under Part 2's gate, at a `still watching` telling or an
  `events.wake_every` wake, it asks the server for one `prs.get` read and prints what it shows.
- `skills/chantier/references/topics/watcher-lines-p2.md`: its sentence for the `no event for
  <name> in 2 h` line ("start it again at once, say nothing") becomes false when a `watch: forge
  check:` or `watch: forge check not made:` line comes before it: add the one
  sentence (act on a missed merge as on `forge saw merged`; a check not made is told to the user
  once, in one line). `watcher-events-p2.md` line 6 stays true.
- `AGENTS.md`: the Driver greps its sentences about who reads the forge and what the hub records;
  "each watcher ... never reads the journal file or the forge" stays true, and so does the hub's
  "last reads" record. An edit only where one becomes false; it says in the PR that none was
  needed, if so.
- `references/concepts.md`, `references/topics/wakes-forge.md`, the `board*` topics and
  `docs/web-board.md`, `docs/planning-folder.md`: searched for a sentence about who reads the
  forge or what `status` tells of it; edited only where it became false.

## Decisions of `02-answers.md`

- Answer 1 (the owner, 2026-12-01, "On grille tout ça et on empile pour cette nuit"): grilled in
  the night's lot, restatement without objection: find why the hub missed three merges in a row
  (cause unknown); a safety net (when a watcher ends on its 2 h quiet or the hub is idle, the open
  PRs of the batch are checked on the forge and a missed merge is reported); `status` names a CR
  whose PR is merged on the forge with no `merged` event. Parts 1, 2 and 3 above are that, and
  nothing else.
- Answer 2, hub-Q1 (2026-12-01, the owner): scope A, the cause, the safety net and the `status`
  line; if the cause stays unfound, the net and the line still ship and the CR says so (Part 1).
  Destination: the running batch, batch-33.
- Defaults for the night (2026-12-01, the Chief of Staff, on the owner's "Stop les questions", from
  an advisor that read the code at 5776b305; an open point takes the default, taken for the owner):
  the watcher never reads the forge itself, the net is one read asked of the server when the
  watcher ends on its 2 h quiet, and, per the critic's finding 2, at the other moments of Part 2; `status` reads the hub's recorded last reads and makes no
  forge call (Part 3); the cause stays unfound after a time-boxed look: ship the net and the line,
  and say so (Part 1); a card sentence only where an old one becomes false, an `AGENTS.md` edit
  only where a rule becomes false, tests parametrized in existing files within the 30 s allowance
  of `just test`, a cause unfound said in Known gaps (Parts 4 and Evidence); a watcher page of the
  cards edited: declared after CR-520 (the Order note above).
- Answers to the spec-writer's four questions (2026-12-01, the Chief of Staff, cautious defaults
  for the owner): (1) the watcher asks the server for one read at its quiet end, and prints one
  line saying why when it cannot (Part 2); (2) `status` reads the hub's recorded reads and the
  batch record, names a merged-with-no-event CR or says in one line the hub's read is absent or
  stale, and reports an unreadable batch record (Part 3 and Part 1's last bullets); (3) the net
  prints only (Part 2); (4) the incident's data is not available: "not found" is accepted (Part 1).
- Answer to the spec-writer's last question (2026-12-01, the Chief of Staff, cautious default for
  the owner): keep `prs.get` as the server's existing behaviour, with no new op and no change to
  the published API; the net adds no journal line of its own (the line `prs.get` leaves on a fresh
  read is the server's, Part 2). The CR joins `after CR-520`, as the Order note says.
- Answers to the spec-critic's five findings (2026-12-01, the Chief of Staff, the critic's
  recommended options, for the owner): (1) the hunt starts from the 0.15.1 behaviour, H5 first,
  then H2, H3, H4, H6, H7 and H1 ranked after, and nothing is inferred from the incident's end line
  (Part 1, and "What the code does today"); (2) the net also runs once at each `--stream`
  `still watching` telling, at each `events.wake_every` wake and at the Foreman's timer, only while
  the hub is idle or its read of the project is stale, and still prints only and appends nothing
  (Part 2); (3) `status` is as Part 3 says, and it cannot name a merge the hub never read, which
  Known gaps say plainly, the net being the cover (Known gaps below); (4) the `prs.get` answer is
  in the list above, and the section of questions holds none; (5) one CR, not a split: the cause
  hunt, the net and the `status` line ship together, and if the hunt ends as "not found" within its
  time box, the net and the line still ship and the CR says so (Part 1).

## Known gaps (for the PR's description, said plainly)

- `status` reads the hub's recorded reads: it cannot name a merge the hub never read (a hub idle,
  or one that missed the PR). The watcher's net of Part 2 is the cover for that case; `status`
  says in one line, on the hub's line, when the hub's read is absent or stale.
- The net asks the server for a read, so it works only while a server answers; when none does, it
  says so in one line (Part 2) and cannot find the merge.
- If no hypothesis is proven: "the cause of the three missed merges was not found".

## Out of scope

- The `arrived@1` "unknown to this chantier" side note: only looked at as a sign of H5; fixed here
  only if H5 proves a defect of this change's own area (the hub).
- A new journal type, a payload change, a new op or a change to the published API, or a change to
  the board's PRs page (`board/prs.py`), the reading of `merged@1` by `order merged`,
  `chain_check`, `driver` or `facts`.
- The net recording anything of its own: no `merged@1` appended by the watcher or `status`, no
  `order merged`, no message to an agent, no batch record write. The steering session records, as
  today.
- A forge read in the watcher or in `status`, and an `AGENTS.md` exception for one.
- A PR the record holds no link for: the net and the hub read only the links the record names
  (H7 is looked at; a hand-back with no link is a rail, if the Driver finds it can happen).
- A timer or a heartbeat that makes the hub read while no client is subscribed (the user's own
  rule of 2026-11-21 stands: the hub reads only while observed, or `--forge-always`).
- A change to the Foreman's watcher timer or to the `events.wake_every` rule themselves: the net
  only rides on their existing moments (Part 2); it moves none.

## Evidence

- Tests, parametrized and offline (`connectors.read` and `Board` replaced; no test reaches a
  forge or a server, none sleeps), in the existing files (`tests/test_forge_hub.py` and
  `tests/test_watch_events.py`, `tests/test_watch_foreman.py` with `tests/watch_fakes.py`, the
  `status` tests that already cover the hub's lines), within `just test`'s 30 s allowance:
  - Hub: one case per hypothesis H1 to H7, as Part 1 says; the entry's `merged` field written at a
    read and cleared with the batch; one project's or provider's failure leaves the others' events.
  - The watcher's net: an `IDLE` end whose `prs.get` answer has a row `why: merged` prints the
    missed-merge line before its end line (Chief of Staff's and Foreman's); an answer with no such
    row prints nothing; a failing call (no live server, no answer, a refusal) and an answer with an
    `error` print the one `forge check not made:` line with its reason and end with the same code;
    a `--stream` `still watching` telling and an `events.wake_every` wake (the Foreman's too) make
    the call when the hub is `idle` or its read of the project is absent or stale, and make none
    when the hub is not idle and its read is recent; a merge told once is not told again by a
    later check of the same run; an `EVENTS` end, a `SEAT` end, an `END` and `watch --once` make no
    call (assert the fake `Board`'s call is not made); no test makes the watcher read the forge or
    the journal file, and none appends to the journal.
  - `status`: the merged-with-no-event line when the hub's `merged` list holds a CR the record and
    the journal do not; none when the journal has the line, or the record holds the CR merged; the
    absent-or-stale clause with the hub `idle`, `none running`, with no `read_at` and with a read
    older than three cycles, none with a recent read; an unreadable `batch.json` named; no call to
    the forge (assert `connectors.read` is not called); an entry with no `merged` field (an older
    hub) reads as none.
  - Every existing test of `status` and of the watcher that has a PR link stays offline.
- `just check`, and `just eval-dry-run` (a change under the CLI's `src/`); the long gate
  `scenario` on the pipeline's ubuntu job, and locally at the PR's head (`chantier gate <cr>
  scenario`, the Windows rule of `AGENTS.md`). The Driver reads the scenario's `status` and `watch`
  calls: a scenario run reaches no real forge or server answer for `prs.get`, so any assertion on
  `status` or watcher end output that this changes is updated, not skipped.
- The PR names, for each of H1 to H7, proven, cleared or not tried, with the test and the build it
  was tried on (0.15.1 and the head); when none is proven, its Known gaps say "the cause of the
  three missed merges was not found", and they carry the two gaps above.

## Questions for the Chief of Staff

None open. Every point is settled by `02-answers.md`; the values taken for the owner (three cycles
as the stale bound, 30 s for the net's wait, the order of the hypotheses) are named where they
stand.

## Questions for the Chief of Staff

1. Answer 3 says the net appends nothing to the journal. The existing `prs.get` read the watcher
   asks for does, on a fresh read, append one `merged@1` for a merge the record does not hold (the
   board's PRs-page write, named in `AGENTS.md`, unchanged here). The spec takes it as the
   server's, not the net's, and ships no new op. If the owner wants the net to leave no line at
   all, the way is a new read-only op that answers the rows without that write (a published API
   change, the protocol file and its docs). Which: keep `prs.get` (recommended), or a new
   read-only op?
