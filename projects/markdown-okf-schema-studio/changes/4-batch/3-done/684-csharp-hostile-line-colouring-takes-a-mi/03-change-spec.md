# Colour every C# line in a fraction of a second

## Goal

A document that holds one short C# line of a certain shape blocks the preview for about a minute. `f(` followed by `var .` repeated does it at 140 characters.

After this change, such a line is coloured in a fraction of a second, up to the 3,000 characters a coloured line may have. Ordinary C# keeps exactly the colours it has today.

## Cause

The code was read at `ab2b3c5a`, with `@shikijs/langs` 4.6.1.

The slow rule of the C# grammar is `local-function-declaration`: one search with its `begin` pattern takes nearly all the time of the line (422 ms of 450 ms at 102 characters). The part of the pattern that reads a type name is:

```text
(?<name_and_type_args>\g<identifier>\s*(?<type_args>\s*<(?:[^<>]|\g<type_args>)+>\s*)?)(?:\s*\.\s*\g<name_and_type_args>)*
```

The space between `var` and `.` can be read by the `\s*` after the identifier or by the `\s*` before the dot. When the line does not match in the end, the engine tries both for every name, so the time doubles with each `var .`.

The same type pattern, with small variations, is in 26 patterns of the grammar. Other parts of it have the same fault:

| Part of a type | Where a space has several places | Line that shows it |
| --- | --- | --- |
| Name and type arguments | before `<`, after `>`, before `.` | `f(var .var .`, `(.end .end ` |
| Array brackets | after `]`, before and after `?`, before `[` | `class A : B { public [] [] ` (1.5 to 3 s at 60 characters) |
| Commas in brackets | before and after each `,` | `f(int[, , , ` (13.6 s at 60 characters) |
| Pointer stars | before and after each `*` | none found slow; same form |
| Tuple | before a nested `(` | none found slow; same form |

So fixing only `local-function-declaration` would leave other short lines as slow. Upgrading does not help: the grammar of `@shikijs/langs` 4.8.2, the newest version, has the same growth on `f(var .` (111 ms at 90 characters, 454 ms at 100).

## What changes

### 1. The type pattern of the C# grammar

The rule can be fixed cleanly. This was tried in memory, with no file changed: see "What the trial showed".

- A new module, `src/core/render/csharpGrammar.ts`, takes the grammar of `@shikijs/langs/csharp` and returns a copy in which the type pattern is rewritten, in every pattern that holds it. The package in `node_modules` is not modified, and the imported object is not mutated.
- `src/core/render/highlight.ts` puts this copy in `LANGUAGES` in place of `csharp`. Its name, aliases (`cs`, `c#`) and scope name do not change, so a C# fence written inside a Markdown block uses it too.
- In the rewritten pattern, each space has one place where it can be read. It accepts the same text as before. The forms tried:

| Today | Rewritten |
| --- | --- |
| `\g<identifier>\s*(?<type_args>\s*<(?:[^<>]\|\g<type_args>)+>\s*)?` | `\g<identifier>(?:\s*(?<type_args><(?:[^<>]\|\g<type_args>)+>))?` (one pattern has `*` in place of `+`: same change) |
| `\|(?<tuple>\s*\((?:[^()]\|\g<tuple>)+\))` | `\|\s*(?<tuple>\((?:[^()]\|\g<tuple>)+\))` (same remark) |
| `(?:\s*\*\s*)*` | `(?:\s*\*)*` |
| `(?:\s*\?\s*)?` before the brackets | `(?:\s*\?)?` |
| `\s*\[(?:\s*,\s*)*]\s*\??\s*` | `\s*\[(?:(?:\s*,)+\s*)?](?:\s*\?)?` |

The coder may choose another form that passes the evidence. Three traps were met in the trial:

- The rewritten type no longer takes the spaces that follow it. Most rules read them next with `\s+` or `\s*`. `tuple-element` and `as-expression` do not, and must still take them where they did: after a name or type arguments, not directly after a tuple. In `as-expression`, not after `]` or `?` either.
- `[ ]`, with only a space inside, is not accepted by the bracket form in the table's last row today, and must stay so.
- The numbers of the capture groups must not change: the grammar gives its colours by number.

A rewrite that finds nothing to replace must not pass in silence. A unit test on the installed package fails when an old form is left in the grammar, or when the number of patterns rewritten is not the expected one. An upgrade of Shiki that changes the grammar is then seen.

### 2. The fallback, only if the rewrite fails

