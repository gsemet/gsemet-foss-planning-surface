# Read wiki links and citations of a long line in linear time

Short name: `wiki-citation-scans`. Destination: running batch batch-16.

## Goal

One very long line of `[^` or of `[` no longer delays the preview by seconds. After `long-line-scans` (CR-693), two scans still hold such a line: the wiki links, in this repository, and the citations rule of the `markdown-it-myst` package. Their time becomes proportional to the text. Every document renders to the same HTML, byte for byte. Nothing else changes for the user.

This change starts after CR-693 is merged (`depends.json`).

## The scans today

Read at `main` `c1884361`, with `markdown-it-myst` 1.1.0.

1. **Wiki links**: `expandWikiLinks` in `src/core/render/mystInlineTransforms.ts`, the expression `/(?<!!)\[\[([^\]\n]+)\]\]/gu`. Each `[[` reads to the next `]` or to the end of the line.
2. **Citations, the address check**: `isUrlContext` in `node_modules/markdown-it-myst/dist/citations.js`. The rule calls it at every position where it is tried, before it looks at the character. Each call copies the text up to there and searches its last word with `/(\S+)$/`.
3. **Citations, the citation expression**: `regexes.citation` in the same file, run on each part of a `[...]` between two `;`. When a long key is followed later by a line break, each shorter length of the key is tried, and the rest is read again each time. This one was found by measure while writing this specification. It is in scope because `02-answers.md` includes any other part of the rule that reads the line again at each position.

### Measures

Whole render (`renderMyst`) of a 260-line document that holds the line, on 2026-12-25, Node 24.22.2, Windows, one run each. CR-693 is not merged, so its three expression replacements were applied in memory as a prototype. "Both" adds the prototype of this change. Times varied by up to a factor of three between runs, so the pull request measures again.

| Input | Today | After CR-693 | + wiki links only | + citations only | + both |
| --- | --- | --- | --- | --- | --- |
| `[^` repeated, 50 KB | 14.8 s | 5.0 s | 3.3 s | 0.4 s | 0.1 to 0.3 s |
| `[^` repeated, 100 KB | not run | 22.3 s | 15.0 s | 0.5 s | 0.3 to 0.5 s |
| `[` repeated, 50 KB | 16.3 s | 5.3 s | 7.2 s | 3.6 s | 0.1 to 0.3 s |
| `[` repeated, 100 KB | not run | 26.6 s | 17.9 s | 13.5 s | 0.2 to 0.4 s |

The wiki link scan costs nothing on `[^`: the differences in that column are noise.

Each scan alone, same conditions:

| Scan | Input | Today | Prototype |
| --- | --- | --- | --- |
| `expandWikiLinks` | `[`, 50 KB | 4.5 s | under 1 ms |
| `expandWikiLinks` | `[`, 100 KB | 10.8 s | under 1 ms |
| Parser with the citations rule | `[^`, 50 then 100 KB | 6.6 s, 17.9 s | 0.5 s, 1.2 s |
| Parser with the citations rule | `[`, 50 then 100 KB | 8.7 s, 11.7 s | 0.9 s, 0.5 s |
| Parser without the citations rule | `[^` or `[`, 50 then 100 KB | 0.1 to 0.3 s | the same |

The third scan, whole render on today's code: `[@`, a key of 50 KB, a line break, ` b]` takes 14.4 s, and 0.1 s with the whole citations patch (100 KB: 0.1 s). Scans 2 and 3 both hold that line, so correcting only one leaves it at seconds.

### What stays slow after this change

No scan still holds a line of `[^` or `[` at seconds. With both prototypes a line of 200 KB takes 0.7 to 0.9 s, and the time grows with the length. What is left is mostly the Markdown parser itself.

## What changes

The coder may write a replacement differently, provided the output stays the same and the evidence holds. If one of the scans cannot be made linear with the same output, it is left out and the pull request names it with its measure. The prototype shows no such case.

### Wiki links

Remove the final `\]\]` from the expression. After each match, test in code whether the text goes on with `]]`:

- it does: this is the match of today, and the search goes on after the `]]`;
- it does not: the search goes on from the end of what was read. Any other start inside that text stops at the same place and fails too.

The rest of `expandWikiLinks` stays: the blank target that is skipped, the alias, the heading, the text between links.

### Citations: one more patch in `scripts/myst-patches.mjs`

A new entry of `MYST_PATCHES` for `markdown-it-myst` 1.1.0, file `dist/citations.js`, built like `patchTightness`. No package version changes and nothing is written to `node_modules`. The patched rule:

