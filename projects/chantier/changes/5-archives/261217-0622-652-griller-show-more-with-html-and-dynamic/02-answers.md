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

- **Q11. Folder of a mock**: `work/prototypes/` for every mock the Griller makes (`intake/` is never edited);
  `intake/` only for one that arrived with the request. Recommended, taken.
- **Q12. A page too wide for the chat**: the Griller fits it to 728 px with horizontal scrolling, or gives its path;
  the T3 browser tab stays for pages that already have an address (the real Board on localhost). No local server.
  Recommended, taken.
- **Q13. The Chief of Staff**: the rules go in one file that the Chief of Staff can read, and that the Griller must
  read (mandatory for the Griller). The Chief of Staff's own card is not otherwise changed (it may point to the file).
  User's words (French): "met ces regles dans un fichier qui pourra etre lu par le CoS, et de maniere obligatoire
  pour le griller".

- **Q14. The last question comes with the summary and the final mock** (user, after a discussion with an agent,
  French, summarised): too often the final question ("grilled enough?" and the destination) arrives with no summary
  of what will be done and no final version of the mock. Rule: the final question is always preceded by a summary of
  what will be done (the full restatement) and by the final version of the mock or prototype, shown in the chat, the
  one that will be kept and cited by the spec.
- **Q15. Mock and prototype are the same thing** (user, summarised): the words are interchangeable in the card. It
  may be a static HTML page, or a dynamic HTML page, vibe-coded and reduced of course, showing one or several states
  of the app, clearly explained (what each state is, how to switch, what is not real).

- **Trial on T3 Code (2026-12-16, user's word "test what you can test")**: the Griller wrote
  `prototypes/01-html-render-trial/trial-html-render.html` (a Triage card in three grill states, built with the real tokens of
  Chantier Web's `tokens.css`), checked it with `html_preview` (PNG 728 x 282, no console message), showed it with
  `html_render`, then asked a question with `AskUserQuestion`. User's answer: the page is visible while the question
  is open and its A/B/C buttons work. Finding: on the dark T3 theme the product's white look sits in a box with its
  own background, as the spec says (`html` and `body` stay transparent). This is the evidence for the `show-visual`
  row's trial (the row can become `proved` for these two points).

- **More trials, T3 Code (2026-12-16, "do all the tests")**: a 1400 px page in the chat's 728 px scrolls sideways
  (user confirmed; `prototypes/01-html-render-trial/trial-wide.html`); the real Board opens in the T3 browser tab
  with `preview_open` on its read-only link and `preview_snapshot` captures it (the agent saw the Home page; the tab
  was closed after).
- **Q16. One home for mocks and prototypes** (the critic's question, user picked A): `prototypes/NN-<idea>/`, the
  cards' existing home (one folder per version, a README, the retained version goes in the PR's archive). This
  **replaces Q11**: no `work/prototypes/`. Paths cited in the specification and in `02-answers.md` are relative to
  the CR's folder (the folder moves with the CR).

Destination: running batch
- **Q17. A clear closing message** (user, 2026-12-16, after the specification was final; French, summarised): a
  Griller in a session of its own ends with a very clear message to the user: "my work is done, you can close this
  session", or "careful, X and Y remain before you close it", naming the CR's state in plain words (grilled /
  specified / placed: next batch, running batch with the Chief of Staff told, or left in the backlog / not finished)
  and what remains. Cause: sessions ended as done with no way to tell whether the CR was specified, planned or still
  being grilled.
- **Q18. Questions through the tool, in batches, naturally** (user, same time): the Griller always asks through the
  host's question tool (`AskUserQuestion` on T3 Code), several questions at once in a batch when it has several, never
  as a numbered text list answered by "1.A, 2.B", and never only after the user asks it to use the tool.
- **Decision on Q17 and Q18**: the user asked the Chief of Staff to update CR-652 with both, so the specification
  gains them (part 1's topic or the Griller's card `## Ending` / `## How you grill`, a Decisions row, the card test).
  The separate inbox item `griller-ends-with-a-clear-closing-messag` then duplicates them and is dropped by the Chief
  of Staff on the user's word.
