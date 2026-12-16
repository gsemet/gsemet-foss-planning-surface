# Web board: let the user collapse the sidebar

The web board's left sidebar (project switcher, the views list, the sync card, the language button) always takes its full width. On a Triage page with three columns, the cards are squeezed and their titles cut ("Validate fro…", "Make every…"). The user wants a way to reduce the sidebar to give the page room.

## The user's words (2026-12-15)

"ensuite il me faut un moyen de reduire la sidebar" (screenshot of the Triage page: `sidebar-triage.png`), "fait un CR".

## Wanted

A control to collapse and expand the sidebar. Open questions for the grill: what stays visible when collapsed (icons only?), whether the choice is remembered, the phone layout, keyboard access.

## Where

The web client's shell in `skills/chantier/scripts/cli/src/chantier/clients/web/` (reads its `DESIGN.md` first and keeps it true).

Not grilled yet; no priority set.
