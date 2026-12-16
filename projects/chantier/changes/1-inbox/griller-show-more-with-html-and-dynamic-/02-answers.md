# Answers

Grilled with the user in French, 2026-12-16. Answers recorded in English.

- **Q1. Trigger**: the Griller shows HTML in the chat as soon as a question is visual (a change of interface, a
  layout, a flow, a comparison of options, a diagram), without waiting to be asked; not only for a UI change, not
  only on request. Recommended, taken.
- **Q2. Fidelity**: a mock of a change to an existing interface starts from the real page: the Griller reads the
  real client's styles and components (the web client's `DESIGN.md`, its classes and colours) and reuses them as
  they are; the mock changes only what the CR changes. Recommended, taken.
- **Q3. Variants of a design**: how to show them depends on what the host offers; the card says it per host in the
  host rows. On T3 Code (the user asked what it offers; answered: `html_render` live inline page, `html_preview`
  PNG, the T3 browser pane with `preview_*`): the Griller shows one interactive page in the chat with an A/B/C
  switch (`html_render`), the file kept in the CR's folder; the T3 browser tab only when the page is too wide for
  the chat's ~728 px. Recommended, taken. Other hosts: no row today.
- **Q4. Hosts that show nothing in the chat** (Claude Code CLI, Copilot, the Board's headless Griller): the Griller
  proposes the way to the user ("propose to the user"): it offers the options it has there (an HTML file in the CR's
  folder with its path, opened by the user's own means, or text) and does what the user picks; it decides none
  itself and invents no host means.
- **Q5. After the grill**: the mock is kept in the CR's folder (`work/prototypes/` or `intake/`), named in
  `02-answers.md`; the spec-writer reads it and the specification cites it as the visual reference that the Coder and
  Verifier must find again. Recommended, taken.
- **Q6. Which uses**: do not list them. The card recommends that the Griller favour visual supports (diagrams,
  mocks, comparisons, whatever is most effective) so that the human understands, and lets the Griller choose.
- **Q7. Recap before each round of questions** (user's words, French, summarised): before each round of questions
  the Griller summarises the current state of understanding, so that the human, who leaves and comes back later, can
  reread the text above and recall where the discussion stands. This is a new rule on every round, besides the full
  restatement before "grilled enough?".
- **Q8. Form of the recap**: short, in the chat, with a small up-to-date visual (diagram or mock) when the subject
  is visual: what is decided, what is open, what the next question settles. Chosen option "short, with a visual if
  useful".
- **Q9. Grilled enough: yes** (after the full restatement). Destination: the running batch (batch-36). Out of scope:
  the CLI's code and the mocks already made.
- **Q10. Default is the current look** (user, after the restatement, French, summarised): reinforce that, by default,
  a mock respects the current theme and visual of the product (same look, same components) and never proposes
  something completely different, unless the user explicitly asks for a new look. The card states it as the default
  rule and the exception ("only on the user's explicit request"); a variant of the A/B/C switch differs in the
  change asked, not in the style.

Destination: running batch
