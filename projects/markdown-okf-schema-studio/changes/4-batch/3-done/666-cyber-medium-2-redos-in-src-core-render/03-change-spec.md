# Read crafted Markdown in linear time in the listed renderer scans

## Goal

Crafted text no longer makes the text scans listed in "The scans, reproduced" take quadratic or
exponential time. They then take time proportional to their input, or to pattern length x name
length for the glob. The CR claims this for the listed input shapes only, not for every slow input.

It covers the eleven MEDIUM ReDoS findings (CWE-1333) that the cyber-analysis report places in
`src/core/render/` (ten fixed here, one already fixed on `main` that only gets a test), and four
neighbouring scans of the same kind that the report does not name.

The rendered pages do not change, with one accepted exception: a glob pattern with a class that
starts with `]` now matches nothing.

## Decisions this follows

- Owner, 2026-12-22, verbatim (`02-answers.md`): "`cyber-medium-2` et `cyber-medium-3` => oui si
  pas d'impact utilisateur on fait".
- Rule: no behaviour change the user can see.
- Owner, 2026-12-22: glob classes starting with `]` are fixed in this CR; such a pattern matches
  nothing. The behaviour change is accepted for these patterns only, and `5e9de338` is then fully
  closed. So there is no fallback to today's expression, and the glob is not split into another CR.
- Owner, 2026-12-22: the neighbouring slow scans (unclosed `<details>`, `<kbd>`, repeated `<div `,
  colour `<span>`) are added to this CR, with identical output.
- Destination: running batch batch-16.
- Rules of cyber-analysis (`intake/cyber-analysis-rules.md`): no cost in performance, maintenance
  or complexity, and no new vulnerability; a fix that needs a choice goes to its own CR.

"No change" is read as: the same matches, the same captured text and the same line numbers for
every input, apart from the glob exception. For that reason no length limit is added anywhere,
although the report suggests some.

## The scans, reproduced

Measured on 2026-12-22 at `main` b25bc32e: the real modules bundled with esbuild, Node 24, Windows,
one run each. `n` is the number of repetitions. "Prototype" is the same call with the replacements
of "What changes". The last size of each row is the size its test uses.

| Finding | Place (`src/core/render/`) | Crafted input | Today | Prototype |
| --- | --- | --- | --- | --- |
| `8e8f504f` | `mystRawHtml.ts`, `holdsElements`, `tokenize` | `<div ` x n | 100,000: 13 ms. **Already fixed** by 0b393dbd (`htmlTagScan.ts`) | no change |
| `68f9e04e` | `mystSyntaxDetect.ts`, `inlineDollarLine` | n distinct `$a1$` in one paragraph | 4,000: 548 ms; 12,000: 5,822 ms | 43 ms |
| `dd2d5a9d` | `frontmatterValues.ts`, `oneLine` | n spaces inside a string of an object | 40,000: 854 ms; 100,000: 5,560 ms | 6 ms |
| `1b462282` | `chartInline.ts`, `typed` | n digits then `x` in a CSV cell | 40,000: 1,128 ms; 100,000: 7,795 ms | 3 ms |
| `6af508da` | `mystGridToctree.ts`, `EXPLICIT_TITLE` | `a`, n spaces, `b` in a toctree entry | 40,000: 853 ms; 100,000: 5,792 ms | 1 ms |
| `89ad99ea` | `mystGridToctree.ts`, `scanFirstHeading` | `# a`, n spaces, `b` | 40,000: 2,635 ms; 60,000: 6,296 ms | 1 ms |
| `eac5676d` | `mystGridToctree.ts`, `cleanHeading` | `# ` then `[` x n | 40,000: 781 ms; 100,000: 5,797 ms | 1 ms |
| `97a21950` | `mystContextTags.ts`, `UNSUPPORTED_CONTEXT_TAG` | `<a`, n spaces, `<` | 40,000: 845 ms; 100,000: 5,676 ms | 1 ms |
| `0d104bd1` | `mystBoxLines.ts`, `HTML_TAG` | `<a ` x n | 10,000: 129 ms; 60,000: 4,929 ms | 11 ms |
| `7cd9013e` | `mystBlockTransforms.ts`, `RAW_DETAILS_HEAD` | `<details>`, n spaces, `x` | 40,000: 1,014 ms; 100,000: 7,187 ms | 2 ms |
| `7cd9013e` | same file, `RAW_DETAILS_WHOLE` (`rawDetailsBody`) | same | 200,000: 2,303 ms; 450,000: 6,315 ms | 2 ms |
| `5e9de338` | `documentGlob.ts`, `listGlobDocuments` | `*a` x 14 then `b`, one file named with 30 `a` | 5,238 ms | 1 ms |
| `5e9de338` | same | `[]*(a+)+[b]`, one file named with 27 `a` | 4,349 ms | under 1 ms |
| neighbour | `mystBlockTransforms.ts`, `detailsClose` | n sibling `<details>` never closed | 4,000: 191 ms; 20,000: 4,967 ms | 9 ms |
| neighbour | `src/core/comments/inFileSource.ts`, `noteWrapped`, which calls `detailsClose` | n blocks `<details>` and one thread, through `readThreadSource` | 10,000: 1,402 ms; 20,000: 5,770 ms | 188 ms |
| neighbour | `mystBlockTransforms.ts`, `<kbd>` | n sibling `<kbd>` never closed | 10,000: 1,242 ms; 20,000: 4,973 ms | 8 ms |
| neighbour | `mystBlockTransforms.ts`, colour `<span>` | n sibling `<span style="color:red">` never closed | 10,000: 1,379 ms; 20,000: 5,555 ms | 9 ms |
| neighbour | `mystSyntaxDetect.ts`, the `<div … class … admonition` test | `<div ` x n in one HTML node | 20,000: 1,745 ms; 40,000: 4,990 ms | 1 ms |

