# Make crafted Markdown unable to slow the text scans of the renderer

## Goal

A Markdown document, or a chart data file next to it, must not be able to freeze the preview by
making one of the renderer's text scans take quadratic or exponential time. Every document that
renders today still renders to the same page: the user sees no change except that crafted input no
longer hangs.

This CR covers the eleven MEDIUM ReDoS findings (CWE-1333) that the cyber-analysis report places in
`src/core/render/`. Ten are fixed here; one was already fixed on `main` and only gets a test.

## Decisions this follows

- Owner, 2026-12-22, verbatim (`02-answers.md`): "`cyber-medium-2` et `cyber-medium-3` => oui si
  pas d'impact utilisateur on fait".
- Rule: no behaviour change the user can see. A finding whose fix would change one is left out and
  reported, with the reason. One corner of `5e9de338` falls under this rule (see "Left out").
- Destination: running batch batch-16.
- Rules of cyber-analysis (`intake/cyber-analysis-rules.md`): no cost in performance, maintenance
  or complexity, and no new vulnerability; a fix that needs a choice goes to its own CR.

"No change" is read as: the same matches, the same captured text and the same line numbers for
every input. For that reason no length limit is added anywhere, although the report suggests some.

## The findings, reproduced

Measured on 2026-12-22 at `main` b25bc32e: the real modules bundled with esbuild, Node 24, Windows,
one run each. `n` is the number of repetitions.

| Finding | Place (`src/core/render/`) | Crafted input | Time today |
| --- | --- | --- | --- |
| `8e8f504f` | `mystRawHtml.ts`, `holdsElements`, `tokenize` | `<div ` x n | n = 100,000: 13 ms. **Already fixed** by 0b393dbd (`htmlTagScan.ts`) |
| `68f9e04e` | `mystSyntaxDetect.ts`, `inlineDollarLine` | n distinct `$a1$` in one paragraph | 2,000: 137 ms; 4,000: 548 ms |
| `dd2d5a9d` | `frontmatterValues.ts`, `oneLine` | n spaces inside a string of an object | 20,000: 218 ms; 40,000: 854 ms |
| `1b462282` | `chartInline.ts`, `typed` | n digits then `x` in a CSV cell | 20,000: 275 ms; 40,000: 1,128 ms |
| `6af508da` | `mystGridToctree.ts`, `EXPLICIT_TITLE` | `a`, n spaces, `b` in a toctree entry | 20,000: 215 ms; 40,000: 853 ms |
| `89ad99ea` | `mystGridToctree.ts`, `scanFirstHeading` | `# a`, n spaces, `b` | 20,000: 663 ms; 40,000: 2,635 ms |
| `eac5676d` | `mystGridToctree.ts`, `cleanHeading` | `# ` then `[` x n | 20,000: 200 ms; 40,000: 781 ms |
| `97a21950` | `mystContextTags.ts`, `UNSUPPORTED_CONTEXT_TAG` | `<a`, n spaces, `<` | 20,000: 233 ms; 40,000: 845 ms |
| `0d104bd1` | `mystBoxLines.ts`, `HTML_TAG` | `<a ` x n | 5,000: 32 ms; 10,000: 129 ms |
| `7cd9013e` | `mystBlockTransforms.ts`, `RAW_DETAILS_HEAD` | `<details>`, n spaces, `x` | 20,000: 253 ms; 40,000: 1,014 ms |
| `7cd9013e` | same file, `RAW_DETAILS_WHOLE` | same | 100,000: 561 ms; 200,000: 2,303 ms |
| `5e9de338` | `documentGlob.ts`, `globToRegExp` | `*a` x n then `b`, on a name of 30 `a` | 8: 86 ms; 10: 477 ms; 14: 2,632 ms, for one name |

The second half of `0d104bd1` (counting lines from the start for each tag) is already linear since
5b4de459.

## What changes

