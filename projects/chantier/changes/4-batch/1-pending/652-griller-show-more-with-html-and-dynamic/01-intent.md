# Griller: show more with HTML and dynamic HTML, close to the current UI

Change the Griller role (its cards and the host rows) so that it uses what the host offers to show, not tell.

- As soon as a question is visual (an interface change, a layout, a flow, a comparison of options, a diagram) the
  Griller shows a rendering in the chat without waiting to be asked; the card recommends favouring visual supports and
  lets it choose the most effective, with no list of uses.
- A mock of a change to an existing interface starts from the real page (the real client's styles and components,
  its `DESIGN.md`), changing only what the CR changes, so that it reads as the real page. By default it respects the current theme and visual and never proposes something completely different, unless the user explicitly asks for a new look; variants differ in the change asked, not in the style.
- Variants: on T3 Code, one interactive `html_render` page with an A/B/C switch (a page too wide for the chat scrolls sideways at 728 px, the T3 browser tab is for a page that already has an address); the file is kept in the CR's folder. A host with no way to show it: the Griller offers
  the user the options it has (an HTML file with its path, or text) and invents no host means.
- The mock is kept in the CR's folder (`prototypes/NN-<idea>/`, the cards' one home for mocks and prototypes, same thing; a static or reduced dynamic HTML page on one or several states, explained; paths relative to the CR's folder), named in `02-answers.md`; the spec-writer
  reads it and the specification cites it as the visual reference.
- Before each round of questions the Griller gives a short recap of the current understanding (decided, open, what the
  next question settles), with a small visual when useful, so a returning human can reread it; the final question ("grilled enough?", destination) always follows a summary of what will be done and the final version of the mock; the Griller's rules sit in one help topic it must read and the Chief of Staff can read.

Out of scope: the CLI's code, the mocks already made. Destination: the running batch (batch-36).

formerly CR-652 of batch-36
