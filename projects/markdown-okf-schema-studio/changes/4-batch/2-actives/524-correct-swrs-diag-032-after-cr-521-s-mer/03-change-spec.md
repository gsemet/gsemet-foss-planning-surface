# Correct SwRS DIAG-032 after CR-521's merge

Short name: `diag032-fix`. Destination: running batch batch-11. Spec critic: no (recorded in
`02-answers.md`: documents only, the patch was already inspected in rounds 8 and 9).

## Goal

PR #553 (CR-521) was merged on 2026-12-01 at its round-7 head 31251f7 (merge 011f0f5e on
`main`). Its round-7 Verifier found that two statements of the proposed requirement
SwRS-MDOKFSTUDIO-DIAG-032 do not say what the merged page does, and the round-8 draft of the log
entry named one new S8 row where the fix adds two. The requirements must say what `main` does.
This change corrects the documents only: no product, test or behaviour change.

## What changes

### 1. `requirements/tiers/swrs/diagrams/SwRS-MDOKFSTUDIO-DIAG-032.md`

Apply the SwRS part of `round-8-9-fixes.patch` (this CR's folder) as it is, on current `main`
(it applies cleanly on 011f0f5e, `git apply --check` passes):

- **S8, the row on the start line** (line 127 on `main`): the characters skipped before `@start`
  become U+0001 to U+0020 and no-break spaces (was U+0000 to U+0020). The forms that do not
  begin a start line become: `\start`, `@START`, `@ start`; `@start` after U+200B or U+0085, or
  after a U+0000 typed in a fenced block (Markdown turns it into U+FFFD), at the start of the
  block or under a comment; `@start` after U+2003, U+3000, U+FEFF or U+202F under a comment. In
  each of these the engine draws the banner. The earlier text said that U+2003, U+3000, U+FEFF
  and U+202F give the banner wherever they stand, which is false at the very start of the block.
- **S8, new row on the trimmed characters**: U+2003, U+3000, U+FEFF or U+202F before `@start` at
  the very start of the block, with at most other white space before it, is trimmed off by the
  page before the engine and the error-picture check read the source. Expected: a valid diagram
  is drawn (state `rendered`, source disclosure hidden); a JSON, YAML or EBNF diagram that does
  not parse ends in the state `error` with its source disclosure shown, under its own message.
  On `main` this trim is `diagram.textContent?.trim()` in `render` of
  `createPlantUmlDiagramRenderer`, `src/page/modules/plantumlDiagram.ts` (JavaScript's `trim`
  removes U+2003, U+3000, U+FEFF and U+202F, not U+200B or U+0085).
- **S8, new row on U+0000 in a `.puml` file**: a U+0000 before `@start` in a `.puml` file, at the
  start of the file or under a comment, is not held by the page. Expected: a JSON diagram that
  does not parse ends in the state `error` with its source disclosure shown, under its own
  message.
- **Known issues, the kind** (line 145 on `main`): remove "a JSON, YAML or EBNF diagram reached
  only through an include counts as drawn when it fails" (of the 27 include forms the round-7
  Verifier ran, each one the engine answered with an error picture ended in the state `error`),
  and say "the start-line forms it names" (the S8 row) where it said "the start-line forms the
  verification lists".

Nothing else in the file changes: front matter, statement, other rows, other Known issues,
verification notes and criteria stay as on `main`. `req_lifecycle` stays `proposed`; no
approved requirement (StRS or SwRS) changes.

### 2. `requirements/tiers/log.md`

Add the patch's entry as it is: a new `## 2026-12-01` section above `## 2026-11-27`, heading
"Two statements on a failed PlantUML figure follow the page (CR-521)", with its reason (no
behaviour and no approved requirement changes) and three items:

- Corrected: the trimmed characters, U+200B and U+0085, U+0000 in a fenced block (U+FFFD) and in
  a `.puml` file, the start line read after U+0001 to U+0020 and no-break spaces "not after every
  control character as the entry of the fourth verification says"; it names the S8 row on the
  start line **and the two new rows** (trimmed characters; U+0000 in a `.puml` file). This is the
  round-9 fix of the round-8 text, which named one new row.
