# Griller shows more: HTML mocks in the current look, recap each round

## Goal

In a grill, the user sees what is being discussed instead of only reading about it. When a question is visual, the Griller shows a rendering in the chat without being asked. A mock of a change to an existing interface reads as the real page, in its current look. Before each round of questions a short recap lets a user who left and came back see where the discussion stands.

This CR changes instructions and host data: cards, host rows, docs and the tests that guard them. It changes no CLI code.

Paths below that start with `references/` are under `skills/chantier/`; tests are under `skills/chantier/scripts/cli/tests/`.

## What changes

### 1. The Griller's card: `references/griller-skill.md`, `## How you grill`

This section gets the rules below, in the card's short style. The wording is the Coder's; every rule must be there.

**Show (Q1, Q6).**
- As soon as a question is visual, show a rendering in the chat without waiting to be asked. This is neither limited to interface changes nor kept for when the user asks.
- The card recommends favouring visual supports so that the human understands, and leaves the choice of the most effective one to the Griller. It gives no list of uses.
- The means are the host's: `$CHANTIER host show-visual` (part 2).

**Current look by default (Q2, Q10).**
- A mock of a change to an existing interface starts from the real page. The Griller reads the real client's styles and components (its `DESIGN.md` when it has one, its classes and colours), reuses them as they are, and changes only what the CR changes.
- Default rule: a mock respects the product's current theme and visual, with the same look and the same components. It never proposes something completely different.
- The one exception: the user explicitly asks for a new look. The Griller does not offer one on its own.
- Variants differ in the change asked, not in the style.

**No way to show it (Q4).**
- On a host that shows nothing in the chat, the Griller offers the user the options it has there: an HTML file in the CR's folder, given by its path and opened by the user's own means, or text. It does what the user picks, decides neither itself, and invents no host means.

**Keep the mock (Q5).**
- The mock's file is kept in the CR's folder (`work/prototypes/` or `intake/`; see question 1) and named by its path in `02-answers.md`, with the variant the user chose when there were several.

**Recap (Q7, Q8).**
- Before each round of questions, the first one included, write a short recap in the chat: what is decided, what is open, what the next question settles. Add a small, up-to-date visual when the subject is visual.
- It comes before the questions' own text, and is sent by the same means as that text (`$CHANTIER host ask-questions`), so that it stays readable above the questions.
- The full restatement before "grilled enough?" stays as it is. The recap does not replace it.

### 2. A new host row, `show-visual`: `references/hosts/*.json`

Add one row, `show-visual`, named "Show a visual in the chat", role `griller`, right after `ask-questions` in all three files. `test_host_rows.py` requires every host to hold the same capabilities in the same order. So the answer "Other hosts: no row today" (Q3) becomes a row on those hosts that says no means is recorded and points to the offer of Q4; it names no tool.

| File | What its means say |
| --- | --- |
| `t3code.json` | Write the page in the CR's folder, check it with `html_preview` (`path`; it returns a PNG and `contentHeight`), then show it with `html_render` (`path`, `title`, and that `contentHeight` as `height`). Variants: one interactive page with an A/B/C switch, not one page each. The chat is about 728 px wide; the T3 browser tab (`preview_*`) only when the page is too wide for it (see question 2). The product's own colours and background go in a box inside the page: `html_render` wants no background on `html` and `body`. |
| `claude-code.json` | No means to show a page in the chat is recorded on this host. Offer the user an HTML file in the CR's folder, with its path, or text; do what they pick. |
| `copilot.json` | The same as Claude Code. |

Each row has 2 to 4 means of at most 160 characters, with no date, CR number or history. Each is marked `untested`, since no trial is recorded. The T3 Code row becomes `proved` only if the trial in "Evidence" is run and recorded.

### 3. The Board's headless Griller: `references/griller.md`

A run started from the board follows `## How you grill`, but may run neither `$CHANTIER host` nor any command beyond its four. Add one sentence to `## Started from the board`: this chat shows no page, so for a visual question offer an HTML file in the CR's folder, with its path, or text, and do what the user picks. Its permissions and commands do not change.

### 4. From the mock to the specification: `references/spec-writer.md`

Add one rule: when `02-answers.md` names a mock, read it and cite its path in the specification as the visual reference. The evidence section then asks for the result to be compared with it, so that the Coder and the Verifier find it again (Q5). The Coder's and Verifier's cards do not change: both already work from the specification.

### 5. Where mocks live: the pages that describe the CR folder

`references/concepts.md` (the CR folder tree), `references/topics/grill-backlog.md` ("Artifacts") and `docs/planning-folder.md` know only `prototypes/NN-<idea>/`. Add the Griller's mocks and their place, so that no page contradicts the card. The rules for `prototypes/NN-<idea>/` stay as they are.

