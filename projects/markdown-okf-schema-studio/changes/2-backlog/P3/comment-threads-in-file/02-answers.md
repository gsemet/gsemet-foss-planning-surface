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
15. comments-in-file-E, a JSON file whose last thread leaves: kept, with an empty list. Why: today's rule for a delete, and the issue forbids removing a sidecar silently.
16. comments-in-file-F, rename of a document with a JSON file: the file is still moved and renamed with it, as today. Why: its threads stay displayed; the move adds no thread.
17. comments-in-file-G, a selection boundary that cannot take an inline marker: the range widens to the whole top-level block. Why: the only placement that cannot change the render.
18. comments-in-file-H, Comment button over code, diagrams and math: stays absent as today; only tables become whole-block ranges. Why: comments on parts of code and diagrams are the separate item of answer 4.
19. comments-in-file-I, format details: confirmed as the specification fixes them (` resolved` on the header line, entity escaping of bodies and attributes, the ID form, ISO UTC dates). Why: they follow the issue's example and today's IDs and dates.
20. comments-in-file-J, Undo after a JSON thread was moved: accepted (Redo brings it back). Why: the Undo is the user's own act and the thread stays in the file's history.


## Owner's agreement on the approved requirements (2026-12-03, Chief of Staff session)

21. comments-in-file-A, question asked, verbatim: "#604: approuvez-vous la modification des 4 exigences REVIEW-001, -003, -012 et -015 telle que décrite dans le tableau ci-dessus?" The table held, per requirement, the before/after lines of the specification's "Requirements" section (REVIEW-015: "Insère un fil au nouveau format COMMENT autour du bloc. Les <!-- THREAD existants restent affichés, répondables et supprimables."). Answer, verbatim: "Oui, j'approuve". This is the owner's agreement required by the "Approved requirements" rule for StRS-MDOKFSTUDIO-REVIEW-001, -003, -012 and -015.
