# Find whether the PlantUML engine marks its error picture in its SVG

Short name: `puml-fail-signal`. Destination: running batch batch-11 (a stack batch, budget raised
to $90, O-17). Spec critic: yes (recorded in `02-answers.md`).

This CR is an **investigation only** (puml-fail-signal-Q4 A). It writes nothing in the repository
and opens no PR. Its outcome is a verdict in this CR's folder. A delivery CR is filed and
specified later from that verdict.

## Goal

The built-in PlantUML engine is `@plantuml/core` 1.2026.9, pinned in `package.json`. It answers a
source it cannot draw with a picture of its own error, through `onSuccess`, the same callback as a
drawing. `renderToString` calls `onError` only when the engine crashes, or when a diagram is wider
or taller than `maxSvgSize` (default 8192 pixels). See the engine's README, lines 43 to 51, and
`src/page/modules/plantumlCore.d.ts`.

Today the page tells an error picture from a drawing by the words the picture writes, counted
against the source. That is `isEngineErrorPicture` in `src/page/modules/plantumlDiagram.ts`, and
scenario S8 of SwRS-MDOKFSTUDIO-DIAG-032. Rounds 3 to 6 of CR-521 each ended on one more failing
diagram that this word count missed or newly broke.

The owner wants to know first whether the SVG the engine returns carries a reliable failure
signal: a marker or a structure that only its error picture has. The verdict is one of three:

- a signal for all four kinds of error picture;
- a partial signal;
- none.

For each verdict, this specification says what the delivery CR must build.

## Order against CR-524 (`diag032-fix`)

CR-524 (`4-batch/2-actives/524-correct-swrs-diag-032-after-cr-521-s-mer`) corrects DIAG-032 and
writes no code. It changes the S8 row on the start line, adds two S8 rows (characters trimmed
before `@start`; U+0000 in a `.puml` file) and changes the Known issue on the kind.

The investigation reads DIAG-032's S8 rows and Known issues as CR-524 leaves them: from `main`
once CR-524 is merged, otherwise from CR-524's branch
`chantier/batch-11/cr-524-correct-swrs-diag-032-after-cr-521-s-mer`. The record names the commit
it read. This CR edits no file that CR-524 edits, so the two do not conflict. The delivery CR,
filed later, starts after CR-524.

## The four kinds of error picture

These are the kinds that S8 and `ENGINE_MESSAGES` in `src/page/modules/plantumlDiagram.ts` name:

- **banner**: the "[From ... (line N) ]" banner over the lines the engine read;
- **unsupported**: "Diagram not supported by this release of PlantUML";
- **JSON/YAML**: "Your data does not sound like JSON data" (or YAML);
- **EBNF**: a "Syntax error!" line for each rule the engine cannot read.

## What the investigation does

### Where it looks

The coder looks only at the SVG string that the real engine passes to `onSuccess`. Text a picture
writes (`<text>` content) is never a candidate.

The candidates it examines, at least:

- the attributes of the `<svg>` root and of every element (`data-*`, `class`, `id`);
- comments and processing instructions;
- the content of `<defs>`;
- the group structure and the order of elements.

A mark that depends on style (a colour, a font, a stroke) is a candidate only if it passes R1 to
R6 under every bundled theme.

Observation made while writing this specification, not binding: in the 77 light pictures of
`test/page/modules/plantuml-fixtures/syntax-error-pictures.json`, the `<svg>` root carries the
same attributes for failed and drawn pictures. Every picture has a `plantuml-src` processing
instruction. `class` and `data-source-line` appear in both states. So the root is not the signal at
1.2026.9.

### How it runs

