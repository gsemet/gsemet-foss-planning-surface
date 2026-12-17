# Answers

Q1. What is wanted? Answer: a DAG view, top to bottom, finished at the top and in progress / coming below, small CRs cards (CR, slug, title, about 150 px max), every dependency visible, a real DAG layout, the look and feel of the Batch graph; a mock before the CR (done: v2, then v3 after "the card placement is not optimal").
Q2. Which dependencies? Answer: all the declared dependencies, not only the ones that block. A stack's branch base is not a dependency and is not drawn.
Q3. Placement. Answer: the user rejected the first layout (rows by level, cards not placed with care) and approved v3 (layers, crossing-aware order, cards centred on their neighbours, long edges routed around).
Defaults taken by the Chief of Staff on the user's "do it in the running batch" (the user can flip any of them): (a) the DAG is one more view in the list of a batch's views, next to the existing graph, not a replacement; (b) a CR with no dependency at all goes in a strip at the top, wrapped, above the layers, as in the mock; (c) with several projects, one DAG per project, side by side as the Batch graph's columns are; (d) a closed batch shows the same DAG from its record; (e) the view gets the full-page button and the `z=` zoom address of CR-655 if that CR is merged first, else none.
Q4. Tab label? Answer: "DAG" in both languages.
Q5. Batches page (no tabs)? Answer: no DAG on the Batches page for now (this overrides default (c) and the writer's draft: only the DAG tab of one batch; the Batches page stays as it is).
Q6. Does the DAG zoom? Answer: yes, with `z=` in the address; so the view depends on CR-655 (full page and zoom address): it goes after CR-655 (this overrides default (e)).
Q7. Free strip order? Answer: finished first, then in progress, then coming.
Q8. Click on a card? Default taken, to confirm: opens the CR's folder as on the Graph and the Kanban (the user did not answer this one: the five questions were cut to four).

## Q9 - Click on a DAG card
Answer (owner, 2026-12-17): a click opens the CR's folder (the default the specification already holds).
