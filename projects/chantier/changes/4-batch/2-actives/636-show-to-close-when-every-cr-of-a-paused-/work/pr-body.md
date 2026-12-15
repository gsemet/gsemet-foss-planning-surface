## Summary

On the Costs page, the receipt of a batch that is not closed carries a red "NOT FINISHED" stamp. On a paused batch whose CRs have all ended, that reads as unfinished work, although only the close is left. Such a batch now shows a green "READY TO CLOSE" stamp ("PRÊT À CLORE" in French).

## Deliverables

- A paused batch with at least one CR and none open (every CR merged, done, cancelled or abandoned) shows the green stamp, on the ticket and on the "Copy as image" PNG. Every other batch not closed keeps the red stamp (running, a CR still open, or no CR); a closed batch has none.
- The green variant changes only the stamp's colour (`--ok-ink`, the green of "done"); shape, tilt, place and phone rule are inherited. No new token.
- `DESIGN.md` ("Protected features") and `docs/web-board.md` name both stamps and when each shows.
- Before (03d375f) and after (0e1b3d7) of the Costs page on a paused batch whose CRs have all ended, laptop and phone, and of the copied image (demo data, fixed clock):

| | Before | After |
| --- | --- | --- |
| Laptop | ![Before, laptop](https://github.com/user-attachments/assets/37c11d6a-f64e-4762-873d-9bf01a50d64b) | ![After, laptop](https://github.com/user-attachments/assets/51cd5308-512e-468d-82d7-6cdc15b035e4) |
| Phone | ![Before, phone](https://github.com/user-attachments/assets/bf2c688f-c607-41c6-9a14-e1644eeb95ab) | ![After, phone](https://github.com/user-attachments/assets/d2b451df-ba29-4d98-9b3d-be09cb611471) |
| Copied image | ![Before, copied image](https://github.com/user-attachments/assets/b10e555f-576a-44ed-8eda-5ee67d4b7a18) | ![After, copied image](https://github.com/user-attachments/assets/a311bb3f-8401-4c71-b018-d20445b8287b) |

## Blast radius

Grade: 1. Local to the Costs receipt's stamp; a plain `git revert` restores the red stamp.

## Autonomous decisions

None.

<details>
<summary>Details</summary>

## Changes

- `js/model/receipt.js`: `receiptOf` gives the view one boolean, `toClose`, from the existing `isOpen` rule.
- `js/views/costs-receipt.js`: the stamp is none for a closed batch, green when `toClose`, else red.
- `css/views/costs-stamp.css`: `.stamp.to-close` sets the border and text colour only.
- `js/i18n/en-costs.js`, `js/i18n/fr-costs.js`: the new words.
- `DESIGN.md`, `docs/web-board.md`: both stamps named.

## Impacts

A paused batch whose CRs have all ended no longer looks unfinished on the Costs page. The receipt's state pill, the other pages and the server are unchanged.

## Test plan

- [x] New or changed tests (they fail on the previous code): a Node-rendered test of the stamp for each case (paused with every ended state, all cancelled, one `ready` CR, no CR, running, closed, French), and a check of the stamp stylesheet's colours; 5 of them fail on the base.
- [x] Local gates at `0e1b3d7`: `just check-changed` (361 passed, release notes ok); the long gate `scenario` passed locally.
- [x] Evidence: before at `03d375f`, after at `0e1b3d7` (screenshots above).
- [x] Review: approved at `0e1b3d7` (carried from `817571b`: the rebases left the patch unchanged)
- [x] Verified at `0e1b3d7`
- [x] CI green at `0e1b3d7`

</details>
