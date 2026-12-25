Short name: `diagram-comments`

# Answers

1. visuals-Q1: **Code.** The commented content is not altered. The comment sits on the whole block and metadata points the thread(s) more precisely. The user: "Il faut trouver comment le faire sans altérer le code donc il faudrait mettre le commentaire sur tout le bloc mais des metadata qui donnent les metadata pour pointer plus précisément le ou les thread".
2. visuals-Q2: **Diagram.** The same, the target found by id, text or position in the source. The user: "Pareil il faut que l’on recherche par id ou texte ou position dans le code".
3. visuals-Q3: **Image.** The same, the metadata pointing one or several frames precisely. The user: "Pareil le commentaire est autour avec les metadonne pour pointer le ou les cadres précisément".
4. visuals-Q4: **Split.** Three CRs: code, then image, then diagram.
5. visuals-Q5: **Code granularity.** The exact passage, to the character.
6. visuals-Q6: **Lost target.** The thread stays on the whole block with a "target not found" mention, and the user can move or resize the target afterwards. The user: "Mention et l’utilisateur peut déplacer ou redimensionnemer s’il veut après".
7. visuals-Q7: **Destination.** The three change requests join batch-14.

Destination: running batch batch-14.
Spec critic: yes (what the user sees, a stored format, several areas).

## Questions of the specification (2026-12-10): out of batch-14, backlog P2

- diagram-comments-Q1/Q2: **No element picking in diagrams for now.** Precise targets in batch-14 are for images, SVG (inline or external) and code only. Every other diagram type is P2; a comment selects the whole diagram until then. The user: "Pas dans cette CR. Image et svg inline ou extérieur et code uniquement"; "Pas dans un diagramme. En P2 pour tous les autres types de diagramme. Ça sélectionne tout le diagramme pour l'instant".
- diagram-comments-Q3: **One element per thread.**
- diagram-comments-Q5: "Pas ici" (arrows to be asked again).
- Still open: diagram-comments-Q7 (change the element afterwards), Q9 (StRS text).
- Owner (2026-12-10): take it out of the batch.

Destination: backlog P2.

## Grill of 2026-12-25 (owner asked to do the item; marked for running batch-16)

Checked against main `ab2b3c5a`: code passages (CR-588, CR-589) and image frames (CR-590, CR-591) have shipped; the approved StRS is now `StRS-MDOKFSTUDIO-REVIEW-002` (ids renumbered). The specification of 2026-12-10 is stale on these points. Mock: `prototypes/01-pick-element/index.html`.

10. diagram-comments-Q10: **Mermaid flowcharts only** in this change (fences and directives in the document, no diagram files). Other diagrams keep the whole-diagram comment.
11. diagram-comments-Q11: **Hover outline, click on the element, then the Comment button.** No mode.
12. diagram-comments-Q12: **Boxes, arrows and subgraphs.** An arrow is identified by its two ends.
13. diagram-comments-Q13: delegated to the Griller. The user: "je ne sais pas, trouve l solution la plus generique pour tout type toute taille de diagran". Chosen: the id when the source gives one; otherwise (or when the id is gone) the exact text of the element's source; the stored position only breaks a tie between identical texts (nearest, the one after on a tie, as for code, `SwRS-MDOKFSTUDIO-REVIEW-058`); otherwise "Target not found". Works for any diagram type (no id needed) and any size (reads the source only, no drawing).
14. diagram-comments-Q14: **Moving the target is in this change**: with the popover open, click another element, then "Set target", as for code.
15. diagram-comments-Q15: **StRS text approved** by the owner (2026-12-25), for `StRS-MDOKFSTUDIO-REVIEW-002`, replacing the sentence "Selections in diagrams, ..., the code left unchanged.": "Selections in diagrams, math, the properties table and open editors offer no comment; picking a box, an arrow or a subgraph of a Mermaid flowchart comments on that element, and a selection inside one code block comments on that exact passage, the source left unchanged in both cases."
16. diagram-comments-Q16: **File a follow-up** in the inbox for the other diagrams.
17. diagram-comments-Q17: grilled enough.