The second half of `0d104bd1` (counting lines from the start for each tag) is already linear since
5b4de459.

## What changes

The equivalences below were checked by a differential fuzz of today's code against a prototype of
the replacement:

- 1 million random inputs for each text scan and for the `<div` test, 2 million for each
  `<details>` expression;
- 300,000 random sibling lists of `<details>`, `<kbd>` and `<span>` through the whole
  `normalizeRawDetailsAndKbd`, 213,757 of which held a match;
- 20,000 random documents through `readThreadSource`, 325 of which held a code block wrapped by a
  thread inside a `<details>`, the case that `noteWrapped` decides;
- 400,000 patterns with up to 6 names each for the glob.

No difference was found, except for the glob patterns of the accepted exception. The coder may write
the code differently, provided the same comparison holds.

**Some remedies written in the report are not equivalent to today's behaviour. Follow this
section, not the report.**

### `mystSyntaxDetect.ts` (`68f9e04e`, `<div `)

- **Dollar spans.** Read the `$...$` spans of a block once, not once per `inlineMath` node. For each
  block line range (`start:end`), build on first use a map from the span's content, whitespace runs
  replaced by one space, to the line of its **first** occurrence. Keep the same span expression and
  count lines incrementally. The map lives for one `detectMystSyntax` call. An empty value still
  gives no line.
- **`<div … class … admonition`.** Go through the matches of
  `/\bclass\s*=\s*["'][^"']*\badmonition\b/giu` in order. The answer is yes when a `<div\b` starts
  before one of them with no `>` between the two. Move the last `>` and the next `<div` forward with
  the matches, so that no text is read again. The recorded syntax and line do not change.

### `frontmatterValues.ts` (`dd2d5a9d`)

In `oneLine`, after `.trim()`: split on `\n`, trim each piece, drop the empty pieces, join with one
space. Dropping the empty pieces matters: without it, consecutive newlines give several spaces.

### `chartInline.ts` (`1b462282`)

In `typed`: `/^[+-]?(?:\d+(?:\.\d*)?|\.\d+)(?:e[+-]?\d+)?$/iu`. It accepts the same cells.

### `mystGridToctree.ts` (`6af508da`, `89ad99ea`, `eac5676d`)

The file has 771 lines and the limit is 800: put the replacement helpers in a new module of
`src/core/render/` if they would pass it.

- **Explicit title.** The entry is already trimmed. It has a title when it ends with `>`; the last
  `<` is not its first character; the text between them is not empty and holds no `>`; and the text
  before that `<`, trimmed at its end, holds none of `\n`, `\r`, U+2028, U+2029. Otherwise it is a
  plain entry, as today.
