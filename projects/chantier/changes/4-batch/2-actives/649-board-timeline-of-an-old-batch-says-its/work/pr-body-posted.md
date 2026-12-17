## Summary

Opening a past batch on the board showed "This batch's record keeps no times." on its Timeline, Gantt and Time cards tabs. The times came from a local event log that `close` deletes, and the web client hid even the two times per CR that the record kept.

Now a batch closed with this build keeps its CRs' times in its record and the three tabs draw them almost as they did while the batch ran. An older batch draws what its archived `STATUS.json` files or its record hold, says where each time comes from and what is missing. The running batch's Timeline also shows each CR once instead of twice.

## Deliverables

- **The record keeps the times.** Each CR of `5-archives/batches/batch-NN.json` gains `times`: state periods, dated rounds, the verifier's time and verdict, and every Driver run with its steps (kind, round, start; no note text). `schema` stays 1, so a running board does not turn read-only. The derivation is shared between the live board and `close` (`core/cr_times.py`).
- **A new read op `batch.times`** gives a closed batch's times on request, per CR from the first source that exists: the record's `times`, the CR's archived `STATUS.json` (dated steps only, a result word from a fixed list, never notes, agents or paths), the record's `shipped` and `ended` dates, or nothing. `project.state` carries the records without `times`.
- **The three tabs of a closed batch** are drawn from one description of the batch (live or closed): the end is the batch's closing time, no "now" line, no links, no PR column; the Timeline has one lane per CR taken with all its steps; an older batch draws one bar per CR with a mark per dated step; a line above the view names the source and what is missing, including when the step files are not on this machine.
- **One lane per CR on the running Timeline.** Lanes built from `agent` events are only the stack driver's and the QA orders'; lane colours follow the lane's place, the Gantt reads the same place.
- Docs: `docs/server-api.md`, `docs/chantier-web.md`, `docs/planning-folder.md`, and the web client's `DESIGN.md`.

Screenshots, each pair with its before (`f3b9b2b`) and after (`daadf41`) captions, are attached below: the batch-35 Timeline (old note, then bars from the archived steps), the running Timeline (CRs twice, then once), a batch closed with this build, and the closed Gantt in English.

## Blast radius

Grade: 2. Shared derivation moves between `board/` and `core/`, the batch record gains a key, and the Timeline's lanes and colours change on a running batch. The record's `schema` is unchanged and published records are never rewritten; a revert restores the previous views and leaves the extra `times` key, which older builds ignore.

## Autonomous decisions

- The `batch.times` answer carries a `file` state per CR (`ok`, `missing`, `unreadable`) and the client decides which missing files count as CRs that started.
- A closed batch's Gantt draws no dependency arrows (only the waits from `after` that the spec names).

## Known gaps

- The Gantt's dependency arrows are not drawn for a closed batch.
- A batch that mixes `record` and `record_dates` CRs shows only the `record_dates` line above the view.
- The Gantt and Time cards modules have no DOM test; the model has Node tests.
- In English the "closed" label touches the last hour tick by a few pixels on the closed Gantt.
- **UNVERIFIED:** the lead's started/returned counts on a running batch were not measured; they follow from the single lanes.
- `close` itself was not run for the evidence: a record was built with the same function on a scratch copy of the planning folder.

<details>
<summary>Details</summary>

## Changes

- Server: `core/cr_times.py` (derivation), `history.py` (`times` in the record), `board/batch_times.py` and `board/status_steps.py` (the op and the shared `STATUS.json` reader, also used by the History page), `board/state.py` (history without `times`), `board/times.py` (lane filter), `board/api/*` (op, `protocol.json`).
- Client: `js/model/batch-draw.js`, `batch-marks.js`, `batch-sources.js`, the Timeline, Gantt, Time cards views, `views/batch.js`, i18n in English and French, CSS.

## Impacts

- On a running batch: one lane per CR, other lane colours on the Timeline and the Gantt.
- Batches 17 to 35 are not rewritten; they show what their archived steps or record dates hold.

## Test plan

- [x] New or changed tests (the new modules and the op do not exist on the previous code)
- [x] Local gates at `daadf41`: the long gate `scenario` on Windows: pass; the PR's CI is the pre-push gate
- [x] Evidence: before at `f3b9b2b`, after at `daadf41` (the first five images at `5a5d76b`, the closed Gantt at `daadf41`, after the labels fix)
- [x] Review: approved at `5a5d76b` (committed as `daadf41`; the earlier round at `90de810`)
- [x] Verified at `daadf41`
- [x] CI green at `daadf41`

</details>

## Internal references

CR-649, batch-36.

![Before (f3b9b2b): batch-35 Timeline shows only a note](https://github.com/user-attachments/assets/10bdcd33-0eff-47ce-8ceb-ca6e1bb5bf6b)

![After (5a5d76b): batch-35 Timeline from the archived steps](https://github.com/user-attachments/assets/3eaa1898-f4b3-4c4a-b408-f0965e7f4422)

![Before (f3b9b2b): running Timeline, CRs twice](https://github.com/user-attachments/assets/15fad1e8-c259-42c5-a7b7-036d3c63f3c3)

![After (5a5d76b): running Timeline, each CR once](https://github.com/user-attachments/assets/2a7baf8b-29c2-46d7-b848-7eca5e3098d3)

![After (5a5d76b): a batch closed with this build, Timeline](https://github.com/user-attachments/assets/e63fbc68-34de-45c6-af5e-3ee71e8cb05e)

![After (daadf41): closed Gantt](https://github.com/user-attachments/assets/4add0205-78d5-4750-901e-0ae947fb2401)
