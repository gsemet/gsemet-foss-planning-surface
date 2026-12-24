# Change Specification: Chantier Web's batch chip names the stack's delivery

## Goal

On Chantier Web's Batch page, the chip in the title row reads "Stack · Foreman" for every stack
batch. The owner wants it to say which kind of stack it is ("Stack continue ou stack final"):
whether they are asked to merge as the mergeable part grows, or once at the end.

After this change the chip reads:

| Batch                                       | English                        | French                     |
| ------------------------------------------- | ------------------------------ | -------------------------- |
| stack, `delivery` is `continuous-stack`     | `Continuous stack · Foreman`   | `Stack continue · Foreman` |
| stack, `delivery` is `final`                | `Final stack · Foreman`        | `Stack final · Foreman`    |
| stack, no `delivery` in the batch's record  | `Stack · Foreman` (as today)   | `Stack · Foreman` (as today) |
| series or parallel, whatever its `delivery` | as today                       | as today                   |

The steering word after the dot does not change (`direct` for a direct batch).

## Decisions

- The words are the owner's: "Stack continue ou stack final".
- D1 (the Chief of Staff's, not an answer of the owner):
  - the English labels are "Continuous stack" and "Final stack", the French ones "Stack continue"
    and "Stack final";
  - only the chip and its tooltip change;
  - a batch whose record names no delivery mode reads "Stack" as today.
- The PR description lists D1 for the owner.

## What changes

Paths are relative to `skills/chantier/scripts/cli/`, unless they start at the repository's root.

### The board's state: `src/chantier/board/state.py`

The web client does not receive the delivery today. `_batch` adds a `delivery` key to the project
state's `batch`:

- it is the value recorded in `batch.json` (`BatchRecord.delivery`: `continuous-stack` or `final`)
  when the batch's mode is `stack`;
- it is `null` when the record has none, or when the mode is not `stack`.

Do not add `delivery` to `VIEW_KEYS`. `batch_view` (`src/chantier/status/views.py`) fills its own
`delivery` through `delivery_of`, which reads a missing value as `continuous-stack`: the chip would
then say "Continuous stack" where D1 asks for "Stack". `batch_view`, `delivery_of` and `status` keep
their behaviour.

`order delivery --note continuous-stack|final` already writes `batch.json`, so the chip follows a
switch at the board's next refresh, with no new mechanism.

### The chip: `src/chantier/clients/web/js/`

- `model/semantics.js`: `modeWords` takes the batch instead of the mode. For a stack whose
  `delivery` is one of the two known values it returns the delivery's name and tooltip; in every
  other case, an unknown value included, it returns the mode's words as today.
- `views/batch-head.js`: `modePill` passes the batch. The markup, classes and ids stay the same.
- `i18n/en.js` and `i18n/fr.js`: the two names, and one sentence per delivery for the tooltip.

The tooltip keeps today's stack sentence and adds the delivery's sentence after it. Today's sentence
is still read through `t('mode.stack.text')`, so a GitLab project keeps its "MR" form. The added
sentences name neither PR nor MR, so `en-mr.js` and `fr-mr.js` do not change:

| Delivery           | English                                                                   | French                                                                       |
| ------------------ | ------------------------------------------------------------------------- | ---------------------------------------------------------------------------- |
| `continuous-stack` | You are asked to merge as soon as a part of the stack is ready.           | La demande de merge arrive dès qu'une partie de la stack est prête.          |
| `final`            | You are asked to merge once, when everything that can be merged is ready. | La demande de merge arrive une seule fois, quand tout ce qui peut l'être est prêt. |

D1 does not give the tooltip's text. These sentences are this specification's proposal, and the PR
description shows them beside D1.

### Documents

- `src/chantier/clients/web/DESIGN.md`, "The Batch page's title row": the chip names the delivery of
  a stack that records one. Read this file before changing the web client.
- `docs/chantier-web.md` (repository root), the paragraph that quotes "Stack · Foreman": the same, in
  one sentence.

## Out of scope

- The Stack / Series / Parallel switch, and its "To switch, ask…" tooltips, keep the word "Stack".
- The Home page's batch card, the Costs page, the All projects page, `chantier live`, `status` and
  the STATUS files.
- The closed batches' records (`5-archives/batches/batch-NN.json`). They do not hold the delivery, so
  the chip of a closed stack reads "Stack", as D1 says for a record that names none. See the question
  below.
- The default delivery, `open --delivery` and `order delivery`.
- Colours, sizes and tokens. The demo's `batch.json` has no `delivery` and does not change, so the
  pictures in `docs/chantier-web/` stay true.

## Evidence

1. **State.** A parametrized test reads the project state of the board for a stack recorded
   `continuous-stack`, a stack recorded `final`, a stack with no delivery, and a parallel batch that
   records one. It expects `continuous-stack`, `final`, `null` and `null`. The third case fails if
   the value comes from `delivery_of`.
2. **Chip.** A test runs the shipped `batch-head.js` under Node, on the pattern of
   `tests/test_board_dag_web.py` and its `web_dag_probe.mjs`, reading the files at the head under
   test. In both languages it checks the chip's text and tooltip for the rows of the first table, a
   `direct` batch, and a closed record with no delivery. It also checks that the switch still reads
   "Stack", and that a GitLab project's tooltip still says "MR".
3. `tests/test_board_title_row.py` still passes: the title row's structure is unchanged.
4. **Screenshots**, by `.agents/guidelines/screenshots.guidelines.md`: before and after of the Batch
   page's title row, for a continuous and a final stack. The demo records no delivery, so set it in a
   temporary copy of the demo, never in `docs/demo/`. Also take the phone width, since the longer
   label must fit there with the legend pill without overlapping or leaving the screen.
5. The usual gates of `AGENTS.md`. The change is to the CLI package, so the long gate applies.

## Questions for the Chief of Staff

1. When a stack batch closes, its chip goes back from "Continuous stack" to "Stack", because the
   closed record does not keep the delivery. Is that acceptable? This specification says yes, from
   D1. Keeping it would add a `delivery` field to the batch records, for batches closed from then on.
