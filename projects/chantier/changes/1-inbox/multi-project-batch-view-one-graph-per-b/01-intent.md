# Chantier Web: a multi-project Batches page, one graph per batch side by side

## Problem

The web board shows one project's batch at a time. With several projects running batches on one surface, there is no single place to see them all.

## Outcome

- A new page of "All projects", listed in the sidebar right below Notifications. A single project's sidebar does not list it.
- One column per running or paused batch, over every project of the surface, in the project order of the surface. No closed batch ever shows; with no open batch anywhere the page says so in one sentence.
- A column's head names the project and the batch (`chantier · batch-36`), the batch's state, the CRs merged of the total and the spend; its title opens that project's Batch page.
- A column holds the batch's graph view only (its bands, arrows, hover and card opening as on the Batch page's Graph tab). No other tab.
- Each column is centred on its CRs in progress and re-centres by itself when they change. A drag of a column suspends that column's re-centring; a "Recentre" button puts it back. With no CR in progress it centres on the boundary between the Finished and the Coming bands (else the bottom of the last finished CR, else the top of the first queued one).
- Each column scrolls vertically on its own; the row of columns scrolls horizontally. A mouse or pen drag on the background moves both ways, like the other graph and board views.
- A column keeps a fixed reading width; the row overflows and scrolls. On a phone a column takes the screen's width and the row snaps to it; the page itself never scrolls sideways (the rules of CR-634).
- No reorder and no hide of columns.
- The web client's `DESIGN.md` is kept true. The PR shows before and after screenshots, light and dark, with at least two columns.
