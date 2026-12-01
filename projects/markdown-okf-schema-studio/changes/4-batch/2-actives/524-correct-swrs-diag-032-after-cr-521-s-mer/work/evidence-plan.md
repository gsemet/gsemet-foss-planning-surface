# Evidence plan (Verifier)

Head to prove: the PR's pushed head. Documents only, so the claims are about two documents, and
the product they describe is `main` (011f0f5e), identical in `src/` at the head.

## How

- Run the page in a real browser (the project's Playwright Chromium) with the real engine
  (@plantuml/core from the worktree's `node_modules`), with the page built from the shipped files
  at the head (the build the visual stage uses), never a copied or re-typed function. Block sources
  go through the real path: Markdown to page for fenced blocks (U+FFFD included), and the real
  `.puml` file path for the `.puml` rows. Check in the harness that each tested character really
  reaches the page (print the code points of the block's text), so a lost character cannot pass.
- Harnesses of the earlier verification may be read and reused as a starting point
  (`changes/4-batch/3-done/521-remove-diagram-source-disclosure/work/verifier/*.cjs` in the
  planning surface, read only); none of their results counts.
- Observe per case: the figure's state (`rendered` or `error`), the source disclosure shown or
  hidden, and the picture's message (banner, JSON, YAML, EBNF).
- No row of the changed text says "light and dark" by itself; the table rows on the error pictures
  do ("in the light and dark modes"), so run each case in both.

## Claims

1. Diff: the PR touches only `requirements/tiers/swrs/diagrams/SwRS-MDOKFSTUDIO-DIAG-032.md` and
   `requirements/tiers/log.md` (`just requirements-update` regenerates nothing at the head), and the
   hunks equal `round-8-9-fixes.patch`; front matter, statement, other rows, other Known issues,
   verification notes and criteria equal `main`; `req_lifecycle: proposed`.
2. `just requirements-update` leaves the tree unchanged, `just requirements-lint` passes,
   `okfreq validate --check-links --project-root .` and `okfreq update-coverage requirements --check`
   pass at the head (report the okfreq version and compare with CI's).
3. S8 start line: `\start`, `@START`, `@ start`; `@start` after U+200B and after U+0085, at the
   block start and under a comment; a U+0000 typed in a fenced block (it reaches the page as
   U+FFFD), at the block start and under a comment; U+2003, U+3000, U+FEFF and U+202F under a
   comment: each gives the banner and ends `error`, source shown.
4. S8 start line, the other side: each character from U+0001 to U+0020, and a no-break space,
   before `@start` begins a start line (a JSON source that does not parse shows its own JSON
   message, not the banner, and ends `error`). State how a character that Markdown or the page
   turns into a line break (U+000A, U+000D) or otherwise alters behaves, and whether the sentence
   stays true for it.
5. Trimmed characters row: each of U+2003, U+3000, U+FEFF, U+202F at the very start of the block,
   alone and after other white space (the row says "at most other white space before it"; try
   several kinds, a blank line included): a valid diagram ends `rendered` with the source
   disclosure hidden; unparsable JSON, unparsable YAML and a bad EBNF rule end `error`, source
   shown, under their own message. Confirm from the source at the head that the trim is the page's
   (`diagram.textContent?.trim()`), before the engine and the error-picture check read the source.
6. `.puml` row: U+0000 in a `.puml` file, at the file start and under a comment, before
   `@startjson` with data that does not parse: `error`, source shown, the JSON message.
7. Known issue on the kind: the file holds no statement that an include-only JSON, YAML or EBNF
   failure counts as drawn; the remaining two sentences are true (kind read from the start line of
   the diagram source itself). Run include forms (at least: `!include` of a local `.puml` with
   `@startjson`/`@startyaml`/`@startebnf` data that fails, with and without a start line in the
   including block) and say whether any failed include ends `rendered`; if one does, say exactly
   which, since the removed statement would then have been true for it.
8. Log entry: each sentence of the 2026-12-01 entry true against the behaviour (claims 3 to 7) and
   against the DIAG-032 text it describes; it names the two new S8 rows; entries of 2026-11-27 and
   older are unchanged. The "27 include forms" figure: say what record it rests on (the earlier
   verification's files) and whether that record bears it out.
9. PR body (`work/pr-body.md` and the posted description, read from the forge): each statement,
   table cell and Known gap true; no internal reference; Impacts says "No visual change" with the
   reason; checked boxes match recorded notes and the forge's checks.

A statement found false is a `NOT VERIFIED` naming the statement and the observed behaviour. The
fix is in the document, never in the product.
