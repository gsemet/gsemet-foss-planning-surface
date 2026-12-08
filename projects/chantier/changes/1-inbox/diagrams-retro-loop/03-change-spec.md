# Docs diagrams: draw the retro loop with its critic, and fill the gaps

Short name: `diagrams`. Batch batch-34. This CR waits for no other CR.

## Goal

The docs diagrams show chantier as it works today and as batch-34 makes it work. First, the retro
feedback loop: what a retro proposes passes a very critical review before it is offered to the user,
and only on the user's word goes back to the intake. Then the other things of the same kind that the
diagrams miss.

The user's words (2026-12-08): « Rajoute une CR tout de suite qui est de mettre à jour les svg avec
la boucle de rétro action avec les rétro critic et peut être d’autres mise à jour comme ça ».

## Decisions (02-answers.md)

1. diagrams-Q1, scope (A): audit **every** diagram against what chantier does today and what
   batch-34 adds (the retro critic's very critical review of CR-582, the model lists per role, the
   Foreman's model), then fix what is missing.
2. diagrams-Q2, destination (A): the running batch, batch-34.
3. Dependencies: this CR waits for no other CR; what batch-34 adds is read from those CRs'
   specifications.
4. No spec critic: documentation only.

## The diagrams to audit

Every `docs/*.svg` but `logo.svg`: `batch-flow`, `batch-flow-server`, `batch-lifecycle`,
`batch-modes`, `batch-pace`, `cr-folder-lifecycle`, `cr-lifecycle`, `cr-lifecycle-line`,
`cr-lifecycle-simple`, `how-chantier-works`, `how-chantier-works-simple-direct`,
`how-chantier-works-simple-foreman`, `planning-modes`, `release-driver`, `surface-server`.

The truth to audit against: the cards, `skills/chantier/roles.yaml`, the project's `AGENTS.md` and
`docs/hosts.md` at the head under test; for batch-34, the `03-change-spec.md` of CR-581, CR-582 and
`model-lists-per-role`. CR-580 is a study and adds nothing to draw.

## What changes

All under `docs/`. Gaps A to E were found by reading the diagrams' text; the audit may find more
(section F).

### A. The retro loop and its critic

No diagram shows the retro critic today. The loop to draw:

1. At each pause the steering session (the Foreman, or the Chief of Staff in direct mode) drafts
   the retro's points; a release's `work/retro.md` points join them.
2. The **retro critic** reviews them very critically: default drop, each point checked against the
   sources (CR-582). Keeping nothing is a good result.
3. The user is offered only the kept points, with no recommendation or ranking of the steering
   session's own. The dropped list is shown on request.
4. Only on the user's word: a `project` point is filed in `1-inbox/`; a `chantier` point becomes a
   GitHub issue, posted on the user's yes (in chantier's own repository, an inbox item).

Where (`topics/retro.md`, `retro-critic*.md`, `retro-route*.md`):

| Diagram | Change |
|---|---|
| `cr-lifecycle` | The loop above, in full, from both the pause's retro and the release's retro back to the intake. No retro arrow reaches the intake without passing the critic and the user. |
| `cr-lifecycle-simple` | The `retro` arrow of "findings go back to the intake" passes the retro critic, then the user's word. |
| `release-driver` | The loop from the release's retro back to the intake passes the critic and the user's word. The owner's own remarks do not pass the critic. The real example's times and figures do not change. |
| `batch-lifecycle` | At the pause: the retro, checked by the critic, offered with the Completion report, before any close. |
| `cr-folder-lifecycle` | The "QA / Retro findings" intake box tells that retro findings are the kept ones, filed on the user's word. |

QA findings and bugs found outside a CR's scope keep their own paths: they are not drawn through
the critic.

### B. Roles the overviews miss

- `how-chantier-works`: the **retro critic** (read-only, started by the steering session), the
  **demo explorer** (started by the Chief of Staff on the user's yes, when a stack is ready to
  merge; `topics/demo.md`) and the **conflict resolver**, which the diagram does not draw.
- `how-chantier-works-simple-foreman` and `-simple-direct`: the retro critic, beside the other
  helpers, with who starts it in that mode.
- `batch-flow` and `batch-flow-server`: the retro critic and the **Debugger** among the workers,
  which both miss.

The retro critic's mark is distinct from the spec critic's (🧐), so the two are not confused.

### C. T3 Code

`how-chantier-works` names the hosts of each mode without T3 Code. Add it to Foreman mode and to
direct mode, as `docs/hosts.md` says.

### D. The surface server

`surface-server` does not show:

- the **board's Griller**: a headless run the server starts for a holder of the private key, on an
  item of the inbox, backlog or `3-ready`, writing only in that CR's folder;
- a **logged-in client's command** (`chantier login`), run on the server's machine behind the
  private key.

Its two absolute sentences ("never edits a batch and never messages an agent", "edits only the
backlog and the configuration") are made true to `AGENTS.md` with these two exceptions.

### E. Batch-34: the Foreman's model and the model lists

No diagram names a model today. Add:

- On `how-chantier-works` and `how-chantier-works-simple-foreman`, at the Foreman: its configured
  model, shipped first choice Sonnet 5.5 at effort medium (CR-581).
- On `how-chantier-works`, one note: each role has an ordered list of models, Claude first, Gemini
  and OpenAI alternatives; the user can change it; no model outside the list without the user's yes
  (`model-lists-per-role`, which words CR-581's rule this way).

No table of models per role in a drawing: that stays in `docs/agents-and-models.md`. No `fallback`
list is drawn anywhere.

### F. The rest of the audit

The diagrams not named above, and anything else in the named ones, are checked the same way. A gap
found is fixed when a source above states it and the fix is a correction or an addition to an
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
- The `chantier models` command and the board's list editor (`models-command-and-editor`), which has
  no specification.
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
- The Verifier reads the shipped SVGs and texts files against sections A to E and the sources, point
  by point, at the head.
- `git diff --name-only` of the PR: only `docs/*.svg`, `docs/*-texts.md`, and `README.md` if an alt
  text changed.
- Known gaps for the PR: what is drawn from a batch-34 specification whose CR is not merged under
  this one, named with that CR.

## Open question for the Chief of Staff

- **Q1, a batch-34 item that does not land.** `model-lists-per-role` is not in batch-34's table yet
  and has its own open question, and the answers say this CR waits for no other CR. If it, or CR-581
  or CR-582, does not merge before this PR is ready, what is drawn of it?
  A (recommended): the Driver leaves that item out, reports it in Known gaps, and it joins that CR's
  own work or a later one, so no diagram announces behaviour that is not there.
  B: it is drawn from its specification all the same, as the answers say it is read there, and named
  in Known gaps. Until answered, the specification above draws it from its specification (B).
