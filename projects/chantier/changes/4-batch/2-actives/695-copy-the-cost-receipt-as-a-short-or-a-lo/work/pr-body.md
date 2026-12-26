## Summary

On Chantier Web's Costs page, "Copy as image" copies the whole receipt. With many Change Requests that image is long to share or paste into a ticket. The button now asks on each click which version to copy: a short one without the per-CR detail, or the long one.

## Deliverables

- A two-entry menu under "Copy as image": `Short, without the detail` and `Long, the whole receipt` (French: `Court, sans le détail`, `Long, le ticket entier`). Nothing is remembered and there is no setting.
- The short image holds everything above the per-CR list, then ends like the long one: barcode, thanks and scalloped edge.
- The long image goes through the same path as before, and the receipt on the page does not change.

## Blast radius

- **1**: local and isolated; a plain `git revert` restores the previous behaviour.

Grade: 1. The change stays in the Costs page of the web client.

## Autonomous decisions

- The exact wording of the two menu entries, in both languages.
- After a copy from the menu, the focus goes back to the button; without this, the redraw moved it to an unrelated control.

## Known gaps

- The long image keeps the clear band it already has under its scalloped edge; only the short image is cropped, so that the long one stays the same as before.

<details>
<summary>Details</summary>

## Changes

All web paths are under `skills/chantier/scripts/cli/src/chantier/clients/web/`.

- `js/views/costs.js`, `css/views/costs.css`, `js/core/store.js`: the menu and its keyboard behaviour; its open state lives in the store, so a redraw keeps it open.
- `js/views/costs-image.js`: the short version removes the detail from the cloned ticket only and sizes the image to what is left.
- `js/i18n/en-costs.js`, `js/i18n/fr-costs.js`: the entry labels.
- `DESIGN.md` and `docs/chantier-web.md` describe the menu and the two versions.
- `tests/test_cost_shares_web.py`, `tests/web_cost_shares_render.mjs`: render the shipped page under Node.

## Human decisions

- The short image is everything but the detail.
- The choice is asked on every click, by a small menu; nothing is remembered and there is no setting.
- The short image keeps the ticket's foot: the barcode and the thank-you line.

## Impacts

Copying the receipt takes one more click. Where the page cannot copy an image, the button stays greyed with its tooltip, as before.

## Test plan

- [ ] New or changed tests (they fail on the previous code)
- [ ] Local gates
- [ ] Evidence: before and after
- [ ] Review
- [ ] Verified
- [ ] CI green

</details>

## Internal references

CR-695.
