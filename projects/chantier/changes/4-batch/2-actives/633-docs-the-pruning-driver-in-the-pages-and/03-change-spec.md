# Docs: the Pruning Driver in the pages and the two full diagrams

## Goal

CR-632 (merged 2026-12-12, commit `d5da937f`) added the `pruning` change kind, the Pruning Driver
role (`pruning-driver`), its card `skills/chantier/references/pruning-driver.md` and both host
wrappers. The pages that count or list the Drivers, and the two full diagrams, still show only the
CR, stack, QA, study and release Drivers. This CR names the Pruning Driver there, so that a reader
of the docs meets every Driver the plugin ships. It is docs-only: no code, no card, no role data,
no release-notes entry (docs-pruning-driver-Q1: the release CR names the role).

## What the Pruning Driver is (the facts the docs repeat)

Read from the card and `skills/chantier/references/concepts.md` at the head: a **pruning CR**
(`kind: pruning` under its specification's title) runs one pruning campaign on a project's test
suite: it removes the useless tests, adds the obvious tests for surviving mutants, and keeps the
mutation score and the coverage within the threshold. The steering session starts the Pruning
Driver after `take <cr>`. It follows a CR Driver's path (workers, rounds, rebase, gate, `push`,
`ship`, CI, Verifier, hand-back) with a campaign phase in front: a plan
(`<work folder>/pruning-plan.md`) and the user's yes on it before the long run, then one lot per
round, each proved by a Verifier. Its PR is on the default branch, checked as a CR's and merged by
the user. It never stands in a stack's chain. Its report is `04-pruning-report.md`, and the
Chief of Staff offers its findings to the user as inbox items. With no PR worth opening it hands
back with no PR, like any no-PR CR.

The docs draw and describe it **as a Driver of a CR that opens a PR, next to the CR driver**,
never next to the QA driver: the QA driver works on the merged head and opens no PR; the Pruning
Driver works on its own CR's branch (docs-pruning-driver-Q1, the intent). The Study Driver is in
none of the seven SVGs today and is not added here (the intent).

## What changes

### 1. `docs/how-chantier-works.svg` and `docs/how-chantier-works-texts.md`

- **Drivers lane**: add a fifth Driver box, `✂️ Pruning driver`, second from the left, right of
  `🚜 CR driver` and left of `🧱 Stack driver`, so the order reads CR, Pruning, Stack, QA,
  Release. Its second line says what it does in the boxes' tone, for instance `prunes the tests,` /
  `keeps the score`. The five boxes fit in the lane's width (the lane rect is `x=24`, width 950;
  the four boxes are now 190 wide at a 210 step), with no text crossing a box's edge: the Coder
  narrows the boxes or the step, or widens the lane and the drawing (the `viewBox` is 1310 wide),
  whichever keeps the drawing tidy; the other lanes keep their meaning and their texts.
- **Steering bus**: one more drop from the steering bus (`y=404`) into the new box, like the four
  others.
- **Workers bus**: the Pruning driver starts the same workers as the CR driver (its card: "Your
  path is a CR Driver's"; every change goes through a Coder; Inspector and Verifier check). Draw
  one connector from the Pruning driver box into the existing workers bus (`y=558`), as the CR
  driver's, so the drawing says both run the workers. The existing path from the Stack driver to
  the Conflict resolver stays, moved with its box.
- **`<desc>`** of the SVG and the intro paragraph of `how-chantier-works-texts.md` (they hold the
  same text): after "The steering session starts Drivers; the CR driver runs short workers: … and
  Debugger;", say that the Pruning driver, which runs a pruning CR (a campaign that removes useless
  tests and keeps the mutation score and coverage), runs the same workers on its own CR's branch
  and opens a PR as the CR driver does. Keep it one sentence or clause; the paragraph's other
  sentences do not change.
