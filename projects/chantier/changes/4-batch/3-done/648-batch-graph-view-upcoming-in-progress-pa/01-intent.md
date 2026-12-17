# Intent

The owner loves the Graph of a batch and wants it clearer and the same everywhere: what is done on top, what
runs in the middle, what comes at the bottom, opened on what runs now. The Batch page's Graph tab (one
project) and the Batches page (several projects, CR-644) become **one view**, with one column or many.

## What the user gets

- Three full-width background bands, in this order: Finished, In progress, Coming.
- The view opens centred on the middle of the In progress band.
- Bands line up across the columns; the columns scroll together.
- Shadows at the top and bottom edges say that there is more to scroll to.
- Dragging the background moves the view, as in the Gantt.
- A button makes the columns very narrow, to see many projects at once.
- The `‹ › − +` buttons of the Timeline and the Gantt are there too.
- A legend at the bottom says that the arrows are dependencies.

## Scope

- The web client's Graph, for one project and for several, with its `DESIGN.md`. One implementation is kept.
- No change to the order of CRs inside a band or to the data read.
- Comes after CR-644 (`depends.json`) and changes it: its scroll box, its suspension and its "Recentre" per
  column become the page's.

The reference picture is `work/prototypes/D-multi-project-page.html` (invented data). A, B and C are the first
prototypes; A was chosen.
