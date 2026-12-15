# Web board: audit every page on a narrow screen and find a layout that works

Several pages of the web board render badly on a narrow window. On the Costs page of batch-15 (project markdown-okf-schema-studio, `costs-narrow.png`): the sidebar takes about a quarter of the width, the receipt is squeezed, and the right-hand column of buttons and cards is cut off at the edge ("Not computed yet", "Recompute", "Copy as image", the cards narrowed to a few words per line, a table's header "b… ro…" cut).

## The user's words (2026-12-15)

"je vois des pages qui rendent mal sur une vue etroite" (screenshot), "fait un audit de toutes les pages et trouve une organisation qui fonctionne".

## Wanted

1. An audit of every page of the web board (Home, Notifications, Triage, Batch, PRs, History, Costs, Dashboard, Configuration, Help, and the CR panel) at narrow widths (phone, half a screen), with a screenshot of each defect.
2. A layout organisation that works at every width: what stacks, what scrolls, what hides, with the sidebar's behaviour. Light and dark.
3. Then the fixes, on the user's word after the audit.

Related: `web-let-the-user-collapse-the-sidebar` (collapsing the sidebar, a strip of icons, answered 2026-12-15) and `web-triage-three-zones-grill-current-batch-next-batch`. The grill should decide whether the three are one change or an order of changes.

## Where

The web client in `skills/chantier/scripts/cli/src/chantier/clients/web/` (reads its `DESIGN.md` first and keeps it true).

Not grilled yet; no priority set.
