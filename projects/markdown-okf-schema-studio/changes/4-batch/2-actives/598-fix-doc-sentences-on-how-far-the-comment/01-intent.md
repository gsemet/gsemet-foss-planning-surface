# Fix doc sentences on how far the comment highlight widens

The request is `intake/request.md`; decisions and scope are in `02-answers.md`, which wins over the request.


Documentation only: several sentences say that a page selection takes less than it really does when the comment highlight widens. In each case below it takes the whole top-level block.

Left out of CR-586 (https://github.com/gsemet/markdown-okf-schema-studio/pull/675) at the user's word: "Place un CR de correction de doc en P1 pour plus tard mais fini cette tache" ("file a documentation fix CR in P1 for later, but finish this task").

Preferred wording, as the Foreman recommended after three rounds of listing exact shapes: state the limit generally (the highlight may widen to the whole block in such cases) instead of listing shapes.

Files (line numbers from the CR-586 branch at round 7): RC = `docs/user/review-comments.md`, R226 = `SwRS-MDOKFSTUDIO-REVIEW-226.md`, EX = `references/examples.md` of the writing skill.

1. RC:123-126 "A passage in the words under a heading that opens an item of a tight list (`- ## Title`, then `  plain words`; …), at top level, nested or in a quote, but not in a note or an alert: the highlight starts at the heading, or at the item above it in a nested list." Disproof: `- one / - ## Title / plain words / - next` highlights [one, Title, plain words, next]; in a quote with intro words above, it starts at those words.
2. R226:108 "…the highlight takes the definition list, or the item from its heading (from the item above in a nested list)." Disproof: probe h-nested-second-page gives [top, other, Title, plain words]: the whole list or quote.
3. RC:199-201 "Inside a note, a tab item that holds display math is highlighted alone, with its label." Disproof: a note with an opening line, then a tab-set whose tab A holds `$$`, gives [opening line, A, B, first words, other tab]: the whole note. The claim holds only for a one-tab set alone in a note.
4. R226:130 "…inside a note, a tab item that holds display math is highlighted alone, with its label (known limit)." Same disproof as 3. EX:304-305 repeats it: "(inside a note, a tab item with `$$` is highlighted alone)".

Minor: `SwRS-MDOKFSTUDIO-BLOCK-273.md:60` and `docs/user/settings.md:209`: the definition-list copy limit names only the term and first paragraph, but a selection in another definition of the same list also copies the whole list.