- **ATX heading.** Match only the prefix `/^ {0,3}#[ \t]+/u`. The rest is not a heading when it
  holds one of the four line terminators above. Remove trailing spaces and tabs; then remove a
  trailing run of `#` only when a space or tab stands before it **in the rest**, with those blanks.
  `# ##` still gives `##`.
- **Trailing `{#id}`.** When the heading, trimmed at its end, ends with `}`: search from just after
  the previous `}` and take the **first** `{#` that has whitespace before it; cut from the start of
  that whitespace. The report's "last `{#`" differs: `T {#a {#b}` gives `T` today.
- **Links `[text](target)`.** One pass from left to right: `[`, the first `]` after it, then `(`
  directly, then the first `)`. No `]` or no `)` left: stop. No `(` after the `]`: go on after
  that `]`.

The other replacements of `cleanHeading` are linear and stay.

### `mystContextTags.ts` (`97a21950`)

In `UNSUPPORTED_CONTEXT_TAG`, the attribute part becomes `\\s[^>]*` in place of `\\s+[^>]*|\\s*/`.
The lone `/` alternative stays.

### `mystBoxLines.ts` (`0d104bd1`)

Read the tags with the linear end-of-tag search that `TagScanner` (`htmlTagScan.ts`) already has:
make that search reusable, and do not copy it. `TagScanner.next` itself cannot be used, because this
module's grammar is wider. Keep these rules of `HTML_TAG`:

- a name may hold `:`, and matching keeps the flags `iu`;
- after the name comes `>`, `/` or whitespace, otherwise it is no tag;
- a closing tag may carry attributes;
- an unclosed `<!--` swallows the rest of the value;
- a tag is self-closed when the character before `>` is `/` and that `/` is not directly after the
  name: `<div />` is self-closed, `<div/>` counts as an opening tag.

`mystRawHtml.ts` and `disallowedHtml.ts`, which use `TagScanner`, keep their behaviour.

### `mystBlockTransforms.ts` and `inFileSource.ts` (`7cd9013e`, `<details>`, `<kbd>`, `<span>`)

- `RAW_DETAILS_HEAD`: the end becomes `\s*(?:<summary>([^<]*)<\/summary>\s*)?$`.
- `RAW_DETAILS_WHOLE`: add `(?!\s)` right after the `\s*` that follows `>`.

Flags and capture groups of both do not change.

**Closing tags.** Today each opening tag searches its closing tag among all the siblings after it.
Find them all in one pass over the sibling list instead:

- **`<details>`**: a stack. A head block is pushed; a `</details>` block pops the last head and is
  its close; a `</details>` on an empty stack is ignored; a head left on the stack has no close.
- **Colour `<span>`**: a second, separate stack, with today's expressions. Every
  `<span>` or `<span …>` is pushed, not only the coloured ones.
- **`<kbd>`**: no nesting. The close is the next `</kbd>` after the tag, whatever stands between.

Two points keep nested tags correct and fast:

- `normalizeRawDetailsAndKbd` calls itself on the content of each wrapper it makes. Do not pair again
  there: hand down the pairs of the original list, and count a close outside the wrapper's content as
  no close. Pairing again at each level made the prototype twice as slow as today on nested tags;
  handing the pairs down makes 2,000 nested `<details>` take 44 ms where today takes 225 ms.
- A `rawDetails` wrapper starts with its `rawSummary` child, which is not in the original list; a
  colour span wrapper has no such child. The positions handed down differ by one between the two.

`noteWrapped` in `src/core/comments/inFileSource.ts` calls `detailsClose` for each sibling. It uses
the same pairing, computed once for its own list (`nodes`, after `commentsApart`). Share one function
between the two files, and remove `detailsClose` if nothing uses it any more.

### `documentGlob.ts` and `src/host-web/webFiles.ts` (`5e9de338`)

Merging repeated wildcards, as the report suggests, is not enough: `*a*a*a` still blows up. Replace
the use of the expression by a matcher that advances a set of pattern positions over the name, one
code point at a time, in time proportional to pattern length x name length.

- Export `globMatcher(pattern): (name: string) => boolean` in place of `globToRegExp`. Its three
  users move to it: `listGlobDocuments`, and in `webFiles.ts` `excludeMatchers` and the search
  without application support.
