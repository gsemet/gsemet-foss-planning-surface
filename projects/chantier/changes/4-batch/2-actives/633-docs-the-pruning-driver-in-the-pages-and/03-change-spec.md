# Docs: the Pruning Driver in the pages, and a note in the two full diagrams

## Goal

CR-632 (merged 2026-12-12, commit `d5da937f`) added the `pruning` change kind, the Pruning Driver
role (`pruning-driver`), its card `skills/chantier/references/pruning-driver.md` and both host
wrappers. The pages that count or list the Drivers still show only the CR, stack, QA, study and
release Drivers. This CR names the Pruning Driver there, with a few well-placed notes, no more.
It is docs-only: no code, no card (but for one parenthesis in `concepts.md`, Q5), no role data, no release-notes entry
(the release CR names the role in the release notes: docs-pruning-driver-Q1 and Q3), and no
redrawn diagram (docs-pruning-driver-Q4: a note is enough).

The name is always written `Pruning driver (mutation testing)` where a list or table presents it,
so a reader links a request for mutation testing to the role (docs-pruning-driver-Q3).

## What the Pruning Driver is (facts the notes repeat)

From the card at the head: a **pruning CR** (`kind: pruning`) runs one pruning campaign on a
project's test suite: it removes the useless tests, adds the obvious tests for surviving mutants
and keeps the mutation score and the coverage within a threshold. It follows a CR Driver's path
(same workers, rounds, PR on the default branch, CI, Verifier, your merge) with a plan and the
user's yes in front of the long run. It never stands in a stack. Its findings go back to the
intake as inbox items on the user's word.

## What changes

### 1. The two full diagrams, a note only (no box, no geometry change, no image)

- `docs/how-chantier-works.svg` and `docs/how-chantier-works-texts.md`: in the `<desc>` and in the
  intro paragraph of the texts file (the same text), after the sentence that says the CR driver runs
  the short workers, add one clause: the Pruning driver (mutation testing) runs the same workers
  on a pruning CR, a campaign that removes useless tests, and opens a PR as the CR driver does.
- `docs/cr-lifecycle.svg` and `docs/cr-lifecycle-texts.md`: in the `<desc>` and the intro
  paragraph (the same text), after the sentence on a CR handed back with no PR, add one sentence:
  a pruning CR (`kind: pruning`, mutation testing) is handed by `chantier take` to a Pruning
  driver, which writes a campaign plan and waits for your yes, then follows the CR driver's path to
  a PR you merge; it never stands in a stack, and the findings you keep go back to the intake.
- No box is drawn, no arrow, no legend change; the SVGs' shapes and their other texts are not
  touched.

### 1b. `skills/chantier/references/concepts.md`, one parenthesis (docs-pruning-driver-Q5)

In the role table's `pruning-driver` row (and the Drivers list line that names it), write
`pruning-driver (mutation testing)`: the parenthesis only, no other word of the file changes.
The user waives the long gate for this file (see Evidence): it is a card-side file, so AGENTS.md
would otherwise owe it.

### 2. The pages that list the Drivers

- `docs/agents-and-models.md`, "The Drivers' context limits": "the CR, stack, release, QA and
  study Drivers alike" becomes "the CR, stack, release, QA, study and pruning Drivers alike".
- `docs/agents-and-models.md`, the models table: one row `Pruning driver (mutation testing)` after
  `Study driver`, read from `config/chantier.defaults.yml` at the head under change (at
  `d5da937f`: Claude Code `claude-sonnet-5-5` effort medium; T3 Code `claude-sonnet-5-5`,
  `gemini-4-carbon`, `gpt-6.1-terra` effort medium; Copilot `claude-sonnet-5.5`): write what the
  file says, in the table's own form.
- `docs/agents-and-models.md`, the **Effort** paragraph: "the five Drivers (CR, stack, QA, study
  and release)" becomes "the six Drivers (CR, stack, QA, study, pruning and release)", if the
  defaults still set `effort: medium` for `pruning-driver` on Claude Code and T3 Code.
- `CONTRIBUTING.md`, "one card per role (…)": add `pruning-driver.md` after `study-driver.md`.

## Decisions of `02-answers.md`

- Q0: this CR exists on the user's word. Q1: docs-only; the release notes are the release CR's.
- Q2: which pages list the Drivers is the writer's to find: section 2 names them.
- Q3: "(mutation testing)" after the role's name where it is presented: sections 1 and 2.
  Also in `skills/chantier/references/concepts.md` (Q5, section 1b), with the long gate waived.
- Q4 (the Fable review, the user's wish "a few notes are enough"): no redrawn diagram.

## Out of scope

Any code, card, `roles.yaml`, host file, default, test or web client change; a drawn box in any
SVG; the Study Driver in any SVG; the other SVGs; a release-notes entry; a use-case section; the
`concepts.md` parenthesis; an emoji.

## Evidence

- `just check` passes (the PR's `check` jobs on the three systems); it includes
  `test_doc_pages.py`. No long gate, no local Windows `scenario` run: the user's explicit waiver
  (Q5, 2026-12-12) for the one-parenthesis edit of `concepts.md`, the rest being docs alone.
- Both SVGs still parse as XML, and in each the `<desc>` equals the intro paragraph of its
  `*-texts.md`, word for word, and contains "Pruning driver".
- `grep -n "Pruning driver\|pruning-driver\|pruning Drivers\|pruning and release" docs/agents-and-models.md CONTRIBUTING.md`
  finds the four page edits; the table row matches `config/chantier.defaults.yml` at the head.
- `git diff --stat <base>...HEAD` lists only `docs/how-chantier-works.svg`,
  `docs/how-chantier-works-texts.md`, `docs/cr-lifecycle.svg`, `docs/cr-lifecycle-texts.md`,
  `docs/agents-and-models.md`, `CONTRIBUTING.md` and `skills/chantier/references/concepts.md`.
