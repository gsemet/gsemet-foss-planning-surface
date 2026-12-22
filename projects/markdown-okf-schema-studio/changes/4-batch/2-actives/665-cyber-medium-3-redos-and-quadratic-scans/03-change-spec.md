# Read hostile comment threads and SVG styles without freezing

## Goal

A Markdown document written to be hostile can freeze Markdown OKF Studio while it reads review threads or an SVG picture. After this change the Studio no longer repeats that work, and every document, hostile or not, gives exactly the result it gives today.

The owner's decisions (2026-12-22):

- "`cyber-medium-2` et `cyber-medium-3` => oui si pas d'impact utilisateur on fait": no change the user can see.
- On overlapping comments: remove in this change all the repeated work that can go with identical output, in the callers too. The pull request measures the real end-to-end time before and after, and claims only that.

The change runs in batch-16. It covers the four findings of the security report (`intake/cyber-analysis-report.md`, 2026-12-07) that sit in `src/core/comments` and `src/core/security`.

| Finding | Weakness | Place | What is slow |
| --- | --- | --- | --- |
| `1ef4152e` | CWE-1333 | `src/core/security/svgSanitizer.ts`, `styleDeclarations` | The regular expression that removes `!important` |
| `500a08b6` | CWE-1333 | `src/core/comments/inlineThread.ts`, `parseThreadBody` | The regular expressions that remove trailing spaces and line breaks |
| `4769e3b7` | CWE-407 | `src/core/comments/inFileThreads.ts`, `findThreadComments` | The search for `-->`, restarted for each opening, then the same text read again by the callers for each overlapping comment |
| `186a2498` | CWE-1333, CWE-407 | `src/core/comments/inFileThreads.ts`, `readThreadBlock` | The trailing space expression, and the search for a missing closing tag |

The request (`intake/request.md`) also names charts. No chart work is left here: the report files its chart findings under other IDs, which belong to `cyber-medium-2` (`1b462282`) or were fixed by CR-577.

**Overlapping comments** are several openings such as `<!--COMMENT:a:thread` before one `-->`. Each opening gives an entry that runs to the same `-->`, so each entry holds all the later ones.

### Cost today

Measured on 2026-12-22 on the owner's Windows machine, Node v24.22.2, code of `main` at `b25bc32e`.

The expressions, copied and run alone:

| Pattern | Input | Time |
| --- | --- | --- |
| `/\s*!important$/iu` | 200,000 spaces between two letters | 23.7 s |
| `/[ \t]+$/u` | 200,000 spaces between two letters | 45.5 s |
| `/\n+$/u` | 200,000 line breaks between two letters | 26.0 s |
| `indexOf("-->")` for each opening | 40,000 openings, 840 kB, one `-->` at the end | 6.2 s |

The SVG source limit is 400,000 characters, so the first case can be twice as long as the one measured.

The real functions, bundled from `src/`, on 3,000 overlapping openings with one `-->`. "Prototype" is a throwaway version of the design below, in which the output was compared with today's (see "Evidence"):

| Repeated unit | Size | `readThreadSource` today | Prototype | `blankRunsMarker` today | Prototype |
| --- | --- | --- | --- | --- | --- |
| The opening alone | 63 kB | 0.37 s | 0.12 s | 0.19 s | under 0.01 s |
| The opening, then `<target>` | 90 kB | 6.0 s | 0.13 s | 0.28 s | under 0.01 s |
| The opening, then a `<comment …>` line | 228 kB | 10.8 s | 0.40 s | 0.42 s | under 0.01 s |

These are single runs of two functions, not a render in the editor. They show the order of size only; the pull request takes its own figures.

## Rule for the whole change

The output of each function stays identical, for valid and malformed input. A part of a fix that would change what is shown is left out and reported with its reason. The fix adds no limit, message, setting or dependency, and does not make normal documents slower.

## What changes

### One shared function for trailing spaces and tabs

One function removes the trailing spaces and tabs of a string by walking back from its end. It replaces `/[ \t]+$/u` in all six places of `src/core/comments`:

| File | Functions |
| --- | --- |
| `inlineThread.ts` | `parseThreadBody`, `threadMessageLines`, `threadReplyEdit` |
| `inFileThreads.ts` | `readThreadBlock` |
| `inFileFormat.ts` | `draftEnd` |
| `inFileCatalogue.ts` | `tablePipes` |

Do not use `trimEnd()`: it also removes other white space (a non-breaking space, for example), which stays today.

