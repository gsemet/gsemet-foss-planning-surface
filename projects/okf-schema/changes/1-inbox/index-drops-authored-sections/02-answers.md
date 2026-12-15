# Answers

Short name: `index-keep`

1. index-keep-Q1: **What `index` keeps of hand-written text.** A: everything that is not a generated entry: the title, the introduction, the sections and their order. Only entries change.
2. index-keep-Q2: **Entry of a new concept.** A: a default section at the end; an entry already filed in a section stays there.
3. index-keep-Q3: **A hand-written entry whose link reaches no concept.** A: kept, with a warning.
Destination: running batch batch-02.
4. index-keep-Q4: **Default section name.** Not understood by the user; replaced by the decision in answer 6 (a managed zone): there is no default section.
5. index-keep-Q5: **Order of entries.** A: an entry the user placed by hand never moves; outside the managed zone `index` touches nothing. Inside the zone the entries are regenerated (answer 10).
6. index-keep-Q6: **Deleted concept; the model.** The user: "il doit y avoir des sections protégées par des commentaires HTML pour délimiter ce qui est maintenu par les scripts et ce que l humain peut modifier". Decision: HTML comments delimit a zone that `index` maintains; the rest of the file is the author's and `index` never touches it. A deleted concept's line leaves the zone at the next `index`. This amends answers 1 to 3: Q1 (what is kept) is now "everything outside the zone", Q2 (new concepts go to a default section) is now "new concepts go into the zone", Q3 (a hand-written entry whose link reaches no concept is kept with a warning) applies to the part outside the zone.
7. index-keep-Q7: **A link to a web page or to a file that is not a concept** (`README.md`). A: no warning; only a missing file or a folder without concepts warns.
8. index-keep-Q8: **One zone or several.** The user: "oui la zone centrale c est bien". One zone per `index.md`.
9. index-keep-Q9: **An existing `index.md` without the comments, at the first `index`.** Not answered by the user; the Chief of Staff's stated default A applies unless the user objects: the text is left intact and the zone is added at the end.
10. index-keep-Q10: **Links the user adds by hand outside the zone.** The user: "ignore les liens que je mets en plus, regénère tous les items". The zone lists every concept of the folder; hand-written links outside the zone are ignored by `index` (a concept may appear in both places).
11. index-keep-Q11: **Indexes an earlier version wrote.** A: the zone replaces the list when the index holds only a title, an optional introduction and a list in the exact generated form; any other index keeps its text and gets the zone at the end. (This settles answer 9 for those indexes.)
12. index-keep-Q12: **Incomplete, reversed or repeated comments.** A: the file is left untouched, counted as `skipped`, a warning is printed, the other files go on; exit codes do not change.
13. index-keep-Q13: **Comment names.** A: `<!-- okf:index:start -->` and `<!-- okf:index:end -->`, like the existing `okf:links`.
14. index-keep-Q14: **Warning for a dead hand-written link outside the zone.** A: kept: such links do not change what the zone lists, but an entry that reaches no concept still gives the warning (answers 3 and 7).
15. index-keep-Q15: **The sentence an older version wrote in an empty root index** ("No concepts or subdirectories found."). A: the zone replaces it, as it replaces a generated list.
16. index-keep-Q16: **An unclosed fenced code block that hides the zone.** A: the same treatment as broken comments (answer 12): the file is left untouched, counted as `skipped`, a warning is printed.
