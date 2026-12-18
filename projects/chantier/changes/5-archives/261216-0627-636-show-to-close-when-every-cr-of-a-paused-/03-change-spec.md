# Costs receipt: green READY TO CLOSE stamp when all CRs ended

## Goal

On the web board's Costs page, the receipt of every batch that is not closed carries a red "NOT FINISHED" stamp. On a paused batch whose CRs have all ended, that reads as "work not done", although only the close is left, which needs the user's yes. The user met it on the Studio project's batch-14 (26 CRs merged, one done with no PR, one cancelled).

Such a batch now shows a green "READY TO CLOSE" stamp. Every other batch that is not closed keeps the red one.

## Behaviour

| Batch shown on the receipt | Stamp |
| --- | --- |
| closed | none (unchanged) |
| paused, at least one CR, none open | green "READY TO CLOSE" / "PRÊT À CLORE" |
| paused, at least one CR still open | red "NOT FINISHED" / "PAS FINI" (unchanged) |
| paused, no CR at all | red (unchanged) |
| running, even with every CR ended | red (unchanged) |

- "Open" is the existing `isOpen` of `js/model/semantics.js`: a CR that is merged, done, cancelled or abandoned has ended; any other state is open, `ready` included.
- The number merged does not count: a paused batch whose CRs were all cancelled shows the green stamp.
- The stamp does not depend on the receipt's figures: a paused batch that reads "not computed yet" follows the same table.

## What changes

Paths are under `skills/chantier/scripts/cli/src/chantier/clients/web/`, except the docs and the test. Read `DESIGN.md` there first and keep it true.

- **`js/model/receipt.js`**: the receipt object's CR lines drop each CR's `state`, so `receiptOf` gives the view one boolean (for instance `toClose`), true only for the second row of the table. It calls `isOpen`; the list of ended states is not written again.
- **`js/views/costs-receipt.js`**: `stamp(r)` returns nothing for a closed batch, the green stamp when that boolean is true, else the red one. Its comment, which speaks of one red stamp, is updated.
- **`css/views/costs-stamp.css`**: a variant class beside `.ticket .stamp` (for instance `.ticket .stamp.to-close`) sets only the border's and the text's colour, to `var(--ok-ink)`. That token is `--state-merged`, the green the board draws "done" with. Double border, tilt, opacity, place and font size are inherited, phone rule included. No new token. The sheet's header comment names both stamps.
- **`js/i18n/en-costs.js`, `js/i18n/fr-costs.js`**: one new key beside `costs.receipt_stamp` (for instance `costs.receipt_stamp_close`), "READY TO CLOSE" and "PRÊT À CLORE". `costs.receipt_stamp` keeps its words.
- **`DESIGN.md`, "Protected features"**: the stamp's line names both stamps and when each shows. The user gave their word for this change on 2026-12-15. Both stamps are protected from then on.
- **`docs/web-board.md`**, the Costs paragraph that begins "A closed batch's ticket is": it says that any batch not closed carries the red stamp, which would become false. It states both cases.

"Copy as image" needs no code: `js/views/costs-image.js` clones the ticket and already loads `costs-stamp.css`. It must carry the green stamp.

## Decisions

- **Q1, the stamp**: "READY TO CLOSE" (fr "PRÊT À CLORE"), in the green of "done", with the current stamp's shape, place and size (double border, tilted).
- **Q2, the condition**: the batch is paused and no CR is open by the existing `isOpen` rule, whatever the number merged. A running batch, or one with an open CR, keeps the red "NOT FINISHED".
- **Q3, an empty batch**: a paused batch with no CR keeps the red "NOT FINISHED"; the green stamp needs at least one CR, all ended.
- **Destination**: the running batch, batch-36.

## Out of scope

- The receipt's state pill ("paused · n/m merged").
- The rest of the Costs page, and the Home and Batch pages.
- `chantier live`, `status` and the STATUS files.
- The server and the board's API: the page already receives the batch's state and each CR's state.
- When a batch pauses or closes; the close still needs the user's yes.
- The published release notes.

## Evidence

1. A test renders the shipped modules under Node, as `skills/chantier/scripts/cli/tests/test_cost_shares_web.py` does with `web_cost_shares_render.mjs` (reused, not copied). Parametrized, it checks which stamp the receipt holds, and that it holds only that one, for:
   - paused, with one CR each of merged, done, cancelled and abandoned: green;
   - paused, every CR cancelled: green;
   - paused, one CR `ready` and the others merged: red;
   - paused, no CR: red;
   - running, every CR merged: red;
   - closed: no stamp;
   - the first case in French: "PRÊT À CLORE".
2. A test reads the shipped `costs-stamp.css` and checks that the variant uses `--ok-ink` and the base stamp still uses `--bad-ink`.
3. `tests/test_board_design.py` in the same folder stays green (`DESIGN.md`'s token table and the sheets' rules).
4. A before and an after of the Costs page on a paused batch whose CRs have all ended, laptop and phone, since the new words are longer and the stamp has its own phone rule. The after shows the stamp whole inside the ticket. The existing `costs` view of `scripts/docs_screenshots.py` shows a closed batch, so it cannot show the stamp: take the pair on a temporary copy of `docs/demo/` with a made-up paused batch, not committed, as `.agents/guidelines/screenshots.guidelines.md` asks (fixed clock, no username or home folder).
5. The PNG that "Copy as image" produces on that same batch, with the green stamp on it.
6. The project's usual gates: the PR's `check` jobs, and the long gate `scenario`, which applies because the web client ships in the CLI's package.

## Questions for the Chief of Staff

None.