In `parseThreadBody`, the trailing line breaks (`\n` only) of a message are removed the same way, by walking back.

### `src/core/security/svgSanitizer.ts`

`styleDeclarations` removes a final `!important` without the backtracking expression:

- take the trimmed value;
- when its last 10 characters are `!important`, whatever their case, cut them off and trim the end;
- otherwise keep the value.

Do not add a length check before this step. A value longer than 4,000 characters only because of the spaces before `!important` is accepted today and must stay accepted. A value that is still too long is refused by `safeValue`, as now, with the same `style: <property>` entry in the removed list.

### `src/core/comments/inFileThreads.ts`

- `findThreadComments` keeps the last `-->` position it found and searches again only when the next opening's body starts after it. The list returned is the same, overlapping entries included.
- `readThreads` splits and strips the text once for all the blocks that end at the same `-->`, and reads each `<comment>` and `<target>` element of that text once. These blocks share all their lines except their own header line. What follows a given line does not depend on where the block started, so its reading can be kept and reused.
- The next `</comment>` and `</target>` lines are known for each line, or known to be missing, and are not searched again. The report names only the first; the second has the same flaw.
- The text of a message or a code target that is over the 10,000 character limit is not built only to be refused. The limit applies to the text after `&lt;`, `&gt;` and `&amp;` are read back, as today.

What must stay as it is:

- The messages after a broken place are returned and shown in the Orphaned comments box, so an early exit would be visible.
- The messages kept are the first 200 that are not too long. The thread is invalid when one is too long, when there are more than 200, when a non-blank line cannot be read, when there is more than one target or an unreadable one, or when a message stands before a target.
- The target returned is the one read last, and none when that one is unreadable.
- At most 1,000 blocks are read.
- Two threads never share one message object.

The report's first payload for `readThreadBlock` (the block split again for each message) no longer applies: the block is now split once.

### The callers of the comment list

| Place | Repeated work to remove | How the output stays the same |
| --- | --- | --- |
| `src/core/mapping/blankRuns.ts`, `outsideThreadBlocks` (each render, for the blank lines) | It counts the line breaks again, and tests every blank run against every block | Keep the line numbers it gives today, which are wrong for overlapping blocks: they decide which blank lines show. Count the breaks once, then look up only the last block that starts before the run |
| `src/core/comments/inFileSource.ts`, `walk` | For each probed comment, when a block names a target, it reads the text ahead again, comments included, only to count pictures | The comment positions of that second read are never used: skip them, keep the picture count |
| `src/core/comments/inFileCatalogue.ts`, `markerLines` | It goes over every line of every comment, then every comment for each line | A comment held by an earlier one adds nothing: use the outermost comments only |
| `src/core/comments/inFilePlacement.ts` and `inFileRepair.ts`, the `blockLines` sets | The lines of each block are added again for each overlapping block | The set of lines is the same with each range added once |
| `src/core/comments/threadOnlyChange.ts`, `neighboursStaySeparate` | The same, for the `hidden` set | The same |
| `src/core/comments/inFileMove.ts`, `movedId`, and `inFileSource.ts`, `parseThreadSource` (search for `<target`) | Each body is searched, and an outer body holds the inner ones | The outermost bodies give the same answer |
| `src/core/edits/findReplace.ts`, `hiddenSpans` | Each match is tested against every comment | The code span filter runs on each comment first, as today: an outer comment can be dropped there while an inner one stays. Only then may a span held by another be dropped |

If the coder finds one of these that cannot be done with identical output, it is left as it is and the pull request says which and why.

### Requirements

The behaviour is unchanged, and the bound on time becomes a stated, tested behaviour. Each requirement gets a boundary case that says a hostile input is read in bounded time with the same result:

| Requirement | Addition |
| --- | --- |
| `SwRS-MDOKFSTUDIO-DIAG-024` | A new boundary scenario: a style value with a very long run of spaces |
| `SwRS-MDOKFSTUDIO-REVIEW-029` | Rows in S4: a very long run of spaces, then of blank lines, followed by text |
| `SwRS-MDOKFSTUDIO-REVIEW-031` | Rows in S4: a reply line, and a last line of the thread, with a very long run of spaces |
| `SwRS-MDOKFSTUDIO-REVIEW-045` | Rows in S3: many openings with one `-->`; many comment elements, or target elements, with no closing line; a line with a very long run of spaces. A row in S6: a message typed in the editor with such a line |
| `SwRS-MDOKFSTUDIO-EDIT-049` | A new boundary scenario: blank lines in and around many overlapping thread blocks |

