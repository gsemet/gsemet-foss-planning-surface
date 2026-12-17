# Intent

The user asks for one more view in a batch's list of views: a real DAG, top to bottom, with small cards, in the look and feel of the current Batch graph (dotted grid box, white rounded cards, state badge with icon and word, teal accent on hover, the board's tokens).

- The finished CRs are at the top; the in-progress and coming CRs below. A CR sits in the layer after the CRs it waits for.
- Small cards: CR number, state badge, slug and title (two lines), at most about 150 px wide (the mock uses 144 px).
- Every declared dependency is drawn, from the CR that finishes first (a ring) to the one that waits (an arrow). A met wait is dashed, a wait still open is solid.
- The placement must be good, as in the user's words "optimal for the DAG to be beautiful": layers ordered to cut crossings, each card near the middle of its neighbours, long edges routed through free space between cards, ports spread along a card's edge.
- Hover or focus: the CR, what it waits for and what waits for it light up, the rest dims (as on the Batch graph).

The approved mock is `work/prototypes/dag-mock.html` (v3, batch-36 snapshot of the evening of 2026-12-16; real CR numbers, the dependencies declared at that time). It holds the layout algorithm (layering, barycentre ordering with dummy nodes for edges spanning several layers, coordinate relaxation with a minimum gap), to be read as a prototype, not as the code to ship.
