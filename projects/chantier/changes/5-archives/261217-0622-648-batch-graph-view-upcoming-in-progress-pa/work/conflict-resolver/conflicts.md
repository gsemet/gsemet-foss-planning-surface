# Conflicts, restack of CR-648 onto 146558d8

- clients/web/DESIGN.md (intro of "The Batch views"): kept both: closed Timeline/Gantt fill the height and load `batch.times` (CR-647 base), and the Graph tab fills on a wide screen, else page scroll (CR-648).
- clients/web/js/views/batch.js imports: kept `figures, recordFigures` from `batch-figures.js` (base), `graphView` imports from `batch-graph-view.js` (CR); dropped `kpi, meter, drawEdges, bindLight, graphBlock` (no longer used).
- batch.js `recorded()`: graph via `graphView` (closed, Finished band, dashed deps), Kanban note, Timeline/Gantt/cards via `lazyTab` with `batch.times` (base); `fill` = Timeline/Gantt or wide graph.
- docs/chantier-web/batch-graph-pc.png, batches-pc.png (binary): took the CR's retake (new view). They do not show the base's sidebar change; retake them if the sidebar must show.

Fast gate: `just check-changed 146558d8`: 4815 passed, 39 skipped; release-notes ok.