The equivalences below were checked by a differential fuzz of today's expression against a
prototype of the replacement: 1 million random inputs for each text scan (2 million for each
`<details>` expression), 400,000 patterns with up to 6 names each for the glob. No difference was
found, except the glob corner under "Left out". On hostile inputs of 100,000 to 1.2 million
characters, every text-scan prototype finished in under 100 ms. The coder may write the code
differently, provided the same comparison holds.

**Some remedies written in the report are not equivalent to today's behaviour. Follow this
section, not the report.**

### `mystSyntaxDetect.ts` (`68f9e04e`)

Read the `$...$` spans of a block once, not once per `inlineMath` node. For each block line range
(`start:end`), build on first use a map from the span's content, whitespace runs replaced by one
space, to the line of its **first** occurrence. Keep the same span expression and count lines
incrementally. The map lives for one `detectMystSyntax` call. An empty value still gives no line.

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

### `mystBlockTransforms.ts` (`7cd9013e`)

- `RAW_DETAILS_HEAD`: the end becomes `\s*(?:<summary>([^<]*)<\/summary>\s*)?$`.
- `RAW_DETAILS_WHOLE`: add `(?!\s)` right after the `\s*` that follows `>`.

Flags and capture groups do not change.

### `documentGlob.ts` and `src/host-web/webFiles.ts` (`5e9de338`)

Merging repeated wildcards, as the report suggests, is not enough: `*a*a*a` still blows up. Replace
the use of the expression by a matcher that advances a set of pattern positions over the name, one
code point at a time, in time proportional to pattern length x name length.

- Export `globMatcher(pattern): (name: string) => boolean` in place of `globToRegExp`. Its three
  users move to it: `listGlobDocuments`, and in `webFiles.ts` `excludeMatchers` and the search
  without application support.
- Same meaning as today: `*` is any run without `/`; `**` any run without a line terminator; `**/`
  an optional folder prefix; `?` one character that is not `/`; `[...]` a class (`!` first negates
  it); an unclosed `[` is itself; everything else is literal.
- Still build the full `RegExp` once, to validate only, so an invalid class such as `[z-a]` throws
  the same error as today. It is never run on a name (except under "Left out").
- The limits of the walk (200 matches, 400 folders, 8 levels) do not change.

Prototype figures: 50 names of 200 characters against `*a` x 500 then `b` take 48 ms in all. On
20,000 ordinary paths the matcher takes 10 to 33 ms where the expression takes 0.4 to 3.4 ms, that
is under 2 microseconds more per name, on a walk whose cost is reading folders.

### `mystRawHtml.ts` (`8e8f504f`)

No source change. No test under `test/core/render/` was found that covers this case, so add the one
listed below.

## Left out, and reported

**Glob patterns with a class that starts with `]`** (for example `[]*(a+)+[b]`), part of
`5e9de338`. Today's translation closes such a class too early, so the rest of the pattern is run as
a raw regular expression. That is still exponential: `[]*(a+)+[b]` against 26 `a` takes 1,819 ms.
Reproducing what these patterns match today would need the regular expression itself; any fix
changes which documents they list. By the owner's rule, `globMatcher` keeps running today's
expression for these patterns only, with a comment that says why, and the PR body reports it. See
question 1.

## Requirements

No requirement touched here is `approved` (all seven are `proposed`), so no owner agreement is
needed. The normative statements do not change. Add one boundary scenario to each, "crafted input is
read in linear time", with the next free number at the time of the change:

| SwRS (`SwRS-MDOKFSTUDIO-...`) | Findings |
| --- | --- |
| `MYST-017` | `68f9e04e` |
| `PREVIEW-014` | `dd2d5a9d` |
| `DIAG-021` | `1b462282` |
| `MYST-014` | `6af508da`, `89ad99ea`, `eac5676d`, `5e9de338` (time proportional to pattern x name; its scenario names the `[]` exception) |
| `MYST-005` | `97a21950` |
| `EDIT-005` | `0d104bd1` |
| `PREVIEW-012` | `7cd9013e`, `8e8f504f` |

