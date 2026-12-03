# Answers

Short name: `comments-in-file`

## Series 1 (2026-12-03, the owner, in the Chief of Staff session)

1. comments-in-file-Q1, existing `.comments.json`: "JSON en lecture seule" (no migration; the old threads stay displayed, read-only). Replaces the issue's migration bullet.
2. comments-in-file-Q2, existing `<!-- THREAD`: "Un seul format" (one new format for both; the old `THREAD` is still read).
3. comments-in-file-Q3, the setting: "La fonction entière (Recommended)" (a setting turns the whole feature on or off, on by default; no more JSON storage).
4. comments-in-file-Q4, code, diagrams, tables: verbatim "Autour pour l’instant mais on fera une autre CR pour des commentaire sur des diagramme ou image ou code" (markers around the whole block for now).

## Series 2 (2026-12-03)

5. comments-in-file-Q5, when a comment is written: "Comme une édition (Recommended)" (in the open document; saved by the user or autosave).
6. comments-in-file-Q6, actions on the old JSON threads: "Déplacer à l'action" (the first action moves that thread into the Markdown).
7. comments-in-file-Q7, the tag: "COMMENT (Recommended)" (the issue's form: start and end markers and a thread block).
8. comments-in-file-Q8, the setting: "showComments étendu (Recommended)" (`preview.showComments` off also blocks creation; the file is untouched).

## Series 3 (2026-12-03)

9. comments-in-file-Q9, the JSON entry of a thread moved into the Markdown: "Retirer du JSON" (the thread then lives only in the Markdown).
10. Grilled enough: "Oui, batch-11 (Recommended)". The owner opened issue 604 to implement it directly. The follow-up for comments inside diagrams, images and code blocks is filed apart (see answer 4).

Destination: running batch batch-11.

## After series 3 (2026-12-03)

11. The owner, verbatim: "Plus de question. Lance les 2 dev". No further question to the owner on the grill: any gap the specification finds is ruled by the Chief of Staff, recorded here with its reason.

## Rulings of the Chief of Staff on the specification's gaps (2026-12-03, under answer 11)

12. comments-in-file-B, the Thread button and `/thread`: block markers around the block after which the thread is inserted, thread block below. Why: every thread keeps a range, so one format covers both (answer 2).
13. comments-in-file-C, existing `<!-- THREAD`: Reply and Delete thread keep working in the old format, no conversion. Why: a THREAD has no range to convert, and answer 2 keeps it readable.
14. comments-in-file-D, first Reply or Resolve on an orphaned JSON thread: its thread block is appended at the end of the document without markers (orphaned, "both markers are missing") and it leaves the JSON file. Why: answer 6 moves it, and the issue forbids guessing an anchor.
    Note (2026-12-03, spec-critic 2): Reopen is included, as Reply and Resolve.
15. comments-in-file-E, a JSON file whose last thread leaves: kept, with an empty list. Why: today's rule for a delete, and the issue forbids removing a sidecar silently.
16. comments-in-file-F, rename of a document with a JSON file: the file is still moved and renamed with it, as today. Why: its threads stay displayed; the move adds no thread.
17. comments-in-file-G, a selection boundary that cannot take an inline marker: the range widens to the whole top-level block. Why: the only placement that cannot change the render.
18. comments-in-file-H, Comment button over code, diagrams and math: stays absent as today; only tables become whole-block ranges. Why: comments on parts of code and diagrams are the separate item of answer 4.
19. comments-in-file-I, format details: confirmed as the specification fixes them (` resolved` on the header line, entity escaping of bodies and attributes, the ID form, ISO UTC dates). Why: they follow the issue's example and today's IDs and dates.
20. comments-in-file-J, Undo after a JSON thread was moved: accepted (Redo brings it back). Why: the Undo is the user's own act and the thread stays in the file's history.


## Owner's agreement on the approved requirements (2026-12-03, Chief of Staff session)

21. comments-in-file-A, question asked, verbatim: "#604: approuvez-vous la modification des 4 exigences REVIEW-001, -003, -012 et -015 telle que décrite dans le tableau ci-dessus?" The table held, per requirement, the before/after lines of the specification's "Requirements" section (REVIEW-015: "Insère un fil au nouveau format COMMENT autour du bloc. Les <!-- THREAD existants restent affichés, répondables et supprimables."). Answer, verbatim: "Oui, j'approuve". This is the owner's agreement required by the "Approved requirements" rule for StRS-MDOKFSTUDIO-REVIEW-001, -003, -012 and -015.

## Rulings of the Chief of Staff on the spec-critic's points (2026-12-03, under answer 11)

22. Spec-critic 1, `preview.showComments` off: the gray chips of ordinary HTML comments stay hidden as today, with the review threads; REVIEW-012's other clauses (chips, TODO toggle) are unchanged. Why: the owner approved the change as shown, so no clause they did not see removed may go.
23. Spec-critic 3, an untitled document: a comment can be written in it, as any buffer edit, and it is tested. Why: answer 5 makes a comment an edit of the open document; the "save the document first" refusal only served the comments file.
24. Spec-critic 4, an external save while a comment is unsaved: proved by a real VS Code test (save and autosave), which also states the assumption that VS Code reports the conflict and never overwrites silently. Why: the issue forbids overwriting a concurrent external save.
25. Spec-critic 7, one CR or two: one CR. Why: the owner asked to implement issue 604 directly.
Applied without a ruling: "Reply, Resolve or Reopen" in answer 14's case (spec-critic 2); the claim on renderers narrowed to those that pass HTML comments through (5); backlog item `comment-failure-messages-and-lost-drafts` named under Out of scope (6).
26. Replaces answer 23 (2026-12-03, Chief of Staff): a comment is still refused on an untitled (never saved) document, with today's text "save the document first." and today's file-only checks; StRS-MDOKFSTUDIO-REVIEW-003 keeps "a document that is not saved yet" in its list; the host test asserts the refusal. Why: it keeps the list the owner approved and today's behaviour, so the owner is not asked again.

## Amendment 1 (owner, 2026-12-04, review of PR 606)

Verbatim: "ah non, pour un tableau on peut selectionner un texte dans une cellule. c'est dans un code que l'on ne peut pas alterer, ou dans une figure, diagramme. mais les admonitions, list, nested admonition, cellule, liste dans une cellule on peut mettre les delimiteurs sans casser la syntaxe, et le fil est mis dans un block top-level. c'etait peut etre un raté de le la spec. on peut faire quoi, un amendement a la spec pour specifier ca. donc le surlignage doit couvrir ce que je t'ai décrit c'etait justement pour etre sur que ce soit bien fait."

This replaces the table part of answer 4 and every statement that a table is anchored or highlighted as a whole.

## Owner order, 2026-12-04: autonomy

Verbatim: "tu est en autonomie. tu me livres une stack tous ces changements sans me poser de nouvelle question"

Recorded by the Chief of Staff: this change is delivered in a stack (CR-543 below, CR-544 above), ready and not merged. The Chief of Staff decides the open points, the clip storyboard approval included, and reports them at delivery. Merges stay with the owner.