### 6. Proof files and tests

- `docs/proofs/claude-code.md`, `copilot.md` and `t3code.md`: a `## show-visual` section right after `## ask-questions`, saying what was tried, or that nothing was.
- `test_host_rows.py`: `KNOWN` goes from 57 to 58.
- `test_brief_bytes.py`: raise the figures the new text passes, with the docstring's usual line. Measured today: `griller` 7,214 of 7,300; `board-griller` 3,046 of 3,100; `spec-writer` 3,203 of 3,300.
- `test_help_topics.py`: raise `REFERENCES_TOTAL` (701,396 of 701,500 today), and `TOPICS_TOTAL` (370,011 of 370,500) only if it is passed.
- Re-measure at the CR's base: other CRs of the batch may have moved these figures. Raise each only to its new measure, rounded up as the file says.
- Add one short test on the shipped cards, read at the head under test. It checks that `griller-skill.md` points to `host show-visual`, states the current-look default with its one exception, and asks for the recap before each round; and that `spec-writer.md` cites the mock.

## Decisions

| Answer | Decision | Part |
| --- | --- | --- |
| Q1 | Show as soon as a question is visual, unasked | 1 |
| Q2 | Start from the real page, reuse its styles and components, change only what the CR changes | 1 |
| Q3 | Per host, in the host rows. T3 Code: one `html_render` page with an A/B/C switch, file kept, browser tab only when too wide | 2 |
| Q4 | Nothing shown in the chat: offer the options, the user picks, no invented means | 1, 2, 3 |
| Q5 | Keep the mock, name it in `02-answers.md`, cite it in the specification | 1, 4, 5 |
| Q6 | Recommend visual supports, list no uses, the Griller chooses | 1 |
| Q7 | Recap before each round, besides the full restatement | 1 |
| Q8 | Short recap in the chat, with a small visual if useful | 1 |
| Q9 | Grilled enough; running batch (batch-36); CLI code and existing mocks out of scope | Out of scope |
| Q10 | The current look is the default; a new look only on the user's explicit request; variants keep the style | 1 |

## Out of scope

- The CLI's code (`skills/chantier/scripts/cli/src/`), Chantier Web included.
- The mocks already made in other CRs: not moved, renamed or redone.
- The Board Griller's permissions, and its hidden Grill button.

## Evidence

1. `just check` is green on the three systems. The CR changes cards, so it also passes the long gate `scenario`: the pipeline's ubuntu job, and the local Windows run the project's rules ask for.
2. The Verifier reads the cards at the head and finds each rule of parts 1, 3 and 4, with Q10's default and its single exception stated outright and no list of uses.
3. Host matrix, one check per cell. Nothing here depends on a configured value.

| Cell | Result to show |
| --- | --- |
| T3 Code | `chantier host show-visual`, run with that host, prints the row naming `html_preview`, `html_render` and the A/B/C switch |
| Claude Code | the same command prints that no means is recorded, then the offer (file with its path, or text) |
| Copilot | the same as Claude Code |
| Board's headless Griller | its brief, written by `chantier brief board-griller`, holds the sentence of part 3 |

4. The diff touches no file under `skills/chantier/scripts/cli/src/`.
5. **Trial on T3 Code**, needed only to mark the row `proved`. In a real Griller thread, show a mock of a Chantier Web page with an A/B/C switch, then ask a question. Record in `docs/proofs/t3code.md` whether the switch works, whether the page reads as the real one, and whether the page and the recap are visible while the question is open. That last point is uncertain: the tool describes the page as shown "above your final reply". Without this trial the row stays `untested` and the PR's Known gaps say so.

## Questions for the Chief of Staff

1. **Which folder for a mock?** Q5 allows `work/prototypes/` or `intake/`, but `concepts.md` says `intake/` holds the raw request and is never edited. Recommended: `work/prototypes/` for every mock the Griller makes, and `intake/` only for one that arrived with the request. Accepted consequence: `work/` is left out of the archive some projects put in their PR.
2. **How does a page too wide for the chat open in the T3 browser tab?** `preview_open` accepts only an http(s) address, not a file path, so a mock kept as a file needs something to serve it, and the answers name nothing. Recommended: the row keeps the tab for pages that already have an address. For a file, the Griller makes the page fit 728 px with horizontal scrolling, or gives its path.
3. **Does the Chief of Staff follow these rules when it grills?** The answers speak only of the Griller, so this specification leaves the Chief of Staff's card alone. Recommended: keep it so here, and file a separate request if wanted.