Put `@implements_req` and `@tests_req` at the code and tests concerned, run
`just requirements-update`, and add a dated entry to `requirements/tiers/log.md`.

## Tests

In the existing test files of each module where there is one:

1. **Hostile input**, one test per row of the findings table, `8e8f504f` included, calling the
   module of the head under test, not a copy of its code. Size: 100,000 repetitions (20,000 nodes
   for `68f9e04e`; `*a` x 500 for the glob). Each test has `{ timeout: 10_000 }` and asserts the
   result as well as the end. Each must fail or time out on the base commit, except `8e8f504f`. If
   a size still passes on the base, raise it until it does not.
2. **Same result as before**, one seeded pseudo-random comparison per rewritten scan, with today's
   expression kept in the test as the reference, as `test/core/render/htmlTagLines.test.ts` already
   does. Extend that file's pieces with attributes, unclosed tags and quotes, `<div/>`, `<div />`,
   names with `:`, and unclosed comments. Each comparison asserts that a good share of its inputs
   match, and stays within a few seconds.
3. **Named cases**: `# ##`; `T {#a {#b}`; an object value holding consecutive newlines; cells `1.`,
   `.5`, `1e3` and `1.x`; glob `**/`, `[!a]`, an unclosed `[`, `[z-a]` (same error) and a name with
   an emoji.
4. `test/host-web/webFiles.test.ts` stays green, with a case for an exclude list `{a,b}` if it has
   none.

## Release note, documentation

- `CHANGELOG.md`, under `## Unreleased`, one `fix:` line: a crafted document, chart data file or
  toctree pattern can no longer freeze the preview through these text scans; pages are unchanged. It
  ends with the CR and PR references, as `pull-request.guidelines.md` asks. It does not claim that
  every slow input is closed (see "Left out" and question 2).
- Commit type and scope: `fix(render)`.
- No setting, command, message or rendered syntax changes, so the writing skill, the CFM
  specification and the UI stay as they are.

## Out of scope

- `b27fc994`: done in cyber-medium-4.
- `1ef4152e` and the comment findings: `cyber-medium-3`, in the same batch.
- `938d07cf` and the LOW findings: `cyber-low-redos-in-src-page`.
- Any length or count limit on documents, cells, headings or patterns.
- The separate glob copy in `test/site/cfmCapture.ts`, which is a test tool.
- The neighbouring slow scans of question 2.

## Evidence

1. The time of each row of the findings table, base and head, same machine and same sizes.
2. The hostile tests red on the base and green on the head; the comparison tests green, with their
   counts of inputs and matches.
3. The rendered HTML of the Markdown documents of `docs/` and of the test fixtures, base against
   head: identical byte for byte, or the list of differences. The number of documents compared is
   given.
4. `just perf-kpi` shows no KPI worse than the base beyond its usual noise.
5. `just preflight` passes, and CI is green at the pushed head.
6. The PR body lists each finding with its state (fixed, already fixed, part left out with the
   reason) and the requirement IDs changed.

## Questions for the Chief of Staff

1. **Glob class starting with `]`.** Keep it left out, as written above, or close it too? Closing it
   changes what such a pattern lists, for example `[]*x[y]`, a form nobody is likely to write.
   Recommendation: close it by letting these patterns match no document, because otherwise a
   crafted document can still freeze the preview through `5e9de338`. This needs the owner's yes,
   since the rule excludes visible changes.
2. **Neighbouring slow scans, not in the report.** Three more were measured in the same files:
   unclosed `<details>` blocks (`detailsClose`, 4,000: 191 ms), unclosed `<kbd>`
   (`normalizeRawDetailsAndKbd`, 10,000: 1,242 ms) and `<div ` repeated in `detectMystSyntax`
   (20,000: 1,745 ms). The colour `<span>` scan has the same shape and was not measured.
   Add them here or file them apart? Recommendation: file them as their own CR, so that this one
   stays the report's list.