- **`how-chantier-works-texts.md`, section `## Drivers`**: add the new box's text block, in the
  order of the boxes (after the CR driver's block):

  ```md
  ## ✂️ Pruning driver

  prunes the tests,
  keeps the score
  ```

  (or the exact wording the box takes: the texts file and the SVG say the same words).

### 2. `docs/cr-lifecycle.svg` and `docs/cr-lifecycle-texts.md`

- **Implementation lane**: add one box `✂️ Pruning driver` beside the `🚜 CR driver` box
  (`x=856, y=828`, the box `chantier take` feeds), fed by the same `chantier take` arrow (a branch
  of it), with a second line naming the kind and its extra step, for instance
  `a pruning CR · plan, your yes`. Its outgoing arrow joins the CR driver's path (the rounds of
  Coder and Inspector), so the drawing says it then follows the same rounds, push · PR, CI,
  Verifier, hand-back and your merge. It is not placed in the quality-assurance lane and has no
  arrow from the `🔍 QA?` decision. Where the space beside the CR driver is short (the vertical
  line at `x=1106` from the fix-grant loop, the Investigator box below), the Coder moves boxes or
  lines in that area, keeping every existing arrow's meaning.
- **`stacked?` decision**: a pruning CR never stands in a stack's chain. The new box's text, or a
  short note next to it, says `never stacked` (or the same in other words), so that a reader does
  not read the `stacked? → yes → Stack driver` branch as applying to it.
- **`<desc>`** of the SVG and the intro paragraph of `cr-lifecycle-texts.md` (the same text): after
  the sentence on a CR handed back with no PR ("A CR whose specification says it opens no PR …
  go back to the intake."), add one sentence: a pruning CR (`kind: pruning`) is handed by
  `chantier take` to a Pruning driver, which writes a campaign plan, waits for your yes on it,
  then runs the campaign as rounds of lots, each proved by a Verifier, on the CR driver's path to
  a PR on the default branch that you merge; it never stands in a stack, and the findings of its
  report that you keep go back to the intake.
- **Legend**: unchanged (`🚜 driver` already covers a Driver); add nothing unless the new box's
  emoji needs a word there, in which case the legend names it once.
- **`cr-lifecycle-texts.md`**: add a `## Pruning driver` section after `## CR driver` holding the
  box's text (and the `never stacked` note if it is a separate element), in the same form as the
  other sections.

### 3. The pages that list the Drivers (docs-pruning-driver-Q2: the writer finds them)

Found by a search of `README.md`, `CONTRIBUTING.md` and `docs/*.md` for the Driver names; these
are the places that list or count the Drivers:

- `docs/agents-and-models.md`, "The Drivers' context limits": "the CR, stack, release, QA and
  study Drivers alike" becomes "the CR, stack, release, QA, study and pruning Drivers alike" (the
  limits apply to it: `test_context_limits.py` lists `pruning-driver` with the others).
- `docs/agents-and-models.md`, the models table: one row `Pruning driver` after `Study driver`,
  read from `config/chantier.defaults.yml` at the head: Claude Code `claude-sonnet-5-5`, effort
  medium; T3 Code `[claude-sonnet-5-5, gemini-4-carbon, gpt-6.1-terra]`, effort medium; Copilot
  `claude-sonnet-5.5`. So: `| Pruning driver | Sonnet 5.5, effort medium | Gemini 4 Carbon |
  GPT-6.1 Terra | Claude Sonnet 5.5 |`. (The Coder checks the defaults file again at the head
  under change and writes what it says.)
- `docs/agents-and-models.md`, the **Effort** paragraph: "the five Drivers (CR, stack, QA, study
  and release)" becomes "the six Drivers (CR, stack, QA, study, pruning and release)", provided the
  defaults file still sets `effort: medium` for `pruning-driver` on Claude Code and T3 Code (it
  does at `d5da937f`).
- `CONTRIBUTING.md`, the card list in "chantier is four things": add `pruning-driver.md` after
  `study-driver.md` in "one card per role (… `qa-driver.md`, `study-driver.md`, …)".

