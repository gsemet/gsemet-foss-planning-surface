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