1. **Looks at the character first.** The rule returns false for any character but `@` and `[`, whatever the address check says, so the check is needed for these two only.
2. **Reads each word once.** The start of the word of each position is computed once per inline state (`WeakMap`, as `patchTightness` does), and the facts about a word are computed once per word. The answer at a position then follows from the length `n` of the word read so far, in today's order:
   - `n` is 0: not an address;
   - the word starts with `<` and a `>` is before the position: not an address;
   - a whole `://` is before the position, or the word starts with `www.` and `n` is at least 4: an address;
   - the word starts with a domain (the expression of today), and the position is right at its end, or after the `/` that follows it: an address.
3. **Refuses a part with a line break before running the citation expression.** A line break (`\n`, `\r`, U+2028, U+2029) anywhere but in the first character of a part makes the expression fail today. The test for it reads the part once.

`parseLinkLabel` stays called exactly as today. It fills a cache of the parser that depends on the nesting depth, and skipping a call could change the output beyond 100 nested brackets.

The patch follows the rules of the existing ones:

- It applies only to the reviewed version and the reviewed content: the whole text of each replaced part is checked, and anything else fails with the "Review the MyST source patch" message. A source already patched is left as it is.
- Both parser paths get it with no other change: the esbuild plugin (`mystPatchPlugin`) and the Node load hook (`scripts/myst-patch-hooks.mjs`) already read every `dist/*.js` of this package.
- Its reason, and when to remove it, are in a comment of the file and in "Dependency overrides" of `CONTRIBUTING.md`, whose "four source patches" becomes five. It is removed when a reviewed `markdown-it-myst` release reads each word once and no longer reads the rest of a citation again.

### Checked on the prototype

Today's code against the prototype gave no difference:

- 400,000 random texts through `expandWikiLinks`, 38,278 of which gave a link;
- 200,000 random texts through the parser with the whole citations patch, 126,592 of which held a citation, one in fifty starting with 90 to 119 nested `[`;
- 300,000 random `[...]` texts for the line break test alone, 43,195 of which gave a citation, 7,862 of these with a line break;
- the 299 Markdown documents of `docs/`, `test/`, `tests/`, `skills/`, `README.md` and `CHANGELOG.md`, with the wiki link change and the first two points of the citations patch.

## Tests

1. **Cost: one test per scan, with no clock.** Each counts what is read at a size and at twice that size, and asserts that the count per character does not grow. Each fails on today's code, asserts the result, checks that something was counted, and restores what it replaced even when it fails. The models are the cost tests of `long-line-scans`; do not follow `test/core/render/linearScans.test.ts`, whose limits are in milliseconds.
   - *Wiki links*: one call of the expression hides the whole cost, so counting calls is not enough. For each `exec`, add up what the expression without its final `\]\]` reads from each start position.
   - *Address check*: add up the length of the text given to each `match`, `search`, `includes`, `indexOf`, `startsWith`, `test` and `exec`, less the same count for the parser without the citations rule.
   - *Citation expression*: one `match` hides the cost here too, so use the backtracking counter of `long-line-scans`. This count was not tried.

   Results of the first two, in characters read per character, at 200, 400 and 800 characters:

   | Scan | Today | Prototype |
   | --- | --- | --- |
   | Wiki links, `[` repeated | 101, 201, 401 | 1, 1, 1 |
   | Address check, `[^` repeated | 1,397, 2,790, 5,576 | 8, 8, 8 |
   | Address check, `[` repeated | 1,393, 2,786, 5,572 | 8, 8, 8 |

   The two tests of the citations rule run the patched package, as the bundle does.
2. **Same result**: seeded random comparisons in `test/core/render/scanEquivalence.test.ts`, each asserting that a good share of its inputs gives a link or a citation.
   - *Wiki links*: today's code is kept as the reference. Pieces include `[[`, `[`, `]`, `]]`, `!`, `|`, `#`, line breaks, U+2028, emoji and lone surrogates.
   - *Citations*: the unpatched package is the reference. Its `dist/citations.js` imports nothing, so the file read from `node_modules` can be loaded from a `data:` address, which the load hook does not patch (tried). Pieces include `@`, `[`, `]`, `;`, braces, addresses (`https://`, `www.`, `hackmd.com/`, `<https://…>`), e-mail-like words, `-@key`, every kind of space and line break, and more than 100 nested `[`.
