## Summary

The Triage page drew a CR that sits in the Inbox inside the "Running batch" lane just because it was marked for the batch, and the Batch page of a paused batch never said why nothing moved. A card now shows only where its folder is, the grill state is a coloured dot, the last column is split into "Current batch" and "Next batch", and a paused batch says so at the top of its page.

## Deliverables

- A round grill dot on every Triage card (grey raw, amber in grill, green specified, violet automatable), also in the legend and column counts. The stage word stays in the card's grey text.
- A CR marked for the open batch stays in its own column and carries a "→ batch-N" chip. The "waiting for its spec" and "spec written: joins soon" texts are gone.
- "Current batch" lists only the batch's pending CRs, with a sub-line (how many are marked and wait for an order) and four counters: in development, finished, blocked, waiting for you. "Next batch" is unchanged.
- A paused batch shows a banner under the figures of the Batch page: "batch-N is paused", whether any CR is ready, and which CRs wait for the user and why.
- A CR can be marked for the open batch at any stage of its grill, from the board and from `triage --running-batch`. `order add` still needs a specification.
- Words in English and French, `DESIGN.md`, `docs/web-board.md`, `docs/server-api.md`, `README.md` and the scenario updated.

Screenshots (made-up demo data, light theme): the Triage page with one CR marked, and the Batch page of a paused batch with CRs waiting, before at 0e1b3d7 and after at 34507ea, attached here. The board images in `docs/web-board/` are retaken.

![Triage before (0e1b3d7)](https://github.com/user-attachments/assets/d2ec48f9-8a81-4ba1-9f4f-2093d84ea864)

![Triage after (34507ea, same code as 22ba7d1): CR marked, grill dot, Current and Next batch](https://github.com/user-attachments/assets/f523d0f3-7afb-4e1d-a704-d9dd4aa642ec)

![Paused batch before (0e1b3d7)](https://github.com/user-attachments/assets/75b169f3-5f73-48e6-9117-e2ff0d8654ae)

![Paused batch after (34507ea, same code as 22ba7d1): banner](https://github.com/user-attachments/assets/1a2131e4-6829-416e-b6d5-811561928998)

## Blast radius

Grade: 1. Web client files, one server refusal and one CLI refusal removed; a `git revert` restores the previous behaviour.

## Known gaps

- The banner variant "No CR is ready" (no ready or pending CR) is covered by the render test only, not by a capture.

<details>
<summary>Details</summary>

## Changes

- `js/triage/` (postit, columns, move, groups, fold, selection), `js/model/triage.js` and `js/model/semantics.js`: the dot, the folder-only placement, one drop rule that also reads the mark, the two lanes, and one function for "waiting for you".
- `js/views/batch.js` and `batch-paused.js`: the paused banner.
- `board/write_api.py` and `lifecycle/running_batch.py`: the "grill is not finished" refusals are removed; `declare/intake.py`: the help no longer says "grilled".
- Tests: a new Node render test, and edits to the board lane and running-batch tests.

## Impacts

Users see a marked CR stay where it is, and a paused batch explain itself. `order add` still runs only once a specification is final.

## Test plan

- [x] New and changed tests added, passing at 22ba7d1 (not run against the previous code)
- [x] Local gates at 22ba7d1: `just check-changed` pass (4504 passed, 39 skipped); long gate `scenario` pass on Windows
- [x] Evidence: before at 0e1b3d7, after at 34507ea
- [x] Review: approved at 22ba7d1
- [x] Verified at 22ba7d1 (claims on code carried from 34507ea)
- [x] CI green at 22ba7d1

</details>

## Internal references

CR-639, batch-36.
