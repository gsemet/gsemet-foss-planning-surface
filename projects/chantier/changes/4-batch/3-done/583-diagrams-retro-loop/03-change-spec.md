# Docs diagrams: draw the retro loop with its critic, and fill the gaps

Short name: `diagrams`. Batch batch-34. This CR waits for no other CR.

## Goal

The docs diagrams show chantier as it works on the PR's base. First, the retro feedback loop: what a
retro proposes passes the retro critic before it is offered to the user, and only on the user's word
goes back to the intake. Then the other things of the same kind that the diagrams miss, with what
batch-34 adds where it is already there.

The user's words (2026-12-08): « Rajoute une CR tout de suite qui est de mettre à jour les svg avec
la boucle de rétro action avec les rétro critic et peut être d’autres mise à jour comme ça ».

## Decisions (02-answers.md)

1. diagrams-Q1, scope (A): audit **every** diagram against what chantier does today and what
   batch-34 adds (the retro critic's very critical review of CR-582, the model lists per role, the
   Foreman's model), then fix what is missing.
2. diagrams-Q2, destination (A): the running batch, batch-34.
3. Dependencies: this CR waits for no other CR.
4. No spec critic: documentation only.
5. diagrams-Q3 (B): a batch-34 change not merged when this PR is ready is not drawn, and is listed
   in the PR's known gaps. **No diagram shows behaviour that does not exist on the PR's base.** This
   supersedes reading what batch-34 adds from those CRs' specifications.

## The base rule

The test for every item drawn is the code, cards, configuration and docs at the PR's base, as it is
when the PR is ready. batch-34 is a stack: a CR below this one is on the base even before it reaches
`main`; a CR above this one, or not in the stack, is not. A specification only says what to look
for; where the base differs from it, the base wins. A restack that changes the base is checked
again: what left the base leaves the drawings, what arrived is drawn.

| batch-34 change | On the base when | Drawn in |
|---|---|---|
| CR-582, the critic's very critical review (PR 583) | `references/retro-critic.md` holds the drop-by-default bar and `references/topics/retro-route.md` bars a recommendation of the steering session's own | A, the parts marked CR-582 |
| CR-581, the Foreman's model (PR 584) | `config/chantier.defaults.yml` has a `foreman` role entry | E, the Foreman's model |
| `model-lists-per-role` (builds on CR-581) | `config/chantier.defaults.yml` holds a list of models per role | E, the lists note |

An item that is not on the base is left out whole: no box, no label, no "coming" note, nothing in a
`<desc>` or a texts file. It is named with its CR in the PR's known gaps. CR-580 is a study and adds
nothing to draw.

## The diagrams to audit

Every `docs/*.svg` but `logo.svg`: `batch-flow`, `batch-flow-server`, `batch-lifecycle`,
`batch-modes`, `batch-pace`, `cr-folder-lifecycle`, `cr-lifecycle`, `cr-lifecycle-line`,
`cr-lifecycle-simple`, `how-chantier-works`, `how-chantier-works-simple-direct`,
`how-chantier-works-simple-foreman`, `planning-modes`, `release-driver`, `surface-server`.

The truth to audit against, at the base: the cards under `skills/chantier/references/`,
`skills/chantier/roles.yaml`, `config/chantier.defaults.yml`, the project's `AGENTS.md` and
`docs/hosts.md`.

## What changes

All under `docs/`. Gaps A to E were found by reading the diagrams at `132e222b`; the audit may find
more (section F).

### A. The retro loop and its critic

No diagram shows the retro critic. The loop to draw (`references/topics/retro.md`,
`retro-critic*.md`, `retro-route*.md`, `retro-critic.md`):

1. At each pause the steering session (the Foreman, or the Chief of Staff in direct mode) drafts
   the retro's points; a release's `work/retro.md` points join them.
2. The **retro critic**, read-only, judges each point: keep, merge or drop. With CR-582 on the
   base, the drawing says it is a very critical review: drop by default, each point checked against
   the sources.
3. The user is offered only the kept points (with CR-582: with no recommendation or ranking of the
   steering session's own). The dropped list is shown on request.
4. Only on the user's word: a `project` point is filed in `1-inbox/`; a `chantier` point becomes a
   GitHub issue, posted on the user's yes (in chantier's own repository, an inbox item).

Without CR-582, the critic and the loop are still drawn, as they work on the base.

| Diagram | Change |
|---|---|
| `cr-lifecycle` | The loop above, in full, from both the pause's retro and the release's retro back to the intake. No retro arrow reaches the intake without passing the critic and the user. |
| `cr-lifecycle-simple` | The `retro` arrow of "findings go back to the intake" passes the retro critic, then the user's word. |
| `release-driver` | The loop from the release's retro back to the intake passes the critic and the user's word. The owner's own remarks do not pass the critic. The real example's times and figures do not change, and the example is not said to have had a critic. |
| `batch-lifecycle` | At the pause: the retro, checked by the critic, offered with the Completion report, before any close. |
| `cr-folder-lifecycle` | The "QA / Retro findings" intake box tells that retro findings are the kept ones, filed on the user's word. |

QA findings and bugs found outside a CR's scope keep their own paths: they are not drawn through
the critic.

### B. Roles the overviews miss

- `how-chantier-works`: the **retro critic** (read-only, started by the steering session), the
  **demo explorer** (started by the Chief of Staff on the user's yes, when a stack is ready to
  merge; `topics/demo.md`) and the **conflict resolver**.
- `how-chantier-works-simple-foreman` and `-simple-direct`: the retro critic, beside the other
  helpers, with who starts it in that mode.
- `batch-flow` and `batch-flow-server`: the retro critic, and the **Debugger** among the workers.

The retro critic's mark is distinct from the spec critic's (🧐), so the two are not confused.

### C. T3 Code

`how-chantier-works` names the hosts of each mode without T3 Code. Add it to Foreman mode and to
direct mode, as `docs/hosts.md` says.

### D. The surface server

`surface-server` does not show:

- the **board's Griller**: a headless run the server starts for a holder of the private key, on an
  item of the inbox, backlog or `3-ready`, writing only in that CR's folder (on a host where it is
  implemented, which T3 Code is not, `docs/hosts.md`);