The probe script lives in this CR's folder under `work/coder/`, and so do its outputs. It runs the
bundled engine in the page the same way `test/page/plantumlErrorPicture.test.ts` does: headless
Chromium, through `openPreviewPage` of `test/page/chartPage.ts`. It runs on a worktree of `main`
(or of CR-524's branch, see above), in the light and dark modes.

No tracked file of the repository changes. Run in that worktree, `git status` shows nothing but
ignored build output.

### Corpus

Each source runs in the light and the dark mode.

**C-fail (sources the engine answers with an error picture):**

- every S8 row of DIAG-032, as CR-524 leaves it, whose outcome is `error`. Each form a row names
  is a case of its own: each start word, each character before `@start`, each element drawn
  around the message;
- every entry of the fixture with `state: "error"`, and every failed source of
  `test/page/plantumlErrorPicture.test.ts`;
- every failing case that DIAG-032's Known issues on the word count say counts as drawn, where the
  engine answers with an error picture. These cases are a failure whose message the source also
  writes:
  - in a legend, header or footer of a JSON or YAML diagram;
  - in a title or legend of a diagram kind the engine does not support;
  - in a text of an empty `@startuml` diagram;
  - in the data or rule that fails;
  - after the line where the engine stopped reading, or after the `@end` line;
  - on the `@start` line, or on a line before it outside a comment;
  - in a variable or function never used, in an `!if` branch not taken, or in a link tooltip.

  This list also covers a JSON, YAML or EBNF failure reached only through an include, if CR-524
  leaves that sentence.

**C-drawn (sources the engine draws):**

- every S8 row whose outcome is `rendered`, one case per form it names;
- every entry of the fixture with `state: "rendered"`, and every drawn source of the Chromium
  test;
- every drawn case that DIAG-032's Known issues on the word count say counts as failed:
  - a sequence participant named with the banner or the unsupported sentence;
  - words produced by the preprocessor (a variable or function used more than once, words joined
    from parts), by an included file, or by an escape (`<U+0021>`, `&#33;`);
  - "Syntax" and "error!" as two EBNF terminals;
  - a JSON title whose creole splits the JSON message;
  - `/'` or `'/` written inside a string;
- the sources those Known issues say the engine draws without an error: an empty `@startuml`
  diagram with a skinparam, a `<style>` block, a scale line, a bundled theme, or only a title,
  header, footer, caption, legend or mainframe; a rule ending in two semicolons; a YAML flow left
  open;
- one valid diagram of each `@start` kind the bundled engine draws. The record lists these kinds.

**Themes:** for each of the 44 bundled themes (`PLANTUML_THEMES` in `@plantuml/core/themes.js`):

- one failed source of each of the four kinds;
- one drawn `@startuml` source;
- one drawn source of each of the JSON, YAML and EBNF kinds;

each in the light and the dark mode. R1 is checked for all four kinds under every theme. It is not
restricted to the banner.

### What "reliable" must prove

A signal may be one mark, or a set of marks, each with its own origin. R2 applies to the whole set.

- **R1, present in every failure of a kind.** The signal holds for a kind only when every C-fail
  case of that kind carries it, under every theme, in both modes. A signal that misses even one
  case of a kind does not hold for that kind.
- **R2, absent from every drawing.** No case of C-drawn carries it, under any theme, in either
  mode.
- **R3, out of reach of the source.** The page reads the signal from structure or attributes that
  the engine writes, never from text. The record says why no source text can produce it. It
  covers every way a source puts its own markup or attributes into the SVG:
  - escaping of text into `<text>`;
  - links and tooltips (`[[...]]`);
  - SVG sprites (`sprite $x <svg ...>`);
  - `<img>` and other creole tags;
  - `!pragma svginteractive` and other SVG pragmas;
  - skinparams that write attributes (`svgLinkTarget`).

  The record also gives a drawn diagram that writes the signal's own token as text (a title, a
  note, a JSON value), with its result.
- **R4, from the engine, not from the corpus.** In the minified bundle
  `node_modules/@plantuml/core/plantuml.js` (1.2026.9), the record quotes two things, each with
  its byte offset in the file (as `grep -bo` reports it):
  - the minified function that writes the mark;
  - a string used only on the error path, through which that function is reached.

  It explains the call path between them. For example, "Syntax error!" is at byte offset 3254550,
  for the EBNF kind. A pattern that holds on the corpus without that trace does not pass R4.
- **R5, stable.** Two runs of the whole corpus give the same answer, and the HTML export receives
  the same SVG as the preview.
- **R6, from the SVG alone.** The signal decides without the diagram's kind (`startWord`) and
  without a count against the source.

### The record

The coder writes `evidence/signal-investigation.md` in this CR's folder. It holds:

- the engine version and the commit of the worktree read (see "Order against CR-524");
- the corpus: the number of cases per kind, failed and drawn, per mode and per theme. The full list
  of sources and their outputs stays under `work/coder/`;
- each candidate examined, with the criterion it fails or passes and a case that shows it;
- for a signal: its definition, the kinds it holds for, R3's reasons, and R4's quotes with their
  offsets;
- any signal seen outside the SVG (a console message, a global of the engine). It is recorded and
  not used;
- the verdict, one of the three below, with what the delivery CR must build.

## The verdict and what the delivery CR must build

These are consequences for the delivery CR, not work of this CR.

### Verdict "signal": R1 holds for all four kinds, and R2 to R6 hold

The delivery CR builds the following:

