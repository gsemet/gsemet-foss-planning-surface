# Board kanban: PRs to review panel overflows and pushes the columns down

On the web board's kanban view, in a narrow window, the PRs-to-review block is wrong in two ways, reported by the user with a screenshot (not attached here).
1. The draft PRs (the 'PRs in draft, not to merge yet' list, e.g. #78 CR-106) are drawn below the 'PRs to review' header box instead of inside that item.
2. The block has no maximum height: with several PRs it grows and pushes the kanban columns (1-pending, 2-actives, 3-done) down the page. It needs a maximum vertical size (scrolling inside) when the window is narrow.
Wanted: draft PRs inside the 'PRs to review' item; a capped height with an inner scroll so the columns stay in place; and the same behaviour on every board page. The graph page already renders its PRs-to-review well: use it as the reference and make all pages consistent (kanban, graph, any other page that shows the block). Found by the okf-schema Chief of Staff on batch-02 of okf-schema.