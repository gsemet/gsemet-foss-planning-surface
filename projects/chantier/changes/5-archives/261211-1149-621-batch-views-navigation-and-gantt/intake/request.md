# Batch views: sideways navigation and zoom, denser Gantt with tooltip

Batch page: move sideways and zoom without a horizontal wheel; a clearer, denser Gantt.

Owner request, 2026-12-10. Verbatim (French): "dans la page batch, pour les vues qui peuvent avoir des scroll horizontal, quand j'ai pas ma souris avec la deuxieme moelle horizontal ou quand je suis sur tel je n'arrive pas a naviguer horizontallement". Priority P1, after batch-35.

Navigation (Timeline, Gantt, Kanban), chosen by the owner from four options:
- Drag the background to pan: yes.
- Left and right buttons, with the keyboard arrows: yes, and add zoom in / zoom out.
- The wheel scrolls sideways only with a modifier key held (not the bare wheel); not needed on a phone.
- A minimap: no.
- On a phone, swiping sideways does not work today for the owner; the view is not named yet and the cause is not known (not reproduced).

Gantt:
- Its colours do not look consistent with the Timeline's. Seen in the code: the Timeline colours by agent lane (`--lane-1..6`), the Gantt by CR state (`--state-*`).
- A tooltip on hovering an item of a bar (today: the browser's native SVG `<title>`).
- The left cards take much height: make them table-like rows keeping the four elements, reordered CR, state, PR, title; possibly two lines (CR and title, then state and PR, smaller or as badges). The reading must be handsome. Mock-ups asked first.
