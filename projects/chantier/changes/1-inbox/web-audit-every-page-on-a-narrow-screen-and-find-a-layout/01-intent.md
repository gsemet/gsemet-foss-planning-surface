# Chantier Web: audit every page on a narrow screen and find a layout that works

## Problem

Several pages of the web board render badly on a narrow window: on Costs the sidebar takes a quarter of the width, the receipt is squeezed and the right-hand column is cut off.

## Outcome

- An audit of every page (Home, Notifications, Triage, Batch, PRs, History, Costs, Dashboard, Configuration, Help, the CR panel) at 375, 600, 760, 900 and 1100 px, with a screenshot of each defect.
- A layout organisation that works at every width: what stacks, what scrolls, what hides, and the width at which the menu moves to the bottom of the screen (the threshold `web-let-the-user-collapse-the-sidebar` needs).
- The fixes to every page, in the same CR. The web client's `DESIGN.md` is kept true; the PR shows before and after screenshots (light only: the board has no dark theme).
