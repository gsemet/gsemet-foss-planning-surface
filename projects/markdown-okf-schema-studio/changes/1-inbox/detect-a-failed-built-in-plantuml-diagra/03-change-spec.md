# Detect a failed built-in PlantUML diagram from an engine signal

Short name: `puml-fail-signal`. Destination: running batch batch-11 (a stack batch). Spec critic:
yes (recorded in `02-answers.md`: a design choice on a subject that cost CR-521 four rounds).

## Goal

The built-in PlantUML engine (`@plantuml/core` 1.2026.9, pinned in `package.json`) answers a
source it cannot draw with a picture of its own error, through the same success callback as a
drawing: `renderToString` calls `onError` only when the engine crashes
(`src/page/modules/plantumlCore.d.ts`, the engine's README). Today the page tells an error
picture from a drawing by the words the picture writes, counted against the source
(`isEngineErrorPicture` in `src/page/modules/plantumlDiagram.ts`, SwRS-MDOKFSTUDIO-DIAG-032 S8).
Rounds 3 to 6 of CR-521 each ended on one more failing-diagram case that this word count missed
or newly broke.

The owner wants this to stop being a case-by-case chase:

- first, look for a reliable failure signal in the SVG the bundled engine returns, a marker or a
  structure that only its error picture has, and decide "this diagram failed" from it;
- if there is none, freeze today's recognition and state in DIAG-032 that the failure cases it
  lists are the supported ones and the rest is a known gap.

The investigation's outcome picks the branch; this specification says what "reliable" must
prove and what each branch delivers.

## Order against CR-524 (`diag032-fix`)

CR-524 (`2-actives/524-correct-swrs-diag-032-after-cr-521-s-mer`, documents only) edits the same
file: SwRS-MDOKFSTUDIO-DIAG-032, the S8 row on the start line, two new S8 rows (characters
trimmed before `@start`; U+0000 in a `.puml` file) and the Known issue on the kind, plus a
`## 2026-12-01` entry in `requirements/tiers/log.md`.

- This CR comes **after** CR-524 in the stack: its branch starts from CR-524's branch (from
  `main` once CR-524 is merged) and edits DIAG-032 as CR-524 leaves it. It never reverts or
  rewords CR-524's rows, except where Branch A below says (the rule sentence and the Known
  issues that describe the word count).
- The investigation (step 1) writes nothing in the repository, so it may run before CR-524
  merges; its corpus includes CR-524's forms (see R1 and R2).
- Its log entry is a new heading after CR-524's (under the same `## 2026-12-01` section when
  both land that day, else under a new dated section). It does not edit CR-524's entry.

## What changes

### 1. The investigation (always, first)

The coder looks for a signal in the SVG string the real engine returns. It does **not** look at
`<text>` content. It runs the engine as `test/page/plantumlErrorPicture.test.ts` does (headless
Chromium through `openPreviewPage` of `test/page/chartPage.ts`, the bundled engine, light and
dark) on the corpus below, and compares failed and drawn pictures. Candidates to examine,
at least: attributes of the `<svg>` root and of every element (`data-*`, `class`, `id`), comments
and processing instructions, the `<defs>` content, the group structure and order of elements,
and where the engine's code emits the error picture in `node_modules/@plantuml/core/plantuml.js`.
A style-dependent mark (a colour, a font, a stroke) is a candidate only if it passes R1 to R6
under every bundled theme.

Observation made while specifying (not binding, not the investigation): in the 77 light pictures
of `test/page/modules/plantuml-fixtures/syntax-error-pictures.json`, the `<svg>` root carries the
same attributes for failed and drawn pictures (`xmlns`, `version`, `viewBox`, `width`, `height`, a
background `style` under some themes). Every picture has a `plantuml-src` processing
instruction, and `class` and `data-source-line` appear in both states. So the root is not the
signal at 1.2026.9. The EBNF "Syntax error!" line and the JSON/YAML messages are drawn inside
pictures that may also draw normal content, so they may carry no error structure at all.

