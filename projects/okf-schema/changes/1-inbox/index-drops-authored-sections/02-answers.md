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
