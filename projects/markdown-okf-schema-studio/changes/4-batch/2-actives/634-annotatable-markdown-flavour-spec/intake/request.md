# Official specification of an annotatable Markdown flavour

# Official specification of an annotatable Markdown flavour (comments, threads, annotations)

Owner request (2026-12-16). No CR exists yet for this. Write, with the owner, an official specification of the Markdown flavour the Studio defines around annotations, in the manner of GFM (GitHub Flavored Markdown). Working names to choose between: "Rich Flavored Markdown", "Atlantic Flavored Markdown", "Annotatable Flavored Markdown" (the owner is unsure of the names; the grill proposes and the owner decides).

It specifies:
- plain HTML comments in a Markdown file;
- comment threads in a Markdown file (how a thread, its messages, its author, its date, its resolution are written);
- how a comment is attached to a passage of text, to source code (a code block, a passage of one), to internal or external images (and frames of an image), to links, to diagrams, and so on.

First step: grill only (no implementation, no code change). The specification is published in the project's documentation, on GitHub Pages.

Constraints from the owner:
- The page is HTML, but when it is pointed to or downloaded it serves the plain Markdown source; a "Copy raw text" button copies the original Markdown.
- Very didactic, with examples throughout.
- Anchored to the code (requirements and tests trace it; examples are the ones the Studio renders and are checked by tests, as for the GFM spec examples CR-623).
- Easily shared on social networks, X in particular: a good image, a title and a description, with the right meta tags (Open Graph and Twitter card), as the site's other pages.