**Corpus**, light and dark:

- *Failed* (C-fail): every entry of the fixture with `state: "error"`; every failed source of
  `test/page/plantumlErrorPicture.test.ts`; CR-524's forms that end in `error` (`\start`,
  `@START`, `@ start`, `@start` after U+200B or U+0085, U+FFFD from a typed U+0000, U+2003,
  U+3000, U+FEFF and U+202F under a comment; unparsable JSON, YAML and a bad EBNF rule after a
  trimmed character; U+0000 in a `.puml` file); and the failed pictures that today's Known issues
  of DIAG-032 list as counted drawn, where the engine draws an error picture for them. That is a
  failure whose message the source also writes in a legend, header, footer or title the picture
  does not draw, or after the line where the engine stopped, or in an unused variable or an
  `!if` branch not taken.
- *Drawn* (C-drawn): every fixture entry with `state: "rendered"`; every drawn source of the
  Chromium test; the drawn pictures that today's Known issues list as counted failed (a sequence
  participant named with the banner, words joined by the preprocessor or written by an escape,
  "Syntax" and "error!" as two terminals, `/'` inside a string); and one valid diagram of each
  `@start` kind the bundled engine draws. The investigation lists these kinds.
- *Themes*: for each bundled theme (`@plantuml/core/themes.js`), one failed banner source and one
  drawn `@startuml` source.

**What "reliable" must prove.** A candidate signal is reliable only when all of these hold:

- **R1, present in every failure.** Every picture of C-fail carries it, in each of the four
  families of S8: the "[From ... (line N) ]" banner, "Diagram not supported by this release of
  PlantUML", the JSON/YAML "Your data does not sound like ... data", and the EBNF
  "Syntax error!". Light and dark, under every theme of the corpus.
- **R2, absent from every drawing.** No picture of C-drawn carries it, light and dark, under every
  theme of the corpus.
- **R3, independent of what the source writes.** The page reads it from the SVG structure or
  attributes the engine writes, never from text a source chooses. A drawn diagram that writes the
  signal's own token in its texts (a title, a note, a JSON value) stays drawn.
- **R4, from the engine, not from the corpus.** The investigation names where the engine emits
  it for its error picture: the code path in `plantuml.js`, quoted. It is not a pattern that only
  happens to hold on the corpus.
- **R5, stable.** The same answer on two runs of the corpus, and the same SVG reaches the preview
  and the HTML export.
- **R6, without the source.** It decides from the SVG alone: no `startWord` kind and no count
  against the source are needed. A signal that still needs the source's kind for one family does
  not pass R6.

**Record.** The coder writes the outcome in this CR's folder, `evidence/signal-investigation.md`,
with the probe script under `work/`. The record gives the engine version, the corpus (count per
family, failed and drawn, light and dark, themes), each candidate examined with the criterion it
fails or passes, the signal found (if any) with its origin in the engine (R4), and the branch
taken. If the investigation comes across a signal outside the SVG (a console message, a global),
it records it and does not use it (see "Out of scope").

**Decision point.** If one signal passes R1 to R6, Branch A follows. Otherwise Branch B follows. A
signal that passes everything except R1 for some families is a question to the Chief of Staff
(see "Questions"), not a branch the coder picks.

### 2a. Branch A: a reliable signal is found

**`src/page/modules/plantumlDiagram.ts`**

- `isEngineErrorPicture` decides from the signal alone, given the SVG only. `showImage` drops its
  `source` argument if nothing else needs it.
- `ENGINE_MESSAGES`, `PLANTUML_COMMENT`, `SVG_TEXT`, `START`, `NO_BREAK_SPACE`, `startWord` and
  `countMessage` are removed where nothing uses them any more (`just check` reports unused
  exports and code).
- The block comment above the check names the signal, where the engine emits it, and what a new
  engine release needs (see the Known issue below).
- `// @implements_req SwRS-MDOKFSTUDIO-DIAG-032` stays on `showImage` (and on the new check if
  it moves).
