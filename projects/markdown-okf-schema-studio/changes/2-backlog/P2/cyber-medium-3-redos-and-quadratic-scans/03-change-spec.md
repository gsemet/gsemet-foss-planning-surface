# Comment threads and SVG styles are read in linear time

## Goal

A Markdown document written to be hostile can freeze Markdown OKF Studio while it reads review threads or an SVG picture. After this change those documents are read in linear time, and every document, hostile or not, gives exactly the result it gives today.

The owner's decision (2026-12-22): "`cyber-medium-2` et `cyber-medium-3` => oui si pas d'impact utilisateur on fait".

The change runs in batch-16. It covers the four findings of the security report (`intake/cyber-analysis-report.md`, 2026-12-07) that sit in `src/core/comments` and `src/core/security`.

| Finding | Weakness | Place | What is slow |
| --- | --- | --- | --- |
| `1ef4152e` | CWE-1333 | `src/core/security/svgSanitizer.ts`, `styleDeclarations` | The regular expression that removes `!important` |
| `500a08b6` | CWE-1333 | `src/core/comments/inlineThread.ts`, `parseThreadBody` | The regular expressions that remove trailing spaces and line breaks |
| `4769e3b7` | CWE-407 | `src/core/comments/inFileThreads.ts`, `findThreadComments` | The search for `-->`, restarted for each opening |
| `186a2498` | CWE-1333, CWE-407 | `src/core/comments/inFileThreads.ts`, `readThreadBlock` | The trailing space expression, and the search for a missing closing tag |

The report also asks for a chart fix in this area. None is left: the chart findings belong to `cyber-medium-2` (`chartInline`) or were fixed by CR-577.

### Cost today

Measured on 2026-12-22 on the owner's Windows machine, with the patterns copied from `main` at `b25bc32e` and run alone in Node, not through the extension.

| Pattern | Input | Time |
| --- | --- | --- |
| `/\s*!important$/iu` | 200,000 spaces between two letters | 23.7 s |
| `/[ \t]+$/u` | 200,000 spaces between two letters | 45.5 s |
| `/\n+$/u` | 200,000 line breaks between two letters | 26.0 s |
| `indexOf("-->")` for each opening | 40,000 openings, 840 kB, one `-->` at the end | 6.2 s |

The SVG source limit is 400,000 characters, so the first case can be twice as long as the one measured.

## Rule for the whole change

