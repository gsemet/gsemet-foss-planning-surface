## Summary

A document that holds one short C# line of a certain shape blocked the preview for a minute or more: `f(` followed by `var .` repeated did it at 140 characters, `((` followed by `((a<(a)>v)x){} ` at 240, a binary literal such as `0b1_1_…z` at 68. The time doubled with each repeated piece, so the 3,000 characters a coloured line may have did not bound it. A line with several long runs of spaces inside a class did the same. A 3,000-character line with a very long name in a non-Latin script can still take several seconds, as it did before (see Known gaps). C# keeps the colours it had, and no line is left plain.

## Deliverables

The faults are in the C# grammar of Shiki (4.8.1) and in how the engine writes it: some text can be read in two ways, and on a line that does not match the engine tries both, every time. The extension now uses a copy of the grammar with those patterns rewritten; the installed package is not modified.

```mermaid
flowchart LR
  pkg["@shikijs/langs/csharp"] --> copy["csharpGrammar.ts: rewritten copy"]
  copy --> hl["highlight.ts: LANGUAGES"]
```

```text
space around a type part   before  \g<identifier>\s*(?<type_args>\s*<...>\s*)?     the space before < has two readers
                           after   \g<identifier>(?:\s*(?<type_args><...>))?      it has one
nested tuple, 5th level    before  \((?:[^()]|(?:))+\)      an empty branch: a bracket is read two ways
                           after   \([^()]*\)               one way
digit separator            before  [01_](?:[01_]|(_))*     `_` is in both branches
                           after   [01_](?:[01_]|((?!)))*  in one
```

Times of one line (Windows 11, one process per measure):

| Line | Before | After, same length | After, 3,000 characters |
| --- | --- | --- | --- |
| `f(` then `var .` | 1.2 s at 100 characters, 115 s at 140 | 2 ms | 28 ms |
| `(` then `.end ` | 1.2 s at 100, 114 s at 140 | 3 ms | 42 ms |
| `class A : B { public ` then `[] ` | over 120 s at 100 | 11 ms | 20 ms |
| `f(int[` then `, ` | over 120 s at 100 | 3 ms | 7 ms |
| `((` then `((a<(a)>v)x){} ` | 95 s at 240 | 5 ms at 420 | 10 ms |
| `x = 0b` then `1_` 30 times, then `z;` (68 characters) | 163 s at 68 | | |

"Before" is the published grammar of Shiki 4.8.1. The binary literal takes 6 ms in its unit test.

Sweeps of 182,200 generated lines of 3,000 characters, 2 processes at once, found none over 1.5 s; 59,100 of them are in a block that starts with U+200B.

## Changes

- `src/core/render/csharpGrammar.ts` (new): copies the grammar and rewrites 37 patterns. Capture group numbers are unchanged, since the grammar gives its colours by number.
  - A space around a part of a type, in the type arguments of a member access (`a.b<` then ` <a>`) and in the tuple of a deconstruction (`x = (` then ` (a)`) is read in one place; so is each long run of spaces, whose time inside a class grew with the cube of its length.
  - The groups that call themselves are written out to the 5 levels the engine uses, without its empty last branch.
  - The `_` of a binary literal is in one branch.
  - Shiki 4.8 adds rules for a block that starts with U+200B. Their 5 patterns with type arguments are written out the same way, and two of them read each space in one place: a long name then a long run of spaces took 22 s at 3,000 characters, now 0.3 s.
- `src/core/render/highlight.ts`: takes the copy; the coloured length is unchanged.
- `test/core/render/csharpGrammar.test.ts` (new). It fails when an upgrade of Shiki leaves an ambiguous form, a replacement is no longer found where it was, or the engine writes a bracket with an empty branch.

## Impacts

No visual change: tokens and both theme colours were compared with the published grammar of Shiki 4.8.1 on 360,000 lines of nested brackets and binary literals, 800,000 random short lines, 100,000 class member lines and 120,000 lines with long runs of spaces, and on 450,000 such lines in a block that starts with U+200B, with no difference. The preview no longer stalls on the lines above.

An analysis of every regular expression the engine builds from the grammar (615 patterns and their lookarounds) finds no loop that reads one word two ways, which is what makes a time double; the published grammar has 32 patterns with one.

## Blast radius

Grade: **1**. Only the colouring of C# changes, including C# fences inside Markdown blocks; a plain `git revert` restores the previous behaviour.

## Autonomous decisions

- The patterns are rewritten rather than leaving hostile lines plain (the fallback that had been planned): the causes have general forms that keep the colours.
- Faults beyond the four trial lines were fixed too (nested tuples and type arguments, binary literals, runs of spaces), because without them short or 3,000-character lines still took seconds or minutes.
- Where the published grammar read the spaces after a type as part of the type, the rewrite still does: the colours depend on it.

## Known gaps

- The time of a line still grows faster than its length: 11 patterns (four declarations and seven `#:` directives) keep a polynomial ambiguity of degree two. The slowest line is the slowest found by sweeps, not a proven bound.
- The analysis reads lookarounds apart from their pattern and uses ASCII and a few other characters. It reads a pattern from one start, so it does not see the cost of trying each start of a line; only the sweeps do.
- The comparison of colours is on a sample and on random lines, not a proof that the patterns are equivalent.
- Slow lines in other languages are unchanged; their coloured lengths bound them.
- A line of 3,000 characters such as `struct S { catch (` followed by a repeated Cyrillic letter takes 4.1 to 7.2 s alone on a loaded machine; the published grammar takes the same time.
- **UNVERIFIED:** the `CHANGELOG.md` figure "under a second and a half" for the slowest line at 3,000 characters is false for such lines.

## Test plan

- [x] New or changed tests (they fail on the previous code)
- [x] Requirements: SwRS updated, markers in code and tests, `just requirements-update`
- [x] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`
- [x] Local gates at `f97fa21`: `just check` passed; the requirement ids check passed and the requirements log was already in form
- [x] Review: approved at `f97fa21`
- [ ] Verified: not verified at `f97fa21` (the time of long non-Latin names)
- [x] CI green at `f97fa21`

## Internal references

CR-684 "Colour every C# line in a fraction of a second", batch-16.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