- The rest of the module does not change: messages, refusals, the 1 MiB limit, the cache
  (DIAG-039) and include handling (DIAG-046, DIAG-061).

**Tests** (marker `// @tests_req SwRS-MDOKFSTUDIO-DIAG-032#S8` on each new test):

- `test/page/modules/plantumlDiagram.test.ts`: the fixture test keeps the state of **every**
  existing entry. The fixture `syntax-error-pictures.json` gains entries captured from the real
  engine for each formerly wrong case that the signal now gets right (from today's Known issues),
  light and dark, with its expected state. A test checks R3: the signal's token written as text
  by a drawn diagram leaves it `rendered`.
- `test/page/plantumlErrorPicture.test.ts`: the same new cases in the preview and the HTML export,
  light and dark. Every existing case keeps its outcome.

**`requirements/tiers/swrs/diagrams/SwRS-MDOKFSTUDIO-DIAG-032.md`** (as CR-524 leaves it)

- S8: every input row keeps its outcome; these rows are the regression list. The row that states
  the rule ("a figure failed when the texts of its picture, joined, write one of these messages
  more often than its source does…") is rewritten to say the figure failed when its picture
  carries the engine's error signal (named). Remove the clauses that exist only to explain the
  word count ("the JSON, YAML and EBNF messages count only for their kind"). The start-line row
  and CR-524's rows stay as input/outcome rows.
- New S8 rows for the cases that change outcome (from the Known issues), with their outcome.
- Known issues: remove each item about the word count (the failed diagram that counts as drawn
  because its source writes the message elsewhere, the drawn diagram that counts as failed, the
  kind read from the start line) **only** where the new tests show each case it names is now
  right. A case still wrong stays listed, reworded.
- The engine-release Known issue is rewritten: the signal as 1.2026.9 emits it. A later release
  needs the fixture captured again and the investigation's corpus check run again. Keep its
  sentences on the crash picture (not produced, not recognised) and the YAML flow left open (drawn
  in part, counts as drawn) unless the tests show otherwise.
- The verification notes and criteria name the signal and drop the word count.
- Statement, S1 to S7, front matter and `req_lifecycle: proposed` stay.

### 2b. Branch B: no reliable signal

**`src/page/modules/plantumlDiagram.ts`**: the recognition is frozen. `ENGINE_MESSAGES`,
`PLANTUML_COMMENT`, `startWord`, `countMessage` and `isEngineErrorPicture` keep their behaviour,
with no new message, kind or start-line form. The only edit is one sentence in the block comment
above `ENGINE_MESSAGES`: the engine gives no SVG signal at 1.2026.9 (this CR's investigation),
the failure cases are those DIAG-032 S8 lists, and any other is a known gap of DIAG-032.

**Tests**: no change. Every existing test passes as it is.

**`requirements/tiers/swrs/diagrams/SwRS-MDOKFSTUDIO-DIAG-032.md`** (as CR-524 leaves it)

- Known issues gain one item. The error pictures recognised are exactly the failure cases S8
  lists. The bundled engine (`@plantuml/core` 1.2026.9) writes no mark in its SVG that tells an
  error picture from a drawing (examined: the candidates of the investigation, in short). So a
  failing picture that S8 does not list counts as drawn, and the false alarms the Known issues
  below list stay.
- The existing Known issues stay as CR-524 leaves them. The criteria add that the recognition is
  the one S8 lists, and nothing beyond it.
- Statement, scenarios, front matter and `req_lifecycle: proposed` stay.

### 3. In both branches

- `requirements/tiers/log.md`: one entry, placed as in "Order against CR-524". Heading: Branch A,
  "A failed PlantUML figure is told by the engine's error signal (CR-<n>)"; Branch B, "The
  recognition of a failed PlantUML figure is frozen (CR-<n>)". Reason: this CR, no approved
  requirement changes. Items as the branch changes DIAG-032.
- `just requirements-update`, its generated files committed. Then the requirements check as CI
  runs it (`okfreq validate --check-links --project-root .`, coverage with CI's okfreq version)
  before the PR opens.
- Commit scope `render` in both branches (`.agents/guidelines/git-commit-allowed-scopes.md` has no
  requirements scope; the change is about the rendering of a PlantUML figure).
- The PR body says which branch was taken and links the investigation record. Its Tests section
  lists DIAG-032 with its source and test files.

## Decisions (from `02-answers.md`)

1. puml-fail-signal-Q1, approach A: first look for a reliable failure signal in the SVG the
   bundled engine returns. `onError` reports only crashes, and a syntax error comes back through
   `onSuccess` as a picture. If none is found, freeze the current recognition and state the rest
   as a known gap in SwRS DIAG-032. Covered by sections 1, 2a and 2b. "Reliable" is R1 to R6.
2. puml-fail-signal-Q2, grilled enough A: specified for the running batch batch-11.

## Out of scope

- A signal outside the SVG (console output, a global of the engine, a changed `renderToString`),
  patching or forking `@plantuml/core`, or asking PlantUML upstream for a flag. Q1 limits the
  search to the SVG. Anything seen elsewhere is only recorded.
- Branch B: any new recognised message, kind, start-line form or fixture case. Any change to
  CR-524's rows or entry.
- The JAR / `plantuml` command pipeline (`useJar`) and its failure detection.
- The crash path (`onError`, S5), the refusals (S1 to S4), the 1 MiB limit (S6), the message style
  (S7) and the cache rule of an error picture (DIAG-039).
- The useJar hint on an error picture (Known issue, stays).
- The writing skill `skills/writing-for-markdown-okf-schema-studio/`: no rendered syntax changes.
- Release notes: written at release time. Branch A is a user-visible fix (fewer wrong error
  states), noted for the next release, not in this PR.
- Any approved requirement: StRS-MDOKFSTUDIO-DIAG-006 and DIAG-007 do not change.

## Evidence (acceptance)

- `evidence/signal-investigation.md` exists in this CR's folder with the content listed under
  "Record". Its verdict follows R1 to R6: Branch A only with a signal that passes all six,
  Branch B otherwise.
- The PR's diff matches the branch taken: Branch A, the files of section 2a; Branch B, one comment
  sentence in `plantumlDiagram.ts`, DIAG-032's Known issues and criteria, the log and generated
  files.
- Branch A: the existing fixture entries and Chromium cases keep their states. The new cases
  (formerly wrong, now right) and the R3 test pass. `test/page/plantumlErrorPicture.test.ts` runs
  with Chromium (not skipped) at the PR head, light and dark, preview and HTML export.
- Branch B: `git diff` on `src/page/modules/plantumlDiagram.ts` shows comment lines only. No test
  file changes.
- `just requirements-update` and `just requirements-lint` pass at the PR head. The CI
  requirements check passes before the PR opens. `just preflight` passes (constitution, section
  4; on Windows its static stage, CI runs the rest).
- An Inspector finds the PR matches this specification and the branch taken matches the record.
- A Verifier, reading the page from the shipped files at the PR head (not a copy), runs a sample
  of each family of C-fail and C-drawn in the page with the real engine, light and dark. It finds
  every S8 row true. In Branch A, it runs at least two sources of its own per family not in the
  corpus and finds them right, or reports them. In Branch B, it finds the new Known issue true.

## Questions for the Chief of Staff

1. **A partial signal.** If the investigation finds a signal that passes R2 to R6 but only for
   some families (for example the banner and unsupported-kind pictures, while the EBNF and
   JSON/YAML messages carry no structure), Q1 does not say what follows. The choices are:
   Branch B as the answer reads; a mixed check (the signal for its families, the frozen word
   count for the rest); or back to the owner. The specification makes the coder stop and ask
   rather than pick.
2. **Budget.** batch-11 has spent $52.76 of $60 (batch.json, 2026-12-01T14:40Z), with CR-524
   still working. An investigation in headless Chromium, and in Branch A a rewrite with new
   fixture cases, may need more than what is left. Raise the budget, or run this CR in the next
   batch?