Not changed, on purpose: the pages that speak of "a Driver per working CR" without naming the
types (`CONTRIBUTING.md` step 4, `docs/boards.md`'s agents list, `docs/hosts.md`), which already
cover it; the five other SVGs and their texts (the two simple `how-chantier-works-simple-*`,
`cr-lifecycle-simple`, `cr-lifecycle-line`, `batch-*`, `release-driver`, `surface-server`,
`cr-folder-lifecycle`, `planning-modes`); the release notes.

### 4. The pointer from "mutation testing" (docs-pruning-driver-Q3)

Wherever the Pruning Driver is presented by name in a list or table this CR edits, and in the
Pruning Driver row of `skills/chantier/references/concepts.md`'s role table, add "(mutation
testing)" in parentheses right after the name, e.g. `Pruning driver (mutation testing)`. In the
two diagrams the box label stays short: the parenthesis goes in the texts files' heading line and
in the description sentence. Nothing else: no new section, no new rule. This overrides Q1's "no
release-notes entry" only in that the release notes name the role, which the release CR holds,
not this one.

## Decisions of `02-answers.md`

- docs-pruning-driver-Q0: this CR exists on the user's word ("ok fait la CR de doc").
- docs-pruning-driver-Q1: docs-only, the second of two CRs (CR-632 was the role); the two full
  diagrams only, `how-chantier-works.svg` and `cr-lifecycle.svg`; the Pruning Driver drawn as a
  CR's Driver, with the doc pages; no release-notes entry. → sections 1, 2 and 3; nothing under
  `docs/release-notes/`.
- docs-pruning-driver-Q2: which pages list the Drivers is the writer's to find; AGENTS.md's rules
  on screenshots and diagrams apply. → section 3 names the pages found; the evidence below holds
  the before and after images.
- Destination backlog P2, spec critic: no (the header of `02-answers.md`): nothing in this
  specification depends on it.

## Out of scope

- Any change to code, a card, `roles.yaml`, a host file, the defaults, a test or the web client.
- The Study Driver in any SVG (the intent).
- The five other SVGs and the simple diagrams.
- A release-notes entry (Q1).
- A new use-case section (for instance "Prune a test suite" in `docs/use-cases-foreman.md`): see
  the open question below.

## Evidence

- `just check` passes (on this CR, run by the PR's CI `check` jobs on the three systems, as
  AGENTS.md says). It includes `test_doc_pages.py`, which reads `README.md` and every
  `docs/*.md`, the `*-texts.md` files among them, at the head under test, and refuses a backtick
  command the CLI does not register.
- The long gate: none (a change to the docs alone needs none, AGENTS.md), and no local Windows
  `scenario` run is owed.
- Both SVGs parse as XML (for instance `python -c "import xml.dom.minidom,sys;
  xml.dom.minidom.parse(sys.argv[1])" docs/how-chantier-works.svg`, the same for
  `docs/cr-lifecycle.svg`), at the head under test.
- In each SVG, the `<desc>` text equals the intro paragraph of its `*-texts.md` (the paragraph
  under the `#` title), word for word, and both contain "Pruning driver"; each text block of the
  new boxes in the texts file is found, as words, in the SVG's `<text>` elements.
- `grep -n "Pruning driver\|pruning-driver\|pruning Drivers\|pruning and release" docs/agents-and-models.md CONTRIBUTING.md`
  finds the four page edits of section 3; the models table row matches
  `config/chantier.defaults.yml` read at the head under test.
- Before and after images of both diagrams, by `.agents/guidelines/screenshots.guidelines.md`,
  "Docs SVG diagram": Chromium renders each SVG alone at 2x, each side read from git
  (`git show <rev>:<path>`), both sides on the same machine, placed in the PR as that guideline
  says. On the after images: the Pruning driver box is next to the CR driver (not next to the QA
  driver), every text sits inside its box, no arrow crosses a text, and no box overlaps another.
  No image shows the username or the home folder.
- `git diff --stat <base>...HEAD` lists only `docs/how-chantier-works.svg`,
  `docs/how-chantier-works-texts.md`, `docs/cr-lifecycle.svg`, `docs/cr-lifecycle-texts.md`,
  `docs/agents-and-models.md` and `CONTRIBUTING.md`.

## Open questions for the Chief of Staff

1. Does the user want a short use-case section for a pruning campaign (in
   `docs/use-cases-foreman.md`, beside "Ask for user testing", and its direct-mode counterpart)?
   It is not a list of the Drivers, so this specification leaves it out unless the user says yes.
2. The emoji `✂️` for the Pruning driver is this specification's choice (the plugin ships none for
   the role); the user may prefer another.
