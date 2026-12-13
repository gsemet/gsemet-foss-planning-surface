Short name: `code-comments` (retarget part; answers copied from comments-on-a-passage-of-a-code-block)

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

## Questions of the specification (2026-12-10)

8. code-comments-Q1: **Approved StRS.** The owner approves the new text of StRS-MDOKFSTUDIO-REVIEW-003 as written in the specification: "Selections in diagrams, math, the properties table and open editors offer no comment; a selection inside one code block comments on that exact passage, the code left unchanged." (chosen: "J'approuve").
9. code-comments-Q2: **Older versions.** Showing such a thread as orphaned, never rewritten, is acceptable.
10. code-comments-Q3: **Move or resize.** By dragging the ends of the highlight ("Tirer les bords"), not by a Move target button.
11. code-comments-Q4: **Passage found several times.** Take the occurrence nearest to the stored position ("La plus proche"), not "not found".
12. code-comments-Q5: **Where "Target not found" shows.** The badge on the block and a line in the popover; not in the Orphaned comments box.
13. code-comments-Q6: **Set target.** With the thread popover open, selecting a passage in the code block offers "Set target"; it applies to a thread whose target is not found and to a thread on the whole code block (chosen: "« Set target » (Recommended)").
14. Settled by the Chief of Staff: two occurrences at an equal distance from the stored position, the one after is taken.

## Spec critic (2026-12-10)

15. code-comments-Q7: **Set target survives the popover.** A press outside closes the popover as today; "Set target" stays offered for the thread that was last open until the selection made in the block collapses (chosen: "Set target persiste").
16. code-comments-Q8: **Code inside a container.** Found: only the target is highlighted, not the container's text. Not found: the badge sits on the code block named by `block`. "Set target" only for a thread whose two markers stand on their own lines (chosen: "Cible seule").
17. code-comments-Q9: **Review skill.** `comment.py list` shows the target (text and position) with the passage, `SKILL.md` describes `<target>`, SwRS-MDOKFSTUDIO-REVIEW-233 is updated and a test replies into a thread with a target (chosen: "Oui, complet").
18. code-comments-Q10: **Over 10 000 characters.** No Comment button and no "Set target"; a grip stops at the limit (chosen: "Pas de bouton").
19. code-comments-Q11: **StRS-MDOKFSTUDIO-REVIEW-003.** The owner approves adding "or moves its target" to its normative sentence, with a path step (chosen: "J'ajoute et j'approuve").
20. code-comments-Q12: **Two change requests, stacked in batch-14.** (1) this one: format, create, finding again, highlight, "Target not found"; (2) retarget: grips and "Set target" (chosen: "Deux CR").
21. Settled by the Chief of Staff: the `block` rank counts only the blocks that can take a code target (fenced, tilde and indented code, `{code-block}`), never diagram fences, math or `{literalinclude}`.
22. Settled by the Chief of Staff: the page has no read-only state; no page test of one. The host refuses as today.
23. Scope of this change request: only the retarget part of code-comments-Q12 (answers 8-12 and 15-19 for what concerns moving or setting a target); it depends on comments-on-a-passage-of-a-code-block.
24. Settled by the Chief of Staff: the StRS-MDOKFSTUDIO-REVIEW-003 sentence of answer 19 belongs to this change request.

## Questions of the specification (2026-12-10)

25. code-comments-Q13: **Grips show while the thread popover is open** (chosen: "Bulle ouverte").
26. code-comments-Q14: **No keyboard way** to move a target; out of scope (chosen: "Hors périmètre").
27. code-comments-Q15/Q16: **Code inside a list or admonition.** The target is always in a block (code; later diagram, image, Vega), never in the list or admonition text, and the content is not altered with HTML comments. For code inside a list or admonition the target is moved with "Set target" (no grips there); any code block between the markers can be picked. The user: "Set target uniquement sur code, diagramme image Vega. Pas sur liste ou sur admonition. Parce que l’on ne va pas altérer le contenu avec les commentaires html"; then "oui dans ce cas on va utiliser un set target".
28. code-comments-Q17: **Prose comments** also get draggable edges, in a separate change request after this one (chosen: "Oui, CR à part"). Out of scope here. The user: "quand on sélectionne un texte mais que l’on s’est trompé on peut vouloir déplacer les bord facilement".
29. Settled by the Chief of Staff: quotes and other directives holding a code block (card, tab, figure) are treated like lists and admonitions (answer 27): "Set target", no grips.

## Spec critic (2026-12-10)

30. Settled by the Chief of Staff from answers 13, 16 and 27: "Set target" is offered for a thread that already has a target (in any container), or for a thread with no target whose markers wrap the code block itself. Never for a thread with no target that sits on a list, admonition or other container.
31. Settled by the Chief of Staff: a retarget message naming a thread the document does not hold is refused with "The document changed meanwhile. Try again.", writing nothing.
32. Settled by the Chief of Staff: with a draft in the reply box, a press outside asks Discard or Keep editing as today; the selection still offers "Set target" for that thread and the draft is kept (SwRS-218).

Apply as written (no behaviour):
- F2: the block rank counts the blocks part (1) counts (its answers 21 and 26).
- F3: the 10 000 limit is on the selected passage or target, in the unit of `MAX_BODY_LENGTH`; a grip moves by code point.
- F4: cite REVIEW-054, drop REVIEW-073 from "SwRS to update", state the any-revision rule in the new `previewCommentRetarget` SwRS.
- F5: write "decision N" for the specification's list, "answer N" only for `02-answers.md`.
- F6: add answer 29 as a decision, define "container" once, delete "see question 1", add one page check with a quote or a tab.
- F7: StRS-003's use-case diagram line gains "or move its target"; add a Rationale line "A thread of a comments file takes no target"; `approved_at` is set again on top of part (1)'s value.
- F9: add an overlaps line (CR-586 on `docs/user/review-comments.md` and `src/page/modules/`; rebase through part (1)) and name `move-a-text-comment-edges` as next in the stack.
