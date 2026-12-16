# Change Specification: closed batches keep and show their times

Short name: `board-timeline-of-an-old-batch-says-its-`

## Goal

The user opens a past batch on the board to review how it unfolded. Today the Timeline, Gantt and Time cards tabs of every closed batch show only "This batch's record keeps no times.", as seen on batch-35 (33 CRs merged, 58 rounds).

After this change:

- a batch closed from now on keeps its CRs' times in its record, and the three tabs draw them almost as they did while the batch ran;
- an older batch shows the times its archived CRs or its record hold, says where they come from, and says what is missing and why. No tab is blank.

## Cause

- The times are derived from `4-batch/events.jsonl`, which is local and never published. `close` deletes it after writing only two times per CR in the record, `shipped` and `ended`.
- The web client shows the note for every closed batch without looking at the record (`recorded()` in `js/views/batch.js`), so even the times that are there stay hidden.
- From batch-21 on, the archived folder of nearly every CR also holds a published `STATUS.json` with dated steps. Only the History page reads them.

Paths below are relative to `skills/chantier/scripts/cli/src/chantier/`, and `js/` and `css/` to its `clients/web/`.

## Decisions

From `02-answers.md`: Q1 to Q7 dated 2026-12-15, Q8 to Q10 dated 2026-12-16.

| # | Decision | Where |
|---|---|---|
| Q1 | At close, the record keeps a compact version per CR: its state periods, its dated rounds and its end, enough to draw the Timeline, Gantt and time cards almost as live. | Parts 1 and 3 |
| Q2 | An old closed batch draws what its record holds, with an explicit reason for what is missing. Never a blank view. | Part 4 |
| Q3 | No catch-up of batches 17 to 35: no published record is rewritten, the forge is not read. | Part 4, Out of scope |
| Q4 | The three points above confirmed. The Kanban tab and the PR panel are out of scope. Destination: batch-36. | Out of scope |
| Q5 | The times are added to the record and its `schema` stays at 1, as was done for `shipped` and `ended`, so no running board turns read-only. | Part 1 |
| Q6 | The closed Timeline leaves out the gates, the stack and QA drivers and the pauses; a line above the view says what is not kept. Q9 changes this for the gates. | Part 3 |
| Q7 | A CR with an end but no start: the end mark alone, with "Start not recorded". | Part 4 |
| Q8 | For batches 21 to 35, each CR's archived `STATUS.json` is read when present, else the batch record. The view says which source it used, and never says "never recorded" for a time that a `STATUS.json` holds. | Parts 2 and 4 |
| Q9 | The record keeps each step's kind and start for every Driver run, with no note text. | Parts 1 and 3 |
| Q10 | The "Project slots" line is not drawn in a closed batch; the note above the view names it as never recorded. | Part 3 |

- Q5 is the user's answer and replaces the `schema` change named in Q1.
- Q6 and Q7 are the Chief of Staff's choices; the user was told and did not object.
- Q8 to Q10 are the Chief of Staff's recommendations after the spec critic. They stand as decisions, and the user may flip any of them.
- Q9 is later than Q6 and keeps every step of a Driver run, gates included. The gates and reviews are therefore drawn; only their note text is lost. The stack and QA drivers and the pauses stay left out.
- Q8 is compatible with Q3: the archived files are read when the view is opened, and nothing is written.
- Q3 replaces the "rebuilt where possible" of `intake/request.md`.

## Part 1: the record keeps the times

**Content.** In `5-archives/batches/batch-NN.json`, each entry of `crs` gains `times`. `shipped` and `ended` stay as they are, because the History page reads them.

```json
"times": {
  "segments": [{"state": "working", "from": "<ISO>", "to": "<ISO or null>"}],
  "rounds": [{"n": 1, "coder_at": "<ISO>", "inspector_at": "<ISO or null>"}],
  "verifier_at": "<ISO or null>",
  "verdict": "<word or null>",
  "verdict_at": "<ISO or null>",
  "runs": [
    {
      "start": "<ISO>",
      "end": "<ISO or null>",
      "result": "<hand-back word or null>",
      "steps": [{"kind": "coder", "round": 1, "start": "<ISO>"}]
    }
  ]
}
```

