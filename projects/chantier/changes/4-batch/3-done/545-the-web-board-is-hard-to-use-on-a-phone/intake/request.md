# The web board is hard to use on a phone: scroll, space, viewport jumps

The web board is hard to use on a phone: scrolling, wasted vertical space, viewport jumps

From the owner, 2026-12-01, using the web board on a phone (screenshots seen by the Chief of Staff; not copied here: they show the owner's network address). Verbatim:

« Ah rajoute une CR sur la UI car elle est pas trop exploitable en tel
- page notification: je peux pas scroll
- home page: enlever un card score pour gagner de la place et mettre le 4 cartes restantes sur une seul ligne. Enlève « écrit par le board »
- page triage: il faudra une entête sticky sur les colonnes. Et la vue « prochain batch » n'est pas visible il faut scroller beaucoup. Il faudrait que la colonne de droite soit figée en deux et on peut scroller dedans. Aussi quand je collapse une boîte P1 le viewport saute en haut à gauche
- vue batch: pareil on perd visuellement aussi plein de place verticalement. Je pense qu'on peut mieux faire. Pareil beaucoup de saut de viewport en haut à gauche régulièrement, c'est inexploitable sur tel. [The batch view's layout and its graph are a separate CR: the owner wants a separate Griller thread for them.]
- page pr: pas possible de scroller
- page historique: pareil beaucoup de perte de place vertical. Rajoute des boutons pour passer de vue chrono à « état » (mergée, à revoir, clos, …)
- page tableau de bord: je peux scroller mais pas aller en bas »

What is asked (this CR, every page but the batch view's layout and graph):
- Notifications, PR and Dashboard pages scroll fully on a phone (the last item reachable, not hidden by the bottom navigation).
- Home: drop one of the five score cards so the four left fit on one row; remove the "written by the board" card.
- Triage: sticky column headers; the "next batch" view visible without long scrolling (the right column pinned in two parts, each scrollable); collapsing a P1 box keeps the viewport where it is.
- The viewport never jumps to the top-left on a refresh or a change (reported on Triage and the Batch view); this root fix covers every page.
- History: less wasted vertical space; buttons to switch the chronological view to a "state" view (merged, to review, closed, ...).

Out of scope: the batch view's layout and its graph (vertical graph centred on the CRs in development: a separate CR after a Griller grill).
