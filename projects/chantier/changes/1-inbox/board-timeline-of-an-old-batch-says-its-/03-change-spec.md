# Change Specification: closed batches keep and show their times

Short name: `board-timeline-of-an-old-batch-says-its-`

## Goal

The user opens a past batch on the board to review how it unfolded. Today the Timeline, Gantt and Time cards tabs of every closed batch show only "This batch's record keeps no times.", as seen on batch-35 (33 CRs merged, 58 rounds).

After this change:

- a batch closed from now on keeps its CRs' times in its record, and the three tabs draw them almost as they did while the batch ran;
- an older batch shows the times its record holds, and says what is missing and why. No tab is blank.

## Cause

- The times are derived from `4-batch/events.jsonl`, which is local and never published. `close` deletes it after writing only two times per CR in the record, `shipped` and `ended`.
- The web client shows the note for every closed batch without looking at the record (`recorded()` in `js/views/batch.js`), so even the times that are there stay hidden.

Paths below are relative to `skills/chantier/scripts/cli/src/chantier/`, and `js/` and `css/` to its `clients/web/`.

## Decisions

From `02-answers.md`, all dated 2026-12-15:

| # | Decision | Where |
|---|---|---|
| Q1 | At close, the record keeps a compact version per CR: its state periods, its dated rounds and its end, enough to draw the Timeline, Gantt and time cards almost as live. The record's `schema` changes. | Parts 1 and 2 |
| Q2 | An old closed batch draws what its record holds, with an explicit reason for what is missing. Never a blank view. | Part 3 |
| Q3 | No catch-up of batches 17 to 35: no published record is rewritten, the forge is not read. | Part 3, Out of scope |
| Q4 | The three points above confirmed. The Kanban tab and the PR panel are out of scope. Destination: batch-36. | Out of scope |

Q3 replaces the "rebuilt where possible" of `intake/request.md`.

## Part 1: the record keeps the times

**Content.** In `5-archives/batches/batch-NN.json`, each entry of `crs` gains `times`. `shipped` and `ended` stay as they are, because the History page reads them.

```json
"times": {
  "segments": [{"state": "working", "from": "<ISO>", "to": "<ISO>"}],
  "rounds": [{"n": 1, "coder_at": "<ISO>", "inspector_at": "<ISO or null>"}],
  "verifier_at": "<ISO or null>",
  "verdict": "<word or null>",
  "verdict_at": "<ISO or null>"
}
```

