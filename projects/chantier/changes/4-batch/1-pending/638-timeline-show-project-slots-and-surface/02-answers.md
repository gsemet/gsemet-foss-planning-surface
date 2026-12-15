# Answers

Q1 (two lines): one line for the project's slots used over the project's slots, one for the surface's
workers over the surface limit. User's answer, 2026-12-15.

Q2 (legend): the two lines are labelled "Project slots" and "Surface slots". User's answer, 2026-12-15.

Q3 (design): boxes, one per stretch of time, as in `intake/mock-slots.html` v3. User's answer
"nickel", 2026-12-15.

Assumption of the Chief of Staff (not asked): the surface limit does not exist yet (it is the CR
`a-maximum-of-active-workers-per-surface-`, being grilled). Until the board knows a surface limit, the
Surface line is not drawn; the Project line is drawn from the batch's slots (and its changes by `order
slots`). The spec-writer settles the rest and lists what it cannot.

Destination: the running batch (batch-36), as the user asked. Grilled enough on the user's word,
2026-12-15.

Chief of Staff's decisions on the spec-writer's three questions (the user was not asked; low stakes, the writer's recommendation kept), 2026-12-15:
- Q1: the Surface line is built and tested on prepared data in this CR; its real data comes with the surface-limit CR.
- Q2: orange ("held back") is the surface-limit CR's flag; this CR draws what it is given.
- Q3: `2/?` style figures are acceptable for batch-36's early stretch; later batches record their slots at opening.

Overlap with CR-642 (surface limit), 2026-12-15, from its Griller and its answer Q12: CR-642 computes the surface's workers over time and takes the whole server part of this CR (the `open` event recording `slots`, the project series, `core/slot_series.py`). This CR keeps only the web client (two lines of boxes on the Timeline) and its docs, and is ordered after CR-642.