3. **The patch itself**: `test/build/mystSourcePatches.test.ts` covers the new file as it does `directives.js`: patched in the esbuild bundle and by the load hook, nothing written on disk, and a refusal for another version or other content.
4. No existing assertion changes its intent.

## Requirements

Both requirements are `proposed`, so no owner approval is needed. Scenarios take the next free number at the time of the change, and each requirement gets a line in its verification notes.

- `SwRS-MDOKFSTUDIO-PREVIEW-004`: a boundary scenario. A very long line of `[` that closes no wiki link: the work to find the wiki links grows in proportion to the line, and the text stays as written.
- `SwRS-MDOKFSTUDIO-PREVIEW-011`: a boundary scenario for a very long line of `[^` or `[`, and for a long citation key followed by a line break. The work of the citations rule grows in proportion to the line, and the citations are those of the unpatched package. Its statement and title speak of directives only today: widen them to cover this. S2 and S3 already cover the packages on disk and an unknown version. Its known issue on the upstream package names the new patch too.

`expandWikiLinks` already has its `@implements_req` marker. The new patch function gets one for `PREVIEW-011`. The tests carry `@tests_req`. Run `just requirements-update` and add a dated entry to `requirements/tiers/log.md`.

## Commit, changelog, documentation

- Commit type `perf`, with no scope.
- One `perf:` line in `CHANGELOG.md` under `## Unreleased`, with the figures measured in the pull request, claiming no more than them, and the short name `wiki-citation-scans`.
- `CONTRIBUTING.md`, "Dependency overrides", as described above.
- No syntax, setting, command, message or style changes, so the writing skill, `docs/cfm/` and the user documentation stay as they are.

## Changes of the batch that touch the same files

Whichever merges later is rebased and keeps the intent of the others.

| Change | Shared files |
| --- | --- |
| CR-693 `long-line-scans` (merged first) | `mystInlineTransforms.ts` (`normalizeAnchors`), `scanEquivalence.test.ts`, `log.md`, `CHANGELOG.md` |
| CR-686 `linear-scans` | `mystInlineTransforms.ts` (`resolveAnchorIds`), `scanEquivalence.test.ts`, `log.md`, `CHANGELOG.md` |
| CR-687 `cache-cliff` | `log.md` and `CHANGELOG.md` only: it changes `incrementalRender.ts`, which this change does not touch |

## Out of scope

The pull request names these two smaller scans of `prepareDollarAmounts` (`mystInlineTransforms.ts`) as not done. The figures come from the specification of CR-693:

| Place | Input | Measured |
| --- | --- | --- |
| `closingFence` | a line of code spans in a text with a `$` | 0.4 s at 50 KB, 1.1 s at 100 KB |
| the search for `>` in `protectedRegionEnd` | `<a ` repeated in a text with a `$` | 18 ms at 50 KB, 0.2 s at 100 KB |

Any other scan found on the way is reported in the pull request, not fixed.

## Evidence

- **C1**: The cost test of the wiki links is red on the code before this change and green at the head. The output of both runs shows the counts at the two sizes.
- **C2**: The same for the address check of the citations rule, on the patched package.
- **C3**: The same for the citation expression, on the patched package.
- **C4**: No cost test reads a clock or sets a time limit, as reading their code shows.
- **C5**: The comparison tests are green, with the number of inputs and of inputs that gave a link or a citation. The reference of the citations test is the package file at the head under test, unpatched.
- **C6**: The Markdown documents of `docs/` and of the test fixtures, rendered with the base and with the head, give the same HTML byte for byte. The number of documents compared is given.
- **C7**: The patch is applied in the esbuild bundle and by the Node load hook, writes nothing to `node_modules`, and fails with the review message on another version and on other content.
- **C8**: The pull request gives the times before and after, on one machine, for lines of 50 and 100 KB of `[^` and of `[`, and for a 50 KB citation key followed by a line break. Each has the whole render and the scan alone. "Before" is `main` with CR-693 merged. No test depends on these figures.
- **C9**: The pull request says what stays slow on the lines of `[^` and `[` after this change, names the two scans of "Out of scope", and names any scan left out, with its measure.
- **C10**: `CONTRIBUTING.md` and the comment in `scripts/myst-patches.mjs` give the reason of the new patch and when to remove it. `package.json` and the lock file are unchanged.
- **C11**: The two requirements hold their new scenario, linked to its test, and `just requirements-lint` passes.
- **C12**: The changelog line gives only figures that the pull request shows.
- **C13**: `just check` passes on the rebased head before the push, and the CI of the pull request is green at the pushed head.

## Questions for the Chief of Staff

None.