- The values are those the live board shows for the CR at that moment: same states (`findings` for a CR handed back with no PR included), same rounds (`study: true` on a study's).
- The verifier's time and verdict are kept because the time card prints them.
- The CR's end is the existing `ended`. It is not repeated in `times`.
- A CR that was never taken has `times` with empty lists: it did not start.
- When `close` finds no event for the batch at all, the `times` key is left out: the times are not known. The two cases must stay distinct, since the views word them differently.
- `times` holds only times, states, round numbers and the verdict word: no agent, session, model or path. The record is published and the public read key can read it.

**Derivation.** One function computes these values for the live board and for `close`. `history.py` does not import `board/`, so the derivation used by both moves from `board/times.py` to `core/cr_times.py`, which already holds the shared rule for a CR's end. `board/times.py` keeps the live Timeline's lanes, and its docstring no longer says that nothing is recorded.

**Writing.** `cr_entry` in `history.py` adds `times`. It already receives the events before `close` deletes them, so the order of `close` does not change.

**Schema.** `SCHEMA` in `core/batch_records.py` goes from 1 to 2 (question 1). Records at 1 are read as before and are never rewritten. `open` writes the same number in a new batch's record. The `SCHEMA` of the STATUS files is a different one and does not change.

**Size.** On a 30-CR copy of batch-33 (1,679 events), the live times of all CRs take about 25 KB as indented JSON. Today's records go up to 38 KB.

## Part 2: a closed batch that has its times

**One input for the views.** `js/views/batch-timeline.js`, `batch-gantt.js` and `batch-timecards.js` read `state.data.batch` and `state.now` directly. They receive instead one description of the batch to draw, built from the live batch or from the record: its rows, start, end instant, lanes, and whether it is closed. The record's version is built in `js/model/history.js` or a module beside it. A live batch is drawn exactly as today.

**On all three tabs of a closed batch:**

- The end instant is the record's `closed`, never the current time. There is no "now" line, "now" button, hatched running part or pulsing point. The scale ends on a line labelled "closed" with its time.
- A period with no end is drawn up to `closed`.
- A click opens nothing, as on the closed Graph tab, so CR names are not drawn or announced as links. A PR number with a web address stays a link.
- There is no PR column. Hover, tooltips, keyboard moves, pan, zoom and the "CR column" button work as on a live batch, and the Timeline and the Gantt fill the window's height as they do there.

**Gantt.** The CR's segments, end mark, tooltips and waits, from `times.segments`, `ended` and `after`. A CR never taken keeps the "Not started" cross. A CR has the same colour on the Gantt and on the Timeline.

**Timeline.** One lane per CR taken, built from the kept times:

- each `working` period is a Driver run;
- its blocks are the Driver up to the first round, then each Coder (or Study) and Inspector from the rounds' times, and the Verifier from `verifier_at`;
- after a run, the dashed wait carries the result given by the next state: blocked, or ready for `draft`, `ready` and `findings`;
- the lane ends with the badge of how the CR ended.

The record does not keep the gate and review steps, the Investigator, an earlier Verifier run, the stack driver's and QA drivers' lanes, or the batch's pauses. A Driver restarted without a hand-back shows as one run, and a long pause is not folded. One line above the view says so: "Drawn from the batch's record: gates, the stack and QA drivers and pauses are not kept." (question 2)

**Time cards.** The same card as live: each round's stamped lines, the verifier and its verdict, the PR, the cost, and the stamp of how the CR ended.

## Part 3: an older batch

What the 35 published records hold, checked on 2026-12-15:

| Batches | Times in the record |
|---|---|
| 01 to 16 | none |
| 17 to 29 | the batch's `opened` and `closed` (batch-20 was never closed and is not shown) |
| 30 to 35 | also `ended` for every CR, and `shipped` for every CR that had a PR |

In batches 31, 32 and 34, 20 CRs have `ended` without `shipped`: 19 dropped, and one done with no PR.

The level is decided from the keys present, CR by CR, never from the batch's number or the `schema`.

| The record has | Timeline and Gantt | Reason shown above the view |
|---|---|---|
| `shipped` and `ended` | one bar per CR, from its PR's opening to its end, with the end mark | "This batch was closed before chantier kept its CRs' times. Each bar runs from the PR's opening to the CR's end; the work before the PR and the rounds' times are not recorded." |
| `ended` only | the end mark alone, with no bar (question 3) | the same line; the mark's tooltip adds "Start not recorded" |
| only the batch's `opened` and `closed` | one bar for the whole batch, with both dates | "This batch's record keeps only when it opened and closed. Its CRs' times were not recorded." |
| no time | no drawing | "This batch was closed before chantier recorded any time. The Graph tab shows its CRs." |

- The bar's tooltip says "PR opened to end", never a state: the record does not know the states in between.
- On the Timeline these bars are not agents, so the lead's lane and its count of agents are not drawn.
- **Time cards**: at every level, one card per CR with what the record has: number of rounds, PR, cost, and its end when known. The rounds' lines are replaced by "Round times not recorded". The reason is above the cards, and for a batch with no time it ends at "recorded any time."
- `batch.times_none` is replaced by these reasons. Every new word is in both `js/i18n/en-batch.js` and `fr-batch.js`. The English above is the intended meaning; the wording may be tightened.

## Documents

- `docs/web-board.md`: the Timeline, Gantt, Time cards and closed-batch paragraphs, which say that a closed batch shows only a note.
- `docs/planning-folder.md`: what the batch record holds.
- `docs/server-api.md`: the record's number and `times`, where it describes them.
- `clients/web/DESIGN.md`: read first, then corrected in "The Batch Timeline", "The Batch Gantt" and "The Batch views" (closed batches).
- The comments in `js/views/batch.js` that say a record keeps no events.

No card, role or command changes.

## Out of scope

- The Kanban tab of a closed batch, and the PR panel.
- Rebuilding the times of batches 17 to 35, from the forge or anywhere else, and any rewrite of a published record.
- Publishing or archiving `events.jsonl`.
- `chantier live`, and the content of the History page.

## Overlap

CR-634 also changed `js/views/batch.js`. It is in `3-done`, so this CR starts from a `main` that holds it. `board/times.py` is changed by this CR alone.

## Evidence

Tests, few and parametrized, reading the shipped files at the head under test:

1. **Same times live and closed.** From one prepared batch, the `times` written by `close` equal the live board's values for each CR. Cases: merged after several rounds, blocked then resumed, dropped before its start, done with no PR, study with a PR.
2. **Known and unknown.** A CR never taken has empty lists; a batch with no event has no `times` key.
3. **Nothing private.** `times` has exactly the keys listed in part 1.
4. **Schema.** A new record carries 2; a record at 1 is read with no "newer data" finding; a record at 3 still raises it. Closing a batch leaves the older records byte for byte the same.
5. **The views' input.** For each level of parts 2 and 3, and for a record that mixes levels, the model gives the expected lanes, bars, end instant and reason, and never an empty result.
6. `tests/test_board_timeline_web.py` asserts today's note for a closed batch: that assertion is replaced. The live cases of the Timeline, Gantt and History tests pass unchanged.

On a real board, the Verifier opens the three tabs on:

- a batch closed with this build: they match what the same batch showed just before its close, apart from the differences part 2 lists;
- batch-35, batch-34 (a CR with no PR), batch-25 and batch-10: each shows its level and its reason;
- the running batch: unchanged.

Screenshots before and after, by `.agents/guidelines/screenshots.guidelines.md`: the three tabs on a batch with its times, and one tab for each older level, on a wide screen and on a phone. No image shows the username or the home folder.

Gates: `just check` green on Linux, macOS and Windows; `just scenario (ubuntu-latest)` green at the PR's head, since the CLI changes; `chantier gate <cr> scenario` on Windows before the PR is called ready to merge.

## Questions for the Chief of Staff

The specification is written with the recommended choice of each.

1. **Does the record's number go to 2?** Recommended: yes, as Q1 names the `schema`. The cost: a board still running an older build becomes read-only, with its banner, once it reads a record at 2, until it is restarted. That happens at the first batch opened or closed with this change. The alternative is to add `times` and stay at 1, as was done for `shipped` and `ended`; an older board would then ignore the new key.
2. **Is the Timeline complete enough without gates, the stack and QA drivers, and pauses?** Recommended: yes, as Q1 lists only periods, rounds and end. Keeping the live Timeline's full data would make it identical to live, for about 63 KB more on the same 30-CR copy of batch-33, against 25 KB for the compact version. It cannot be added later for batches closed in between.
3. **How is an old CR with an end but no PR time drawn?** Q2 says one bar per CR for batches 30 to 35, but these 20 CRs have no start. Recommended: the end mark alone, with "Start not recorded". A bar from the batch's opening would show a duration nobody recorded.
