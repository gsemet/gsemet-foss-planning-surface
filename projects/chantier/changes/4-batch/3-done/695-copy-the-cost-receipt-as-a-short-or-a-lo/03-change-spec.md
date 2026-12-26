# Change Specification: Copy the cost receipt as a short or a long image

## Goal

On Chantier Web's Costs page, "Copy as image" puts the whole receipt in the clipboard. On a batch
with many Change Requests that image is long. The user wants to choose, when copying, between the
whole receipt and a short one without the per-CR detail, to share it or paste it into a Jira ticket.

## Decisions

From `02-answers.md` (2026-12-26):

- **short-version**: the short image is everything but the detail: all that is above the per-CR
  list (head, shares, groups, split, total, budget and average).
- **every-click**: the choice is asked on every click, by a small menu with two entries, short or
  long. Nothing is remembered and there is no setting.
- **barcode**: the short image keeps the ticket's foot: it ends with the barcode and the
  "thank you · N PRs" line under it.

From the request: the long image is the whole receipt, today's image.

## The two images

| Part of the receipt, from the top                                   | Short | Long |
| ------------------------------------------------------------------- | ----- | ---- |
| Head, and the stamp of a batch that is not closed                   | yes   | yes  |
| Shares of the total                                                 | yes   | yes  |
| Steering and Drivers groups                                         | yes   | yes  |
| Split bar and its legend                                            | yes   | yes  |
| Cut line and total                                                  | yes   | yes  |
| Budget, average per CR, outside the budget                          | yes   | yes  |
| Dashed rule, "Detail · per Change Request", the CRs, their sum, the rest | no    | yes  |
| Barcode and "thank you · N PRs"                                     | yes   | yes  |

- In the short image the barcode comes right after the budget block, with its usual space above it.
- The short image ends like the long one: the barcode, the thanks, the paper's bottom padding, its
  scalloped edge and the margin around it. Its height is that of the short receipt, with no blank
  area where the detail was.
- A part the receipt does not show for a batch (no shares on an old record, for instance) is absent
  from both images, as today.

## What changes

Paths are relative to `skills/chantier/scripts/cli/src/chantier/clients/web/`, unless they start at
the repository's root. Read `DESIGN.md` there first and keep it true.

### The menu: `js/views/costs.js`, `css/views/costs.css`, `js/core/store.js`

- A click on "Copy as image" opens a small menu under the button and copies nothing. A second click
  closes it. The button keeps its label and its look, and gains `aria-haspopup` and `aria-expanded`.
- The menu has two entries, in this order. A click on one closes the menu and copies that version.
- The menu also closes, copying nothing, on Escape, on a click outside it and when the user leaves
  the page. Escape closes the menu only, not a panel open behind it, and gives the focus back to the
  button.
- Keyboard: opening puts the focus on the first entry, the up and down arrows move between the two,
  Enter copies. The model menu of the Configuration page (`openMenu`, `closeMenu` and `keys` in
  `js/views/config.js`) already behaves this way and is the pattern to follow.
- The Costs page redraws while a batch runs. A redraw does not close the menu, so its open state is
  kept outside the markup, for instance in the store beside `copying`. It is never written to the
  address or to the browser's storage.
- The menu stays inside the page at every width, and uses the existing tokens only.
- Where the page cannot copy an image (`canCopy()` is false), the button stays greyed with its
  tooltip and there is no menu. While a copy runs, the button is disabled and reads "copying…", as
  today.

### The image: `js/views/costs-image.js`

- `copyReceipt` takes the version asked. The long version follows today's path unchanged.
- The short version removes from the cloned ticket what `detail()` draws in
  `js/views/costs-receipt.js`, and only that: everything between the budget block (`.tfoot`) and the
  barcode (`.code`). It sizes the image to what is left. Today's height is measured on the ticket in
  the page, which holds the detail, so it cannot be used as it is.
- The receipt on the page never changes, not even for an instant: only the clone is cut.
- The `ClipboardItem` is still built in the click's own handler, and the ticket is still measured and
  cloned before the first `update()`. Closing the menu redraws the page, so it comes after. Otherwise
  the browser may refuse the copy, or the clone may be of a replaced node.
- The success and failure toasts keep their words, for both versions.

### The words: `js/i18n/en-costs.js`, `js/i18n/fr-costs.js`

The answers give "short or long"; the exact text below is this specification's proposal.

| Entry | English                     | French                    |
| ----- | --------------------------- | ------------------------- |
| Short | `Short, without the detail` | `Court, sans le détail`   |
| Long  | `Long, the whole receipt`   | `Long, le ticket entier`  |

### Documents

- `DESIGN.md`: "The Costs receipt" says that "Copy as image" asks for the short or the long version
  on every click and what the short one leaves out. The line of "Protected features" about "Copy as
  image" says that both versions carry the stamps. The sentence of "The touch screen" that says the
  image's output does not change stays true for the long version.
- `docs/chantier-web.md` (repository root), the "**Copy as image**" paragraph: the menu, the two
  versions, and that nothing is remembered.

## Out of scope

- Remembering the last choice, a default version or a setting.
- A download, another image format, or a text version of the receipt.
- The look and the content of the receipt on the page, its stamps, and the long image.
- Where the copy is allowed (a secure origin) and the greyed button's tooltips.
- The server, the CLI's commands and the cost figures.

## Evidence

- **C1**: A click on "Copy as image" opens the menu with the two entries, short then long, and leaves
  the clipboard untouched. After a copy, and after a reload, the next click asks again.
- **C2**: The short image holds the parts the table marks for it and none of the others, and ends
  with the barcode, the thanks and the scalloped edge, with no blank area and nothing cut. Proof: the
  PNG read back from the clipboard in Chromium, on the demo served at 127.0.0.1, for a closed batch
  (`mobile-app`) and for a batch that is not closed (`shop-api`), whose stamp must be there.
- **C3**: The long image is today's: for the same batch, the PNG at the head has the same size and the
  same content as the one copied at the base.
- **C4**: The receipt on the page is the same before, during and after a short copy, detail included.
- **C5**: The menu closes with no copy on Escape (focus back on the button, an open panel still open),
  on a click outside and on a second click on the button. The arrows and Enter work. The menu stays
  open through a redraw of the page.
- **C6**: With no clipboard support, or on an origin that is not secure, the button is greyed with its
  tooltip and no menu is drawn. A test renders the shipped `js/views/costs.js` under Node, on the
  pattern of `tests/test_cost_shares_web.py` and its `web_cost_shares_render.mjs`, for this case and
  for the open menu, in both languages.
- **C7**: The English and French words have the same keys (the existing check in
  `tests/test_cost_shares_web.py`), and `tests/test_board_design.py` passes on the changed sheets and
  `DESIGN.md`.
- **C8**: Screenshots by `.agents/guidelines/screenshots.guidelines.md`, on the demo: the button's
  area before and after with the menu open, at the laptop and phone sizes (the menu is inside the
  page), and the short and the long images side by side.
- **C9**: The gates `AGENTS.md` asks for pass. The web client is part of the CLI package, so the long
  gate applies.