- The values are those the live board shows for the CR at that moment: same states (`findings` for a CR handed back with no PR included), same rounds (`study: true` on a study's), same Driver runs and steps.
- `runs` holds every Driver run of the CR, one per `take`, with all its steps (Q9). A step's end is not stored: it is the next step's start, or the run's end. A step's `detail`, which is note text, is never stored.
- The verifier's time and verdict are kept because the time card prints them.
- The CR's end is the existing `ended`. It is not repeated in `times`.
- A CR that was never taken has `times` with empty lists: it did not start.
- When `close` finds no event for the batch at all, the `times` key is left out: the times are not known. The two cases must stay distinct, since the views word them differently.
- `times` holds only times, states, step kinds, round numbers, the hand-back word and the verdict word: no note, agent, session, model or path. The record is published and the public read key can read it.

**Derivation.** One function computes these values for the live board and for `close`. `history.py` does not import `board/`, so the derivation used by both, the Driver runs included, moves from `board/times.py` to `core/cr_times.py`, which already holds the shared rule for a CR's end. `board/times.py` keeps the live Timeline's lanes, pauses and slots, and its docstring no longer says that nothing is recorded.

**Writing.** `cr_entry` in `history.py` adds `times`. It already receives the events before `close` deletes them, so the order of `close` does not change.

**Schema.** `SCHEMA` in `core/batch_records.py` stays at 1 (Q5). A board still running an older build reads the new record, ignores `times` and stays writable. Published records are never rewritten.

**Size.** Measured on the running batch-36 (12 CRs, 25 Driver runs, 195 steps): 39 KB as indented JSON, 21 KB compact, against 10 KB and 7 KB without the runs. Today's records go up to 38 KB, so a large batch's record grows several times over. This is why part 2 keeps `times` out of the state the board pushes.

## Part 2: the board gives a closed batch's times on request

The project's state carries every closed record in `history` and is sent again at each change. `times` is left out of it there, and the steps of `STATUS.json` are not added to it.

**One new read op, `batch.times`**, with the arguments `project` and `batch`. It answers, for one closed batch, each CR's times and their source. An unknown batch, or one that is not closed, is a 404.

For each CR, the source is the first of these that exists:

| `source` | Read from | Gives |
|---|---|---|
| `record` | the CR's `times` in the batch record | everything of part 1 |
| `archive` | the `STATUS.json` in the CR's archived folder, when it has at least one dated step that is not a note | its dated steps |
| `record_dates` | the CR's `shipped` and `ended` | those dates |
| `none` | nothing | no time |

- The source is decided from what is found, CR by CR, never from the batch's number or the `schema`.
- With the source `archive`, the end is the `Merged` step, else the record's `ended`.
- From a `STATUS.json`, only the dated steps leave the server: each one's name, time, round number and result. `Note` steps are left out. The result is one word of a fixed list (`VERIFIED`, `NOT VERIFIED`, `pass`, `fail`, `stopped`, `moved`, `exempt`, `waived`, `carried`), taken from the start of the step's verdict; any other text gives no result. The step's note and the rest of the file (agent, paths, sentences) are never sent: the verdict of a gate step can hold a whole sentence.
- The History page already reads these files (`_steps` in `board/history_page.py`). Both use one shared reader.
- A missing folder or file falls to the next source. A file that is present but unreadable does too, and the answer counts it.
- The answer is kept until the planning folder changes, as the History page's index is.
- The op only reads, so the public read key may call it, and so may a board turned read-only by newer data. It joins `READ_OPS` in `board/api/ops.py`.

The web client calls it when one of the three tabs of a closed batch is opened, and keeps the answer for the page load. While it loads, or if it fails, the tab shows the existing loading and failure lines.

## Part 3: a closed batch that has its times

This is a batch whose CRs have the source `record`.

**One input for the views.** `js/views/batch-timeline.js`, `batch-gantt.js` and `batch-timecards.js` read `state.data.batch` and `state.now` directly. They receive instead one description of the batch to draw, built from the live batch, or from the record and the answer of `batch.times`: its rows, start, end instant, lanes, and whether it is closed. The closed version is built in `js/model/history.js` or a module beside it. A live batch is drawn exactly as today.

**On all three tabs of a closed batch:**

- The end instant is the record's `closed`, never the current time. There is no "now" line, "now" button, hatched running part or pulsing point. The scale ends on a line labelled "closed" with its time.
- A period, run or step with no end is drawn up to `closed`.
- A click opens nothing, as on the closed Graph tab, so CR names are not drawn or announced as links. A PR number with a web address stays a link.
- There is no PR column. Hover, tooltips, keyboard moves, pan, zoom and the "CR column" button work as on a live batch, and the Timeline and the Gantt fill the window's height as they do there.

**Gantt.** The CR's segments, end mark, tooltips and waits, from `times.segments`, `ended` and `after`. A CR never taken keeps the "Not started" cross. A CR has the same colour on the Gantt and on the Timeline.

**Timeline.** One lane per CR taken, from `times.runs`:

- each run is drawn with all its steps, as live: Driver, Investigator, each Coder (or Study) and Inspector, gates, reviews, every Verifier. A Driver restarted without a hand-back shows as two runs;
- after a run, the dashed wait carries the hand-back's result;
- the lane ends with the badge of how the CR ended.

What the record does not keep is the steps' note text, the lanes of the stack driver and the QA drivers, the batch's pauses, and the project's slots. So a long pause is not folded, and the "Project slots" line (and the surface's, when there is one) is not drawn. One line above the view says so: "Drawn from the batch's record. The stack and QA drivers, the pauses and the steps' notes are not kept; the project slots were never recorded." (Q6, Q9, Q10)