- a **logged-in client's command** (`chantier login`), run on the server's machine behind the
  private key.

Its two absolute statements ("never edits a batch and never messages an agent", "edits only the
backlog and the configuration") are made true to `AGENTS.md` with these two exceptions.

### E. Batch-34: the Foreman's model and the model lists

No diagram names a model. Each point below is drawn only if its CR is on the base.

- CR-581: on `how-chantier-works` and `how-chantier-works-simple-foreman`, at the Foreman: its
  configured model, Sonnet 5.5 by default (effort medium; Copilot takes no effort). With
  `model-lists-per-role` too, it is worded as the first choice of the Foreman's list.
- `model-lists-per-role`: on `how-chantier-works`, one note: each role has an ordered list of
  models, the first preferred (on T3 Code: Claude, then Gemini, then OpenAI); the user can change
  it; no model outside the role's list without the user's yes to that model.

No table of models per role in a drawing: that stays in `docs/agents-and-models.md`. No `fallback`
list is added to any drawing.

### F. The rest of the audit

The diagrams not named above, and anything else in the named ones, are checked the same way. A gap
found is fixed when a source on the base states it and the fix is a correction or an addition to an
existing diagram. A gap that would need a new diagram or a redrawn one is reported, not done.

### Texts and form

- Each changed SVG keeps its `<desc>` and its `*-texts.md`, where it has one, saying what the
  drawing says: the long description and the text blocks. `batch-flow`, `batch-flow-server` and
  `batch-pace` have no texts file and gain none.
- Same visual language (colours, boxes, arrows, legend) as the diagram has. A `viewBox` may grow to
  make room; text stays inside its box and nothing overlaps.
- Where a legend lists the roles drawn, a role added to the drawing joins it.

## Out of scope

- Any card, code, test, configuration, web client file or `AGENTS.md`.
- The prose of `README.md` and of the `docs/*.md` pages that are not `*-texts.md` (the batch-34 CRs
  keep their own docs). Only an image's alt text that a change makes false is corrected.
- New diagrams, new texts files, `logo.svg`, the PNG screenshots.
- The `chantier models` command and the board's list editor (`models-command-and-editor`).
- Waiting for, or ordering the stack around, any batch-34 CR.
- Release notes, eval results and proofs.

## Evidence

- `just check` passes (it reads the `*-texts.md` for command and skill names,
  `test_doc_pages.py`). Documentation only: no `just eval-dry-run`; the long gate only as
  `AGENTS.md` asks of the top CR of a stack.
- Every changed SVG, read at the head under test, parses as XML and is rendered in a browser; one
  image of each in the PR's Deliverables, with no username or home folder. The renders are looked
  at: no clipped or overlapping text.
- The PR holds the audit table: one line per diagram of the list, `changed: <what>, <source>` or
  `no change: <why>`; every gap A to E is on a line.
- The PR names the base commit and, for each row of "The base rule" table, `on the base` or
  `not on the base`, read from the files that row names.
- The Verifier reads the shipped SVGs and texts files against sections A to E and the sources on the
  base, point by point, and checks that nothing drawn is missing from the base.
- `git diff --name-only <base>...<head>`: only `docs/*.svg`, `docs/*-texts.md`, and `README.md` if
  an alt text changed.
- Known gaps for the PR: each batch-34 change left out because it is not on the base, named with its
  CR.

## Open questions for the Chief of Staff

None.
