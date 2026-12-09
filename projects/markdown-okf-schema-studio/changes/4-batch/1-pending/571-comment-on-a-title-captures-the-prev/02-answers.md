# Interview answers

Short name: `comment-title-marker`

1. comment-title-marker-Q1: **Where the markers go.** The user's selection decides ("c'est l'utilisateur qui choisit"); when the whole heading line is selected, the start marker goes right after the `#` marks (`## <!-- start -->Title<!-- end -->`), never on the previous line.
2. comment-title-marker-Q2: **Documents with the old placement.** B, repair on open or save. The specification must say which of the two (open would dirty the document), that only the misplaced marker moves and nothing else in the file changes, and that the thread stays attached.
Destination: next batch (3-ready).
3. comment-title-marker-Q3: **Repair vs settings and trust** (Chief of Staff's decision, routine gap, told in the report): the repair on save follows the rules of every other comment write (refused when `preview.showComments` is off, allowed in Restricted Mode).
4. comment-title-marker-Q4: **Setext headings** (underlined with `===` or `---`) stay out of the fix and the repair, as the spec proposes (Chief of Staff's decision, routine gap).

5. comment-title-marker-Q5: **Message when the repair is refused (`preview.showComments` off)** (Chief of Staff's decision, routine gap): no message; the save goes ahead and the misplaced marker stays.
Spec critic: no (a local bug fix covered by unit and real-window tests; the user may flip it).
Destination: running batch batch-13.
