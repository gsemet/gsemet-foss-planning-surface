# Copy the cost receipt as a short or a long image

Asked by the user (2026-12-26): copy the Costs receipt as an image in a short or a long version, to share it or paste it into a Jira ticket.

- "Copy as image" on the Costs receipt asks which version first.
- Long: the whole receipt, with all the detail (today's image).
- Short: only the top of the receipt.

Today the button exists and copies the whole ticket (`clients/web/js/views/costs-image.js`, `costs-receipt.js`).

Open for the grill: where the short version stops (proposed: above the "Detail" per-CR list, so head, shares, groups, split, total and foot); whether the choice is asked on every click or remembered; the batch it goes in.