The owner's decision, if the rule cannot be fixed cleanly: lines that have the hostile shape stay plain text, and the other lines keep their colours.

The trial says it is not needed. It is used only if the rewrite cannot meet C1 to C4, and the pull request then says why, defines the shape by the text of the line, and gives the ordinary lines it was checked against. `GFM-007`, `CHANGELOG.md` and the writing skill then state it as a limit.

### 3. Texts

- `src/core/render/highlight.ts`: the comment of `MAX_COLOURED_LINE_LENGTH` loses "C# apart" and its "Known limit" on C#. The lengths do not change.
- `requirements/tiers/swrs/gfm/SwRS-MDOKFSTUDIO-GFM-007.md`: the C# Known issue is removed. A new scenario, S13, says that a short C# line of the shapes above is coloured like any other line, without holding up the preview. The verification notes name the new tests. The markers `@implements_req` and `@tests_req` are set in the new module and tests.
- `requirements/tiers/log.md`: a dated entry. `just requirements-update` is run.
- `CHANGELOG.md`: a `fix:` line under `## Unreleased`, with the time before and after.
- The writing skill does not change: no syntax or limit changes for the writer (except with the fallback).

## What the trial showed

Measured on Windows with Node.js 24.22.2, one theme, times in milliseconds. "Before" at 140 comes from the CR-678 verification.

| Line | Before, 100 characters | Before, 140 | After, 140 | After, 3,000 |
| --- | --- | --- | --- | --- |
| `f(` then `var .` | 450 to 1,776 | 47,745 to 60,330 | 0 | 16 |
| `(` then `.end ` | 133 to 220 | 53,295 | 0 | 26 |
| `class A : B { public ` then `[] ` | not run (3,056 at 60) | not run | 0 | 8 |
| `f(int[` then `, ` | not run (13,566 at 60) | not run | 0 | 1 |

- The slowest line found after the rewrite takes about 0.3 s at 3,000 characters (`class A : B { public ` then `var .`), out of about 1,100 combinations of a start and a repeated piece. This sweep ran on the version just before the last two corrections.
- Colours in both themes were compared on 856,551 random C# lines of at most 50 characters: one differed, a nonsense line with `as` followed by `[]` and a tuple. That is the `]` case of the `as-expression` trap; its correction was not run.

## Constraints

- No clock decides the colours, and no time limit cuts a line: `tokenizeTimeLimit` stays 0. Colours never depend on the load of the machine.
- The coloured length of C# stays 3,000.
- No dependency is added or upgraded.
- The grammars of the other languages do not change.

## Out of scope

- Slow lines in other languages (Markdown, C++, HTML), which their lengths bound.
- Reporting the fault to the authors of the grammar.

## Evidence

- **C1**: A test colours the 140-character line `f(var .var .…` through `highlightCodeBlocks`, and the three other lines of the trial table at a length where the old grammar takes far longer than the test's limit. Each comes back within the limit, with colours. The test fails on the code before this change. The limit leaves a wide margin for a loaded machine, and the pull request gives the margin.
- **C2**: The pull request gives the time of the four lines before and after, at 100, 140 (before: stopped after two minutes) and 3,000 characters (after only), and the slowest line found by a sweep of repeated pieces at 3,000 characters on the final code. None takes over 3 s, the figure already accepted for the other languages.
- **C3**: A test compares the colours given by the original grammar and by the rewritten one, in both themes, on a sample of ordinary C#: generics, nested generics, tuples and tuple elements with names, arrays (`int[,]`, `int[][]`, `int [ ]`), nullable types, pointers, `global::`, `as` and `is`, casts, `foreach`, LINQ, local functions, operators, indexers, events, delegates and attributes. The markup is identical.
- **C4**: The same comparison on at least 500,000 random short C# lines, run once on the final code and reported in the pull request, shows no difference. A smaller run with a fixed seed is a unit test.
- **C5**: A test reads the grammar of the installed package and fails when an ambiguous form is left after the rewrite, or when the number of patterns rewritten changes. Shown failing with one replacement removed.
- **C6**: A test shows that the hostile line in a C# fence inside a `markdown` block is coloured within the same limit.
- **C7**: The existing tests of `test/core/render/highlight.test.ts` pass unchanged, S10 (the clock) and S11 (the length) included.
- **C8**: No text still says that C# is unbounded: the comment of `highlight.ts` and `GFM-007` are read at the head. `just requirements-lint` passes.
- **C9**: `just check` passes once on the rebased head, and the pull request CI is green at the same commit.

## Questions for the Chief of Staff

None.