No change the user can see (owner's answer). The output of each function stays identical, for valid and malformed input. A part of a fix that would change what is shown is left out and reported with its reason; see "Out of scope". The fix adds no new limit, message, setting or dependency, and does not make normal documents slower.

## What changes

### `src/core/security/svgSanitizer.ts`

`styleDeclarations` removes a final `!important` without the backtracking expression:

- take the trimmed value;
- when its last 10 characters are `!important`, whatever their case, cut them off and trim the end;
- otherwise keep the value.

Do not add a length check before this step. A value longer than 4,000 characters only because of the spaces before `!important` is accepted today and must stay accepted. A value that is still too long is refused by `safeValue`, as now, with the same `style: <property>` entry in the removed list.

### `src/core/comments/inlineThread.ts`

In `parseThreadBody`, the trailing spaces and tabs of a line, and the trailing line breaks of a message, are removed by walking back from the end of the string.

Do not use `trimEnd()` here: it also removes other white space (a non-breaking space, for example), which today stays in the message.

### `src/core/comments/inFileThreads.ts`

- `findThreadComments` keeps the last `-->` position it found and searches again only when the next opening's body starts after it. The list returned is the same, overlapping entries included.
- `readThreadBlock` removes trailing spaces and tabs with the same function as `inlineThread.ts` (one shared function, not two copies).
- `readThreadBlock` remembers the next `</comment>` line, or that there is none, and searches again only once it has passed that line. The `</target>` search in the same loop has the same flaw, although the report does not name it, and gets the same treatment.
- The loop still goes on after the block is found invalid. The messages after the broken place are returned today and shown in the Orphaned comments box, so an early exit would be visible.

The report's first payload for `readThreadBlock` (the block split again for each message) no longer applies: the block is now split once.

### Requirements

The behaviour is unchanged, and the bound on time becomes a stated, tested behaviour. Each requirement gets a boundary case that says a hostile input is read in linear time with the same result:

| Requirement | Addition |
| --- | --- |
| `SwRS-MDOKFSTUDIO-DIAG-024` | A new boundary scenario: a style value with a very long run of spaces |
| `SwRS-MDOKFSTUDIO-REVIEW-029` | Rows in S4: a very long run of spaces, then of blank lines, followed by text |
| `SwRS-MDOKFSTUDIO-REVIEW-045` | Rows in S3: many openings with one `-->`; many comment elements, or target elements, with no closing line; a line with a very long run of spaces |

Keep the `@implements_req` markers, add `@tests_req` to each new test, run `just requirements-update`, and add a dated entry to `requirements/tiers/log.md`.

### Changelog

One line under `## Unreleased` in `CHANGELOG.md`, for example: "fix: a document with a crafted comment thread or SVG style can no longer freeze the Studio; every document reads as before", with the references the pull request guideline asks for.

No change to the settings, the interface, the CFM specification or the writing skill: no rendered syntax changes.

## Out of scope

- **Dropping overlapping thread comments**, the second half of the fix the report suggests for `4769e3b7`. With `<!--COMMENT:a:thread` and `<!--COMMENT:b:thread` before a single `-->`, both are listed today. Depending on the document, the second can appear as an orphaned thread, count as a use of an ID, or change where a moved comment gets its ID. Dropping it could change what the user sees, so the owner's rule leaves it out.
- **What still costs more on overlapping comments**, as a result: `readThreads` reads up to 1,000 overlapping blocks, each as long as the rest of the file, and `outsideThreadBlocks` (`src/core/mapping/blankRuns.ts`), `markerLines` (`src/core/comments/inFileCatalogue.ts`) and `movedId` (`src/core/comments/inFileMove.ts`) go over the same text once per overlapping comment. This was found by reading the code and not measured. In `outsideThreadBlocks` the line numbers are also wrong for such a file, and correcting them could change which blank lines show.
- The findings in `src/core/render` (`cyber-medium-2`) and in the page (`cyber-low-redos-in-src-page`).

The pull request description reports the first two points, so that `4769e3b7` is not read as closed in full.

## Evidence

Tests import the shipped functions from `src/` at the head under test, never a copy of an expression or a function.

| Test file | What it proves |
| --- | --- |
| `test/security/svgSanitizer.test.ts` | `!important` is removed in any case, with no space, spaces, tabs or line breaks before it; `! important` is kept as today; a value over 4,000 characters only through spaces before `!important` is accepted; the hostile value is refused with its `style: fill` entry, in time |
| `test/core/comments/inlineThread.test.ts` | Trailing spaces and tabs go and a trailing non-breaking space stays; blank lines inside a message stay; the two hostile bodies are read in time with the right text |
| `test/core/comments/inFileThreads.test.ts` | Overlapping comments give the same list as today; messages after a broken element are still returned; a missing `</comment>` and a missing `</target>` give the same invalid thread; each hostile input is read in time |

- Expected values for malformed input are taken from the code before the change, so the tests of unchanged results pass on both the base and the head.
- Each time test measures the elapsed time and fails above a fixed limit. A test timeout alone may not catch code that blocks. The input is large enough for the base code to take at least five times the limit, and the pull request shows each of these tests failing on the base.
- A one-off comparison of the old and new forms on random strings shows no difference; its result goes in the pull request and the script is not committed. A first run while writing this specification compared the `!important`, trailing space, trailing line break and `-->` forms on 300,000 random strings each and found none. It did not cover the closing tag search of `readThreadBlock`.
- The existing tests of threads, SVG and comment markers pass unmodified.
- `just preflight` passes, then CI on the pull request.

## Questions for the Chief of Staff

1. Two more places in `inlineThread.ts` use the same trailing space expression and are not in the report: `threadMessageLines` (a reply, at most 10,000 characters) and `threadReplyEdit` (the last line of a thread in the source, no limit). Should this change replace them too? Recommended: yes, since the shared function gives the same output. Until answered, they are not part of this specification.
2. Should the overlapping comments left out above get their own change request, where the owner decides what such a malformed document shows? Recommended: yes, at low priority.