- Removed: the include statement of the Known issue on the kind, with the 27 include forms.
- Changed (wording only): "the start-line forms the S8 row on the start line names".

The 2026-11-27 entries, the fourth-verification line included, stay as they are: the new entry
corrects them, it does not rewrite history.

### 3. Generated files

Run `just requirements-update` (`okfreq update-coverage requirements`, then
`okfreq lint requirements --prose --check-links --project-root .`) and commit whatever it
regenerates. No `@implements_req` or `@tests_req` marker moves or is added: no code or test
changes.

## Decisions (from `02-answers.md`)

1. diag032-fix-Q1, content A: the round 8-9 fixes as they are (`round-8-9-fixes.patch`: SwRS
   DIAG-032 lines 127 and 145, the S8 rows on trimmed characters and on U+0000 in a `.puml` file,
   the `requirements/tiers/log.md` entry), rebased on `main`, `just requirements-update`, then an
   Inspector and a Verifier that checks every statement against `main`. No code change.
2. diag032-fix-Q2, grilled enough A: specified for the running batch batch-11.

## Out of scope

- Any change under `src/`, `test/`, `tests/`, `sphinx/`, `scripts/`, the `justfile`,
  `package.json` or `.github/`. In particular the comment of `startWord` in
  `src/page/modules/plantumlDiagram.ts` ("after any characters up to U+0020"), which describes
  the function, not the page, stays.
- The writing skill `skills/writing-for-markdown-okf-schema-studio/`: no rendered syntax changes.
- Release notes: no user-visible change.
- The uncommitted worktree `markdown-okf-schema-studio.worktrees/batch-11-CR-521` and the
  CR-521 folder under `4-batch/3-done/`: the patch in this CR's folder is the source; neither is
  edited here.
- New statements about include forms, other characters or other kinds beyond what the patch says.

## Evidence (acceptance)

- The diff of the PR touches only `requirements/tiers/swrs/diagrams/SwRS-MDOKFSTUDIO-DIAG-032.md`,
  `requirements/tiers/log.md` and the files `just requirements-update` regenerates; the DIAG-032
  and log hunks equal the patch's.
- `just requirements-update` and `just requirements-lint` pass at the PR head; the requirements
  check as CI runs it (`okfreq validate --check-links --project-root .`, coverage with CI's okfreq
  version) passes before the PR opens; `just preflight` passes (constitution, section 4; on
  Windows its static stage, CI runs the rest).
- An Inspector finds the PR matches this specification.
- A Verifier finds each changed statement true against `main`'s behaviour at the PR head (the
  page read from the shipped files at that head, not a copy), by running it in the page with the
  real engine, light and dark where the row says so:
  - S8 start line: `\start`, `@START`, `@ start`; `@start` after U+200B and after U+0085, at the
    block start and under a comment; a U+0000 typed in a fenced block (becomes U+FFFD), at the
    block start and under a comment; U+2003, U+3000, U+FEFF and U+202F under a comment: each
    gives the banner and ends in the state `error`. Characters U+0001 to U+0020 and a no-break
    space before `@start` do begin a start line.
  - Trimmed characters: each of U+2003, U+3000, U+FEFF and U+202F at the very start of the block
    (alone and after other white space): a valid diagram ends `rendered` with the source
    disclosure hidden; unparsable JSON, YAML and a bad EBNF rule end `error` with the source
    shown under their own message.
  - U+0000 in a `.puml` file, at the file start and under a comment, before `@startjson` with data
    that does not parse: `error`, source shown, JSON message.
  - Known issue on the kind: no remaining statement that an include-only JSON, YAML or EBNF
    failure counts as drawn; the remaining text is true.
  - Log entry: each sentence true against `main` and against the DIAG-032 text it describes,
    two new S8 rows named.
- No code change (diag032-fix-Q1): a statement the Verifier finds false is corrected in the
  document, never by changing the product.

## Questions for the Chief of Staff

None. The answers settle the content (the patch as it is) and the destination.