**Time cards.** The same card as live: each round's stamped lines, the verifier and its verdict, the PR, the cost, and the stamp of how the CR ended.

## Part 4: an older batch

What the 35 published records and their archived CRs hold, checked on 2026-12-16:

| Batches | In the batch record | In the CRs' archived `STATUS.json` |
|---|---|---|
| 01 to 16 | no time | no file |
| 17 to 19 | the batch's `opened` and `closed` | no file |
| 20 | never closed, not shown | - |
| 21 to 29 | the batch's `opened` and `closed` | dated steps for 125 of 129 CRs; the 4 others were dropped |
| 30 to 35 | also `ended` for every CR, and `shipped` for every CR that had a PR | dated steps for 197 of 216 CRs; the 19 others were dropped |

The dated steps are the start of each round, the PR's opening (Shipped), the long gate, the verdict, the hand-back, the blocks, what was carried, and the merge. They do not say when the Driver was taken, when a step ended, when the Inspector or the Verifier started, or when a PR left draft.

How each CR is drawn:

| Source | Timeline and Gantt | Time card |
|---|---|---|
| `archive` | one bar, from the first dated step to the end, with one mark per dated step and the end mark | each round with its start and "Inspector's time not recorded", the last verdict with its time |
| `record_dates`, with `shipped` and `ended` | one bar, from the PR's opening to the end, with the end mark | number of rounds, end |
| `record_dates`, with `ended` only | the end mark alone, with no bar (Q7); its tooltip adds "Start not recorded" | number of rounds, end |
| `none` | the CR's name, with no bar, and "No time in this batch's record" | number of rounds |

- Every card also shows the PR, the cost and the stamp of how the CR ended.
- A bar is one neutral period, never split into states: these sources do not give the states' limits. Its tooltip says "First recorded step to end", or "PR opened to end".
- A mark's tooltip gives the step's name, its result when there is one, and its time. Marks too close to each other are gathered into one that lists them.
- With the source `archive` and no end known (a CR dropped in batches 21 to 29), the bar stops at the last dated step and its tooltip adds "End not recorded".
- When no CR of the batch has a time but the batch has its `opened` and `closed`, the Timeline and the Gantt draw one bar for the whole batch, with both dates. When the batch has no date either, there is no drawing, only the reason.
- On the Timeline these bars are not agents, so the lead's lane and its count of agents are not drawn.
- The first four rules of part 3 (closed end, no link, no PR column, same moves) hold here too.

**The line above the view** names the source and what is missing:

| The batch's CRs | Line |
|---|---|
| at least one `archive` | "Drawn from the CRs' archived STATUS.json files: this batch's record does not hold its CRs' times. Each bar starts at the first recorded step; the agents' steps are not in these files." |
| some `record_dates` beside them | the same, and "For N CRs, only the dates of the batch record." |
| `record_dates` only | "Drawn from the batch record's dates: this batch's record does not hold its CRs' times. Each bar runs from the PR's opening to the CR's end." |
| none, with the batch's dates | "This batch's record does not hold its CRs' times, only when the batch opened and closed." |
| none, with no date | "This batch's record does not hold its CRs' times. The Graph tab shows its CRs." |

- When files were unreadable, the line adds "N STATUS.json files could not be read."
- No line says that a time was "never recorded" when a source holds it (Q8).
- These lines replace `batch.times_none`. Every new word is in both `js/i18n/en-batch.js` and `fr-batch.js`. The English above is the intended meaning; the wording may be tightened.

## Documents

- `docs/server-api.md`: the op `batch.times` in the table of the ops (arguments, data, sources, what is left out of a `STATUS.json`), the public key's reads, and that the records in `project.state`'s `history` come without `times`.
- `docs/chantier-web.md` (until CR-637, `docs/web-board.md`): the Timeline, Gantt, Time cards and closed-batch paragraphs, which say that a closed batch shows only a note.
- `docs/planning-folder.md`: what the batch record holds.
- `clients/web/DESIGN.md`: read first, then corrected in "The Batch Timeline", "The Batch Gantt" and "The Batch views" (closed batches).
- The comments in `js/views/batch.js` that say a record keeps no events.