- Same meaning as today: `*` is any run without `/`; `**` any run without a line terminator; `**/`
  an optional folder prefix; `?` one character that is not `/`; `[...]` a class (`!` first negates
  it, and `[!]` alone still matches any one character); an unclosed `[` is itself; everything else is
  literal.
- **The accepted exception.** When a `[` that would open a class is directly followed by `]`, the
  whole pattern matches nothing: no error, no document listed, and an exclude pattern of this kind
  excludes nothing. This is decided before the validation below. Today such a pattern gives one of
  three results, which all become "matches nothing": `[]a]*` and `[]` throw a `SyntaxError` (a
  `{toctree}` with `:glob:` then fails the whole render); `[]*x[y]` lists nothing; `[]*[a]` lists
  `a.md`.
- For every other pattern, still build the full `RegExp` once, to validate only, so an invalid class
  such as `[z-a]` throws the same error as today. It is never run on a name.
- The limits of the walk (200 matches, 400 folders, 8 levels) do not change.

Prototype figures: 50 names of 200 characters against `*a` x 500 then `b` take 48 ms in all. On
20,000 ordinary paths the matcher takes 10 to 33 ms where the expression takes 0.4 to 3.4 ms, that
is under 2 microseconds more per name, on a walk whose cost is reading folders.

### `mystRawHtml.ts` (`8e8f504f`)

