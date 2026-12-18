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

Owner's answers after the spec critic, 2026-12-15:
- move-a-text-comment-edges-Q5: where a start at the first character cannot be placed without covering more text or losing the highlight (a paragraph after a table inside a quote, after a raw HTML block, a list item after a rule), a drag of the start there is refused with "The comment cannot be placed here." and the highlight goes back.
- move-a-text-comment-edges-Q6: only visible characters count for the limit; an edge stops one visible character short of the other; a drag that changes no marker writes nothing and adds no undo step.
- move-a-text-comment-edges-Q7: a comment on a sentence that also contains an image gets grips when the passage holds some text; a comment on an image alone has none; an edge may take the whole image into the passage.
- move-a-text-comment-edges-Q8: the approved StRS-MDOKFSTUDIO-REVIEW-003 ("moves its target") covers the edges of a text passage; the glossary entry "Comment target" is updated, not only "Grip". The owner's agreement is recorded here.

Settled by the Chief of Staff (routine, 2026-12-15), the critic's other corrections:
- No text grip when the Studio mode is read-only, also when the mode changes while the page is open; add SwRS TRUST-098 to the requirements read; the code grips in read-only are filed separately.
- Name the existing test `test/session/retargetComments.test.ts:124` ("no retarget is posted for a text thread") and the reason its two assertions change; add REVIEW-086, -218, -242 and -244 to the requirements read.
- The order lists the `rewrite-requirement-texts-*` items by name (parts 1, 2, 3, 3b, 4) and says part 3b must be in batch-15 and merged first; add `2-backlog/P2/comments-on-an-element-of-a-diagram` as never in flight together (it changes `commentCompose.ts`, `commentPlan.ts`, `commentPlacements.ts`, `inFilePlacement.ts`).
- The refusal table gains the rows of REVIEW-228 S5 and REVIEW-244 S6 ("This file is read-only in VS Code."), REVIEW-228 S5 untitled ("save the document first.") and S4 invalid thread block ("Fix the thread block in the Markdown source first."), all covered by the evidence on refusals.
- When a refused drag meets another thread's popover holding a typed reply: keep that popover and the reply, put the highlight back, show the alert at the refused thread's next opening; no typed reply: the refused thread's popover replaces the other.