- `isEngineErrorPicture` decides from the signal alone, given the SVG.
- The word count goes away: `ENGINE_MESSAGES`, `PLANTUML_COMMENT`, `startWord` and
  `countMessage`, wherever nothing else uses them.
- In S8 of DIAG-032, every input row keeps its outcome, and the rule sentence names the signal.
- A Known issue on the word count is removed only where new tests, with cases captured from the
  real engine, show each case it names is now right.
- The Known issue on the engine release says how to check the signal on a new release: run the
  corpus again.

### Verdict "partial": R2 to R6 hold, and R1 holds for some kinds but not all

This is a mixed check (puml-fail-signal-Q3 A). The delivery CR builds the following:

- The kinds the signal holds for are decided by the signal alone, and their entries leave
  `ENGINE_MESSAGES`.
- The other kinds keep today's text recognition, frozen: their `ENGINE_MESSAGES` entries,
  `startWord` and `countMessage`, with no new message, kind or start-line form.
- A picture fails when it carries the signal, or when the frozen text check on the remaining kinds
  says so.
- DIAG-032 names, in S8, the kinds decided by the signal and the kinds decided by text.
- The Known issues on the word count stay only for the kinds decided by text.
- A new Known issue says that a failure of those kinds not listed in S8 is a known gap.

### Verdict "none": no candidate passes R2 to R6 with R1 holding for any kind

The delivery CR builds the following:

- The recognition is frozen as it is. One comment sentence above `ENGINE_MESSAGES` points to
  DIAG-032.
- DIAG-032 gains a Known issue. The engine writes no mark in its SVG that tells an error picture
  from a drawing (the record, in short). The failure cases recognised are exactly those S8 lists.
  Any other failing picture counts as drawn.
- No test changes.

## Decisions (from `02-answers.md`)

1. **puml-fail-signal-Q1, approach A.** First look for a reliable failure signal in the SVG the
   bundled engine returns. If there is none, freeze the current recognition and state the rest as
   a known gap in DIAG-032. Covered by "What the investigation does" and by the verdict "none".
   "Reliable" is R1 to R6.

   Corrected statement of fact (spec critic): `onError` also reports a diagram over
   `maxSvgSize`, not only a crash; a source the engine cannot draw comes back through `onSuccess`.
2. **puml-fail-signal-Q2, grilled enough A.** Specified for the running batch batch-11.
3. **puml-fail-signal-Q3, partial signal A.** Mixed: the signal for the kinds it holds for, the
   frozen text recognition for the others, and the rest a known gap. This is the verdict
   "partial".
4. **puml-fail-signal-Q4, split A.** This CR is the investigation only: the corpus, R1 to R6,
   `evidence/signal-investigation.md`, no PR, nothing written in the repository. A delivery CR is
   filed and specified from its verdict.

Budget: batch-11 raised to $90 (O-17, the user's answer).

## Out of scope

- Any change in the repository: `src/`, `test/`, `requirements/`, the fixture, the log, the
  writing skill, the release notes. Those belong to the delivery CR.
- Filing or specifying the delivery CR. The Chief of Staff files it from the verdict.
- A signal outside the SVG (console output, an engine global, a changed `renderToString`),
  patching or forking `@plantuml/core`, or asking PlantUML upstream for a flag. Such a signal is
  only recorded.
- The JAR / `plantuml` command pipeline (`useJar`), the crash and `maxSvgSize` path (`onError`,
  S5), and the other scenarios of DIAG-032.

## Evidence (acceptance)

- `evidence/signal-investigation.md` exists with everything "The record" lists. The probe script
  and its outputs are under `work/coder/`.
- The verdict follows from R1 to R6 as defined here:
  - "signal" only when R1 holds for all four kinds;
  - "partial" only with R1 holding for at least one whole kind and R2 to R6 holding;
  - "none" otherwise.
- For each kind it claims, the corpus covers every S8 row and every case of the Known issues on the
  word count (as CR-524 leaves them), and every theme in both modes.
- For a claimed signal, the R4 quotes appear at the stated byte offsets of
  `node_modules/@plantuml/core/plantuml.js` 1.2026.9, and R3's reasons cover each way a source can
  put markup into the SVG.
- On a worktree of the recorded commit, `git status` shows no tracked change after the probe ran.
- A Verifier runs the probe script again on that commit and gets the same results for each
  candidate. It also runs at least two sources of its own per kind, failed and drawn, that are not
  in the corpus, and reports their results against the verdict.
- No PR, so `just preflight` does not apply: no repository file changes.

## Questions for the Chief of Staff

None. Q3 settles the partial signal, Q4 the scope and $90 the budget.