No source change. `test/core/render/disallowedHtml.test.ts` ("100 000 characters of unclosed tags
stay linear: under 3 seconds", PREVIEW-012#S7) already covers `<script `, `<xmp>` and
`<textarea a="b` through the whole render, but not `<div `: add that shape to its list.

## Requirements

No requirement touched here is `approved` (all eight are `proposed`), so no owner agreement is
needed. Add one boundary scenario to each, with the next free number at the time of the change. A
scenario names only the input shapes of its row, never "crafted input" in general:

| SwRS (`SwRS-MDOKFSTUDIO-...`) | Input shapes its scenario names |
| --- | --- |
| `MYST-017` | many distinct `$...$` spans in one paragraph (`68f9e04e`); repeated `<div ` in one HTML block |
| `PREVIEW-014` | a long run of spaces inside a string of an object value (`dd2d5a9d`) |
| `DIAG-021` | a long run of digits followed by a letter in a data cell (`1b462282`) |
| `MYST-014` | a long run of spaces in a toctree entry (`6af508da`) or in the first heading (`89ad99ea`); repeated `[` in the first heading (`eac5676d`); repeated wildcards in a glob entry (`5e9de338`) |
| `MYST-005` | a tag name followed by a long run of spaces and no `>` (`97a21950`) |
| `EDIT-005` | repeated `<a ` in one HTML block (`0d104bd1`) |
| `PREVIEW-012` | `<details>` followed by a long run of spaces (`7cd9013e`); repeated `<div ` (`8e8f504f`); many `<details>`, `<kbd>` or colour `<span>` never closed |
| `REVIEW-064` | many `<details>` never closed in a document that holds a comment thread |

- `MYST-014` also gets a refusal scenario for the accepted exception: a glob entry with a class that
  starts with `]` lists no document, and the page renders.
- `MYST-017` also gets a "Known issue:" line under `### Known issues` (same form as in
  `SwRS-MDOKFSTUDIO-DELIV-001`): finding the line of a strikethrough, a display math, a substitution
  or an inline attribute reads the block again from its start for each of them (`refine`). A
  paragraph of 8,000 plain lines followed by 8,000 lines with `~~a~~` takes about 1 second. This CR
  does not change it.
- Any other shape found still slow while doing this CR gets a "Known issue:" line in its
  requirement, not a wider claim.

Put `@implements_req` and `@tests_req` at the code and tests concerned (the markers of `detailsClose`
move with its code), run `just requirements-update`, and add a dated entry to
`requirements/tiers/log.md`.

## Tests

In the existing test files of each module where there is one:

1. **Hostile input**, one test per row of the table of scans, at the last size of the row, calling
   the module of the head under test, not a copy of its code.
   - Each test measures its own time and asserts it, as `disallowedHtml.test.ts` does:
     `const started = Date.now(); …; assert.ok(Date.now() - started < 1000, …)`. The `timeout` option
     of `node:test` is not used for this: it does not fail a synchronous test.
   - Each test asserts the result as well as the time.
   - At these sizes the base takes 4.3 to 7.8 seconds a test and ends, so it fails on the assertion;
     the prototype takes at most 188 ms. The `<div ` shape of `8e8f504f` passes on the base and keeps
     the 3-second limit of the test it joins.
   - If a size passes on the base on the coder's machine, raise it, but keep it ending within about
     10 seconds. For the glob, one more `a` in the name doubles the time of `[]*(a+)+[b]`.
   - The tests of the `<details>`, `<kbd>` and `<span>` rows call `normalizeRawDetailsAndKbd`,
     `rawDetailsBody` or `readThreadSource`, not `renderMyst`: see the stack limit under "Out of
     scope".
2. **Same result as before**, one seeded pseudo-random comparison per rewritten scan, with today's
   code kept in the test as the reference, as `test/core/render/htmlTagLines.test.ts` already does.
   - Extend that file's pieces with attributes, unclosed tags and quotes, `<div/>`, `<div />`, names
     with `:`, and unclosed comments.
   - The sibling lists mix `<details>`, `<kbd>` and `<span>`, opened, closed, nested, crossed and
     left open.
   - The glob comparison leaves out the patterns of the accepted exception, and only those.
   - Each comparison asserts that a good share of its inputs match, and stays within a few seconds.
3. **Named cases**: `# ##`; `T {#a {#b}`; an object value holding consecutive newlines; cells `1.`,
   `.5`, `1e3` and `1.x`; glob `**/`, `[!a]`, `[!]`, an unclosed `[`, `[z-a]` (same error) and a name
   with an emoji; a colour span that opens inside a `<details>` and closes after it.
4. **The accepted exception**: `[]a]*`, `[]`, `[]*x[y]` and `[]*[a]` list nothing and throw nothing,
   through `listGlobDocuments`; a `{toctree}` with `:glob:` and `[]a]*` renders its page.
5. `test/host-web/webFiles.test.ts` stays green, with a case for an exclude list `{a,b}` if it has
   none, and one for an exclude pattern `[]*[a]`, which excludes nothing.

## Release note, documentation

- `CHANGELOG.md`, under `## Unreleased`, one `fix:` line that says only what is fixed: long runs of
  spaces, digits, brackets or unclosed tags, and toctree glob patterns with many wildcards, no longer
  slow the preview down in the scans of this CR; pages are unchanged, except that a toctree glob
  pattern with a class starting with `]` (such as `[]a]*`) now matches no document. It ends with the
  CR and PR references, as `pull-request.guidelines.md` asks. It does not say that a crafted document
  can no longer freeze the preview.
- Commit type and scope: `fix(render)`.
- No setting, command, message or rendered syntax changes, so the writing skill, the CFM
  specification and the UI stay as they are. Neither the skill nor `docs/cfm/` mentions globs.

## Out of scope

- `b27fc994`: done in cyber-medium-4.
- `1ef4152e` and the comment findings: `cyber-medium-3`, in the same batch. This CR changes only
  `noteWrapped` in `src/core/comments/inFileSource.ts`.
- `938d07cf` and the LOW findings: `cyber-low-redos-in-src-page`.
- Any length or count limit on documents, cells, headings or patterns.
- `refine` in `mystSyntaxDetect.ts`: recorded as a known issue (see "Requirements").
- The stack limit: a document of 5,000 blocks `<details>` or `<b>` never closed makes `renderMyst`
  fail with "Maximum call stack size exceeded", on the base and with the prototype alike. This is an
  error, not a slow scan, and it is not changed.
- The separate glob copy in `test/site/cfmCapture.ts`, which is a test tool.

## Evidence

1. The time of each row of the table of scans, base and head, same machine and same sizes.
2. The hostile tests red on the base (with the measured time in the message) and green on the head,
   `8e8f504f` excepted; the comparison tests green, with their counts of inputs and matches.
3. The rendered HTML of the Markdown documents of `docs/` and of the test fixtures, base against
   head: identical byte for byte, or the list of differences. The number of documents compared is
   given.
4. `just preflight` passes, and CI is green at the pushed head.
5. The PR body lists each finding and each neighbour with its state (fixed, already fixed), the
   accepted change of the glob patterns with a class starting with `]`, the known issue recorded,
   and the requirement IDs changed.

## Open questions

None.