Keep the `@implements_req` markers, moving them with the code, add `@tests_req` to each new test, run `just requirements-update`, and add a dated entry to `requirements/tiers/log.md`.

### Changelog

One line under `## Unreleased` in `CHANGELOG.md`, for example: "fix: a document with a crafted comment thread or SVG style no longer freezes the Studio; every document reads as before", with the references the pull request guideline asks for. It claims no more than the measured times support.

No change to the settings, the interface, the CFM specification or the writing skill: no rendered syntax changes.

## Out of scope

- **What would change the output on overlapping comments**: dropping them from the list, as the report suggests for `4769e3b7`, and correcting their line numbers in `outsideThreadBlocks`. Both could change the threads or the blank lines the user sees. They are the P3 backlog item `overlapping-thread-comments-repeated-work`.
- **The size of the result itself**: up to 1,000 overlapping threads can each list up to 200 messages, and that list is still copied and sent to the page.
- **Work repeated for each ordinary thread**, with no overlap: `textBetween` in `inFileSource.ts` scans the whole source again for each anchored thread without a target. No finding names it. It was seen while reading the code and not measured.
- The findings in `src/core/render` (`cyber-medium-2`) and in the page (`cyber-low-redos-in-src-page`).

The pull request description says that `4769e3b7` is not fully closed, and gives the first two points as the reason.

## Evidence

Tests import the shipped functions from `src/` at the head under test. The only copies are today's expressions and loops, kept in the tests as the reference to compare with. This is the method of `cyber-medium-2`, and the one `test/core/render/htmlTagLines.test.ts` already uses.

| Test file | What it proves |
| --- | --- |
| `test/security/svgSanitizer.test.ts` | `!important` is removed in any case, with no space, spaces, tabs or line breaks before it; `! important` is kept as today; a value over 4,000 characters only through spaces before `!important` is accepted; the hostile value is refused with its `style: fill` entry, in time |
| `test/core/comments/inlineThread.test.ts` | Trailing spaces and tabs go and a trailing non-breaking space stays; blank lines inside a message stay; the hostile bodies, reply and last line are read in time with the right text |
| `test/core/comments/inFileThreads.test.ts` | Overlapping comments give the same list and threads as today; messages after a broken element are still returned; a missing `</comment>` and a missing `</target>` give the same invalid thread; each hostile input is read in time |
| `test/core/mapping/blankRuns.test.ts` | The same blank lines show around overlapping blocks as today; the hostile input is read in time |
| The existing test files of the other callers and of `draftEnd` and `tablePipes` | One case each with overlapping comments or a long run of spaces, with the result of today |

**Seeded comparison, committed.** One seeded pseudo-random comparison for each rewritten scan:

- `!important`, trailing spaces and tabs, trailing line breaks, and the `-->` search;
- the block reading, with the `</comment>` and `</target>` searches: `readThreads` against today's loop;
- `outsideThreadBlocks` against today's.

The inputs are built from pieces of the syntax (openings, markers, `-->`, elements, all three line endings, blank lines), so that many hold overlapping blocks. Each comparison asserts that a good share of its inputs reach the case it tests, valid threads included, and stays within a few seconds.

**Time.** Each hostile test measures the elapsed time inside the test and fails above a fixed limit, as `test/core/render/disallowedHtml.test.ts` does at lines 321 to 326. The `timeout` option of `node:test` is not a proof: on Node v24.22.2 it does not fail a test whose code blocks (checked: 2,000 ms of blocking work passes under a limit of 500 ms). The input is large enough for the base code to take at least five times the limit. The pull request shows each of these tests failing on the base and passing on the head.

**End-to-end time, in the pull request.** The time from a hostile document to its rendered preview, threads and blank lines included, on the base and on the head, on the same machine with the same documents: the three overlapping shapes of "Cost today", and one document for each other finding. An ordinary document with threads is measured too, to show it is not slower. The pull request claims these figures and nothing more.

**Already checked for this specification, with a throwaway prototype.** On 1.39 million random documents, the lists of `findThreadComments`, `readThreads`, `shownBlankLines` and `markerLines` were identical to today's; 633,000 of them held a thread block and 73,000 a valid one. `readThreadSource` was compared on one document in twenty, also identical. An earlier run on 300,000 random strings for each expression found no difference either. The other callers in the table were not prototyped: their reasons come from reading the code.

The existing tests of threads, blank lines, find and replace, SVG and comment markers pass unmodified. `just preflight` passes, then CI on the pull request.
