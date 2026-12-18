# Web board, Triage: three zones on the right (grill, current batch, next batch), and a paused batch explained in the Batch view

On the Triage page, the right column "Running batch" shows a CR that is "in grill" ("Validate and integrate PR 706", status "waiting for its spec… in grill"), as if it were in the batch. It is not in the batch yet. The column mixes a CR still being grilled with the batch's own CRs. On batch-15 (paused) of the project markdown-okf-schema-studio.

## The user's words (2026-12-15)

"je vois par ex que "Validate and integrate PR 706" est en in grill et apparait dans le batch alors qu il n est pas dans le batch encore" (screenshot: `triage-running-batch.png`). "tu peux mettre 3 zone a droite: grill, current batch, next batch, et expliquer dans la vue batch que le batch est paused, qu il ny a pas de CR prete pour l instant".

## Wanted

1. Triage's right side has three zones: grill (CRs being grilled), current batch (only CRs really in the batch), next batch.
2. The Batch view says, when the batch is paused, that it is paused and that no CR is ready for now.

Open for the grill: where a CR in grill that sits in `4-batch/` comes from (the card in the screenshot has an Inbox tag), what the "paused, none ready" text says when CRs are waiting on the user, drag between zones.

## Where

The web client in `skills/chantier/scripts/cli/src/chantier/clients/web/` (Triage and Batch views; reads its `DESIGN.md` first and keeps it true).

Not grilled yet; no priority set.
