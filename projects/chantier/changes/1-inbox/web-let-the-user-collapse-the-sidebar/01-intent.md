# Chantier Web: let the user collapse the sidebar

## Problem

The web board's sidebar always takes its full width. On pages with several columns (Triage, Costs), the cards are squeezed and their titles cut.

## Outcome

- A control collapses and expands the sidebar on a wide screen. Collapsed, it is a thin strip of icons: each view stays one click away, with its name as a tooltip; the project switcher and the sync state become small icons.
- The choice is remembered in the browser, the same for every project.
- On a narrow screen there is no automatic collapse: the menu moves to the bottom of the screen at a wider threshold than today's 760 px, so it triggers earlier; the threshold is chosen from the narrow-screen audit CR.
- The web client's `DESIGN.md` is kept true. The PR shows before and after screenshots, light and dark.