No card, role or command changes.

## Out of scope

- The Kanban tab of a closed batch, and the PR panel.
- Rebuilding the times of batches 17 to 35 into their records, any rewrite of a published record or `STATUS.json`, and any read of the forge.
- Reading times out of the text of notes.
- Publishing or archiving `events.jsonl`, and recording the project's slots.
- `chantier live`, and the content of the History page.

## Overlap

| Item | State on 2026-12-16 | Shared files | What to do |
|---|---|---|---|
| CR-638, Timeline: the project's and the surface's slots | active in batch-36 | `board/times.py`, `js/views/batch-timeline.js`, `batch-timeline-lanes.js`, `js/i18n/*-batch.js`, `DESIGN.md`, the Chantier Web page | Start after it. Its slots line draws only when the batch to draw has slots; a closed batch has none (Q10). Its sentence "a closed batch keeps no events" is corrected here. |
| CR-643, Gantt: pan with the mouse | active, PR in draft | `js/views/batch-gantt.js`, the Gantt's tests | Start after it, and keep its pan on a closed batch. |
| CR-642, a maximum of workers per surface | active; CR-638 is built on it | `board/times.py`, `js/views/batch.js`, `DESIGN.md` | Start after it. |
| Inbox `batch-graph-view-upcoming-in-progress-pa` | not specified yet | `js/views/batch.js`, `DESIGN.md` | It changes the Graph tab, this CR the three others. Whichever is second rebases. |
| Inbox `web-let-the-user-collapse-the-sidebar` | in the inbox | `DESIGN.md`, i18n | It changes the width the views have: they already follow a resize. No order needed. |

CR-634, CR-637 and CR-644 also changed these files. They are merged, so this CR starts from a `main` that holds them.

## Evidence

Tests, few and parametrized, reading the shipped files at the head under test:

1. **Same times live and closed.** From one prepared batch, the `times` written by `close` equal the live board's values for each CR, runs and steps included. Cases: merged after several rounds, blocked then resumed, Driver restarted without a hand-back, dropped before its start, done with no PR, study with a PR.
2. **Known and unknown.** A CR never taken has empty lists; a batch with no event has no `times` key.
3. **Nothing private.** `times` has exactly the keys listed in part 1. The answer of `batch.times` for a `STATUS.json` whose notes, agent, paths and gate verdict hold marker texts contains none of them.
4. **Schema.** A record written with `times` carries `schema` 1 and is read with no "newer data" finding. Closing a batch leaves the older records byte for byte the same.
5. **Sources.** `batch.times` gives the expected source for: `times` in the record; a `STATUS.json`; one with no dated step but notes; one unreadable (counted); no folder; no date at all; and a batch that mixes them. The public key may call it. `project.state` holds no `times` in `history`.
6. **The views' input.** For each source, and for a batch that mixes them, the model gives the expected lanes, bars, marks, end instant and line, and never an empty result. A closed batch has no slots line.
7. `tests/test_board_timeline_web.py` asserts today's note for a closed batch: that assertion is replaced. The live cases of the Timeline, Gantt and History tests pass unchanged.

On a real board, the Verifier opens the three tabs on:

- a batch closed with this build: they match what the same batch showed just before its close, apart from what part 3 says is not kept;
- batch-35 and batch-25 (archived steps), batch-31 (CRs with steps and CRs without), batch-18 (the batch's dates only) and batch-10 (no time): each shows its source and its reason;
- the running batch: unchanged.

Screenshots before and after, by `.agents/guidelines/screenshots.guidelines.md`: the three tabs on a batch with its times, and one tab for each older kind above, on a wide screen and on a phone. No image shows the username or the home folder.

Gates: `just check` green on Linux, macOS and Windows; `just scenario (ubuntu-latest)` green at the PR's head, since the CLI changes; `chantier gate <cr> scenario` on Windows before the PR is called ready to merge.

## Questions for the Chief of Staff

1. **Older batches: one bar with marks, or state periods?** Q8 says which file to read, not how to draw it. This specification keeps Q2's "one bar per CR" and puts the dated steps on it as marks. The other reading is to cut the bar into working, blocked and handed-back periods; it looks closer to a live batch, but the first period would start late and "draft" and "ready" could not be told apart. Recommended: marks, as written.
2. **A defect on the live Timeline, found while measuring: here or apart?** `timeline()` in `board/times.py` also returns a second, step-less lane for every CR that has `agent` events. On batch-36 it returns 23 lanes: 11 CRs twice, and the stack driver. The closed view is not affected, since it draws `times.runs` only, but a live batch and its closed view will not show the same number of lanes. Recommended: fix it apart, since this CR leaves the live drawing as it is.
