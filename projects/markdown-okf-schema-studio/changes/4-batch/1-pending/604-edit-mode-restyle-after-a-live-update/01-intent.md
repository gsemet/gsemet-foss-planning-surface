# In edit mode, a live update restyles thousands of elements of a large document

The request is `intake/request.md`; decisions and scope are in `02-answers.md`, which wins over the request.


The owner, 2026-12-03, on accepting this as a known gap of the in-file comments change (issue 604), verbatim: "Ok pour mettre en inbox si les performances ne sont pas trop dégradé"

Found while diagnosing `SwRS-MDOKFSTUDIO-REVIEW-223` (limit: 100 elements for one saved comment). With edit mode on, on the generated review document (`test/probe/perf547Document.ts`, Chromium, 2026-12-03, prototype figures), about 3,200 elements are still restyled after the other live-update fixes. The causes existed before that change:

- the hover rules of the insert-point buttons (`editModeStyles.ts`, `...:hover + .sphinx-preview-insert-point button`): about 1,500;
- the table row and column handles (`tableRowMove.ts`, `refresh` and `position`): removed, rebuilt and placed on every content patch; about 1,700 is left when only the hover rules change. Not prototyped: handles kept for unchanged tables, or made only for the hovered table.

To grill.
