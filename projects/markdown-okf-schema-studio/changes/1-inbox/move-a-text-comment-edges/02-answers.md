# Answers

Grilled with the owner, 2026-12-15:
- move-a-text-comment-edges-Q1: the grips show on hover of the highlight or when the thread is selected or open; nothing permanent in the page.
- move-a-text-comment-edges-Q2: only threads on normal text inside one block (paragraph, heading, cell text). Multi-block threads and threads on images, diagrams or code keep their present behaviour.
- move-a-text-comment-edges-Q3: dragging an edge past the other edge, or out of the block, stops it at the limit (at least one character apart, inside the block). No swap, no message.
- move-a-text-comment-edges-Q4: one retarget at the end of the drag, one undo step, the same mechanism as CR-589 for code targets; nothing written during the drag.

Destination: running batch batch-15, after the requirements rework and CR-619 (the owner decides the place).
Grilled enough: yes. Spec critic: yes.

Settled by the Chief of Staff (routine gaps, 2026-12-15), answering the spec-writer's questions:
- "Selected" in Q1 means: hovered, open, or keyboard focus on its highlight.
- A drag started from hover with the popover closed: a refusal opens the thread's popover with the alert.
- Lists, quotes and notes are included when the passage stays inside one of their paragraphs or items.
- Threads of a `.comments.json` file: no grips.
- No valid place inside the line: refuse the drag with "The comment cannot be placed here." A thread whose markers stand on their own lines around one paragraph or heading gets grips too (it stays inside one block).
- The move applies without a full render, like CR-617's other comment actions; this CR runs after CR-617 (both change `inFilePlacement.ts`, never in flight together).
- Requirement ids are looked up in CR-620's mapping.