Destination: running batch batch-16.
Spec critic: yes (what the user sees, a stored format, several areas).

The questions for the Chief of Staff of the 2026-12-10 specification are all settled above or by shipped precedent (highlight look, not-found popover line, not listed as Orphaned): rewrite the specification against the current main, not from the old text. A diagram that fails to draw keeps its thread on the block with the same "Target not found" badge.

## Questions of the specification of 2026-12-25

18. diagram-comments-Q18: **Picking in reading mode only.** In edit mode a click on a diagram opens the block editor as today; saved highlights still open their thread.
19. diagram-comments-Q19: **An element that already has a thread**: a click opens that thread, nothing else (no second thread, no Set target onto it).
20. diagram-comments-Q20: **Approved** by the owner (2026-12-25): in `StRS-MDOKFSTUDIO-REVIEW-002` (description and normative sentence) "text or image frames" becomes "text, image frames or a diagram element", with one more option in path S1 for picking an element.
21. diagram-comments-Q21: **Write CFM version 0.2 in this change**, with one more example and its picture (not the recommended 0.1 and a follow-up).

Question 5 of the specification (the stored text leaves the id out): accepted as the Griller's reading of answer 13, which the owner delegated; no new question.
22. diagram-comments-Q22: **Yes**: CFM 0.2 states the search for a diagram element as a rule for every tool (identity, then exact text, then position to break ties, else not found), for diagram elements only.

## Spec critic of 2026-12-25 (9 points)

23. diagram-comments-Q23: **An arrow whose end was renamed is found by its link text when it carries a label** (`-->|yes|`, `-- yes -->`), the nearest stored position on a tie (the one after at equal distance); a bare link (`-->`) stays not found. Same rule in CFM 0.2 and C4.
24. diagram-comments-Q24: **A subgraph written without an id (`subgraph Two words`) can be picked** like any other; it is tied to its source element although Mermaid invents its name; C7 gets the case.
25. diagram-comments-Q25: **`box`, `arrow` and `subgraph` serve every diagram type** (a participant or a class is a box, a message or a relation an arrow, a group a subgraph); the specification and CFM 0.2 say so. Targets are still offered on flowcharts only (Q10).
26. diagram-comments-Q26: **Two stacked changes in batch-16.** This item keeps the read side: format, source reader, finding again, highlight, "Target not found", review skill, CFM 0.2 and its pages (C1-C4, C8, C9, C11-C13, C16, C21, C22). `1-inbox/pick-an-element-of-a-flowchart` takes the write side: hover, click, Comment, create, Set target, reading mode only, the approved StRS change (answers 15 and 20), user documentation of picking, real VS Code (C5-C7, C10, C14, C15, C17, C19, C20), after this one.

Critic fixes to apply, no question (each part takes those that concern it):
- Both skill additions (`skills/review/SKILL.md`, limit 160 lines, filled to 160 by CR-689 of batch-16; the writing skill's `SKILL.md`, 178 of 179) fit the existing limits, neither raised; say where the `kind="diagram"` paragraph goes once CR-689 is in.
- Add `SwRS-MDOKFSTUDIO-REVIEW-080` (a scenario for a diagram target) and the two lines quoting its title (`-053`, `StRS-MDOKFSTUDIO-REVIEW-008`) to the requirements to update.
- C3 becomes a counted test with no clock, in its own file, on the model of `test/core/comments/inFileReadCost.test.ts` (as CR-686).
- `DELIV-038`: add it to the SwRS to update ("every version"), or limit C21's wording to what it states.
- Real paths: `src/core/preview/styles/reviewCommentStyles.ts`; `src/session/features/comments.ts` (760 lines) belongs to the Host section.

Spec critic: ran on 2026-12-25, applied by the writer's next run; none again.
