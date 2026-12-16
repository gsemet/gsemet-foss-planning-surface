## Summary

Opening a past batch on the board showed "This batch's record keeps no times." on its Timeline, Gantt and Time cards tabs. The times came from a local event log that `close` deletes, and the web client hid even the two times per CR that the record kept.

Now a batch closed with this build keeps its CRs' times in its record and the three tabs draw them almost as they did while the batch ran. An older batch draws what its archived `STATUS.json` files or its record hold, says where each time comes from and what is missing. The running batch's Timeline also shows each CR once instead of twice.

## Deliverables

- **The record keeps the times.** Each CR of `5-archives/batches/batch-NN.json` gains `times`: state periods, dated rounds, the verifier's time and verdict, and every Driver run with its steps (kind, round, start; no note text). `schema` stays 1, so a running board does not turn read-only. The derivation is shared between the live board and `close` (`core/cr_times.py`).
- **A new read op `batch.times`** gives a closed batch's times on request, per CR from the first source that exists: the record's `times`, the CR's archived `STATUS.json` (dated steps only, a result word from a fixed list, never notes, agents or paths), the record's `shipped` and `ended` dates, or nothing. `project.state` carries the records without `times`.
- **The three tabs of a closed batch** are drawn from one description of the batch (live or closed): the end is the batch's closing time, no "now" line, no links, no PR column; the Timeline has one lane per CR taken with all its steps; an older batch draws one bar per CR with a mark per dated step; a line above the view names the source and what is missing, including when the step files are not on this machine.
- **One lane per CR on the running Timeline.** Lanes built from `agent` events are only the stack driver's and the QA orders'; lane colours follow the lane's place, the Gantt reads the same place.
- Docs: `docs/server-api.md`, `docs/chantier-web.md`, `docs/planning-folder.md`, and the web client's `DESIGN.md`.

No screenshot yet: they are taken by the verifier's pass on the three tabs.

## Blast radius

Grade: 2. Shared derivation moves between `board/` and `core/`, the batch record gains a key, and the Timeline's lanes and colours change on a running batch. The record's `schema` is unchanged and published records are never rewritten; a revert restores the previous views and leaves the extra `times` key, which older builds ignore.

## Autonomous decisions

- The `batch.times` answer carries a `file` state per CR (`ok`, `missing`, `unreadable`) and the client decides which missing files count as CRs that started.
- A closed batch's Gantt draws no dependency arrows (only the waits from `after` that the spec names).

## Known gaps

- The Gantt's dependency arrows are not drawn for a closed batch.
- A batch that mixes `record` and `record_dates` CRs shows only the `record_dates` line above the view.
- The Gantt and Time cards modules have no DOM test; the model has Node tests.

<details>
<summary>Details</summary>

## Changes

- Server: `core/cr_times.py` (derivation), `history.py` (`times` in the record), `board/batch_times.py` and `board/status_steps.py` (the op and the shared `STATUS.json` reader, also used by the History page), `board/state.py` (history without `times`), `board/times.py` (lane filter), `board/api/*` (op, `protocol.json`).
- Client: `js/model/batch-draw.js`, `batch-marks.js`, `batch-sources.js`, the Timeline, Gantt, Time cards views, `views/batch.js`, i18n in English and French, CSS.

## Impacts

- On a running batch: one lane per CR, other lane colours on the Timeline and the Gantt, the lead's started/returned counts no longer inflated.
- Batches 17 to 35 are not rewritten; they show what their archived steps or record dates hold.

## Test plan

- [ ] New or changed tests (they fail on the previous code)
- [ ] Local gates at `<sha7>`: 
- [ ] Evidence: before at `<sha7>`, after at `<sha7>`
- [ ] Review: approved at `<sha7>`
- [ ] Verified at `<sha7>`
- [ ] CI green at `<sha7>`

</details>

## Internal references

CR-649, batch-36.
