## Summary

A document that holds one short C# line of a certain shape blocked the preview for a minute or more: `f(` followed by `var .` repeated did it at 140 characters. The time doubled with each repeated piece, so the 3,000 characters a coloured line may have did not bound it. A line with several long runs of spaces inside a class did the same. Such lines are now coloured in a fraction of a second, and C# keeps the colours it had.

## Deliverables

The fault is in the C# grammar of Shiki: a space around a part of a type can be read in two places, and on a line that does not match the engine tries both for every space. The extension now uses a copy of that grammar with those patterns rewritten; the installed package is not modified.

```mermaid
flowchart LR
  pkg["@shikijs/langs/csharp"] --> copy["csharpGrammar.ts: rewritten copy"]
  copy --> hl["highlight.ts: LANGUAGES"]
```

```text
before  \g<identifier>\s*(?<type_args>\s*<...>\s*)?     the space before < has two readers
after   \g<identifier>(?:\s*(?<type_args><...>))?      it has one
```

Times of one line, in milliseconds unless said otherwise (Windows 11, one process per measure):

| Line | Before, 100 characters | Before, 140 | After, 100 | After, 140 | After, 3,000 |
| --- | --- | --- | --- | --- | --- |
| `f(` then `var .` | 1.7 s | over 120 s | 3 | 4 | 63 |
| `(` then `.end ` | 1.7 s | over 120 s | 3 | 3 | 76 |
| `class A : B { public ` then `[] ` | over 120 s | over 120 s | 19 | 21 | 35 |
| `f(int[` then `, ` | over 120 s | over 120 s | 3 | 5 | 11 |

Sweeps of repeated pieces and of several long runs of spaces or tabs at 3,000 characters found no line that takes 2 s or more on its own. With 14 sweep processes at once on a loaded machine, some lines took several seconds.

## Changes

- `src/core/render/csharpGrammar.ts` (new): copies the grammar and rewrites every faulty pattern. Capture group numbers are unchanged, since the grammar gives its colours by number.
- Besides the type pattern, the same fault is fixed in the type arguments of a member access (`a.b<` then ` <a>`) and in the tuple of a deconstruction (`x = (` then ` (a)`), and each long run of spaces, whose time inside a class grew with the cube of its length, is read in one place, several runs split by words included.
- No atomic group `(?>`: the engine writes it with a backreference, and the scanner of Shiki 4.6.1 misreads one of two digits and then skips the pattern without a word.
- `src/core/render/highlight.ts`: takes the copy; the coloured length is unchanged.
- `test/core/render/csharpGrammar.test.ts` (new). One test fails when an upgrade of Shiki leaves an ambiguous form, or a replacement is no longer found where it was.

## Impacts

No visual change: tokens and both theme colours were compared with the published grammar on 1,000,000 random short lines, 220,000 class member lines and 120,000 lines with long runs of spaces, with no difference. The preview no longer stalls on the lines above.

## Blast radius

Grade: **1**. Only the colouring of C# changes, including C# fences inside Markdown blocks; a plain `git revert` restores the previous behaviour.

## Autonomous decisions

- Two further faulty patterns and the run of spaces inside a class were fixed too, because without them short or 3,000-character lines still took more than 3 seconds.
- Where the published grammar read the spaces after a type as part of the type, the rewrite still does: the colours depend on it.

## Known gaps

- The comparison of colours is on a sample and on random lines, not a proof that the patterns are equivalent.
- The slowest line is the slowest found by sweeps, not a proven bound.
- Slow lines in other languages are unchanged; their coloured lengths bound them.

## Test plan

- [ ] New or changed tests (they fail on the previous code)
- [ ] Requirements: SwRS updated, markers in code and tests, `just requirements-update`
- [ ] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`
- [ ] Local gates
- [ ] Review
- [ ] CI green

## Internal references

CR-684 "Colour every C# line in a fraction of a second", batch-16.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
