# CR-684 measures (round 4, Shiki and @shikijs/langs 4.8.1, Windows 11, 16 logical processors)

The machine also ran other sessions, up to 100 % load. No fallback to plain text is used: every line
up to the coloured length is coloured. Scripts are in `scratch/`, the round 4 logs in `scratch/r4/`.
"Published" is the C# grammar of @shikijs/langs 4.8.1, "rewritten" the one of `csharpGrammar.ts`.

## What 4.8.1 changes

Against 4.6.1 (`diff-grammar.cjs`), the grammar only adds the `hover` rules, which read a block that
starts with U+200B. They hold 5 more definitions of the self-calling `args` group and 2 calls of it;
the other self-calling groups are as they were. A long name then a long run of spaces in such a block
cost the cube of the length (`hover.cjs`, `hover-old.log`, `hover-before.log`, `hover-new.log`):

| `U+200B a.bbb…`, spaces, `x` | Published | Round 3 rewrite | Rewritten |
| --- | --- | --- | --- |
| 1,500 characters | 2.7 s | 3.3 s | 0.07 s |
| 3,000 characters | 21.6 s | 21.9 s | 0.29 s |

## C2: the four lines of the trial table

One process per measure, grammar loaded first; an old run is stopped after two minutes
(`lines.cjs`, `lines-{old,new}-*.log`).

| Line | published 100 | published 140 | rewritten 100 | rewritten 140 | rewritten 3,000 |
| --- | --- | --- | --- | --- | --- |
| `f(` + `var .` | 1.2 s | 115 s | 3 ms | 2 ms | 28 ms |
| `(` + `.end ` | 1.2 s | 114 s | 2 ms | 3 ms | 42 ms |
| `class A : B { public ` + `[] ` | over 120 s | over 120 s | 11 ms | 11 ms | 20 ms |
| `f(int[` + `, ` | over 120 s | over 120 s | 3 ms | 3 ms | 7 ms |

## The shapes of the second inspection, and the binary literal

Through `highlightCodeBlocks` (`shapes.cjs`, `shapes.log`), rewritten, all coloured:

| Line | 420 | 800 | 3,000 |
| --- | --- | --- | --- |
| `((` + `((a<(a)>v)x){} ` | 5 ms | 6 ms | 10 ms |
| `((` + `((k,(a,b)v)x){} ` | 2 ms | 2 ms | 11 ms |
| `foreach ((int k, List<(` + `((int k,List<(a,b)>v)in x){} ` | 3 ms | 3 ms | 7 ms |

Published grammar: the first shape 95 s at 240 characters (`nested-old.log`); `x = 0b` + 30 `1_` +
`z;` (68 characters) 163 s (`binary-old.log`).

## C2: slowest line at 3,000 characters

2 worker processes, 10 s at most for a line (`sweeps.sh`, `sweep-*.log`). No line over 10 s, no
error. Some sweeps have fewer lines than in round 3, to spare the shared machine.

| Sweep | Lines | Slowest | In a U+200B block: lines | Slowest |
| --- | --- | --- | --- | --- |
| long names and a run (`r4/sweep-names.cjs`) | 11,280 | 1,488 ms | 11,280 | 850 ms |
| one long run (`sweep-spaces.cjs`) | 11,280 | 540 ms | 11,280 | 131 ms |
| one piece repeated (`sweep.cjs`) | 36,540 | 696 ms | 36,540 | 184 ms |
| two pieces repeated (`sweep-pairs.cjs`) | 10,000 | 641 ms | | |
| unclosed openers, then nested brackets repeated (`sweep-runs.cjs brackets`) | 10,000 | 184 ms | | |
| word, run, word, run, tail (`same`) | 16,000 | 479 ms | | |
| two runs, random words (`two`) | 7,000 | 283 ms | | |
| three runs (`three`) | 7,000 | 384 ms | | |
| four to seven runs (`five`) | 7,000 | 651 ms | | |
| mixed pieces repeated (`mixed`) | 7,000 | 1,104 ms | | |

123,100 lines outside and 59,100 inside a U+200B block: 182,200.

The slowest of each sweep run one at a time (`alone.sh`, `alone-*.log`): 1,419 ms at most, a line
with a long identifier (`struct S { ` + `var` repeated + `{`). That line timed 3 times again
(`ident.cjs`, `ident.log`, processor at 100 %): published 608 to 622 ms, rewritten 531 to 595 ms. So
the 1.4 s was load, and an ordinary long line of this kind costs what it did.

Lines built from the loops of the patterns that can read the same word (`attack.cjs`, `attack.log`):
336 lines, none over 3 s, slowest 714 ms (long identifier, the `catch` pattern).

## Ambiguity of the regular expressions

`eda.cjs` builds the automaton of each regular expression the engine generates and looks for a loop
that reads one word two ways, the source of a time that doubles. Lookarounds are read as empty in the
pattern and analysed on their own; characters are ASCII and a few others. It reads a pattern from one
start, so it does not see the cost of trying each start of a line (the U+200B fault above was of that
kind); only the sweeps do.

| Grammar | Patterns | With such a loop | Lookaround bodies with one |
| --- | --- | --- | --- |
| published (`eda-published.log`) | 615 | 32 | 0 of 398 |
| rewritten (`eda-final.log`) | 615 | 0 | 0 of 539 |

Polynomial ambiguity of the rewritten patterns (`degree.cjs`, `degree-final.log`): degree 0 for 576,
1 for 28, 2 for 11 (four declaration patterns and seven `#:` directives). So the time still grows
faster than the length of a line; the slowest line above is the slowest found, not a bound.

## Several runs of spaces

`block.cjs` (through `highlightCodeBlocks`, `block.log`), rewritten: runs of 1,400 spaces after
`delegate` twice 38 ms, `public operator` twice 29 ms, `int` twice 22 ms, `(var` twice 62 ms,
`operator` twice 30 ms, three runs (2,993 characters) 138 ms.

## C1: the test lines, limit 5,000 ms

With the published grammar given to `highlightCodeBlocks`, each line in its own process, stopped
after 15 s, one other compute process running (`r4/published-times.cjs`, `published-times.log`): every
timed test line takes more than 10 s, at least twice the limit.

| Test lines | Published grammar |
| --- | --- |
| `class A : B { public ` + spaces (1,500 characters) | 10.5 s |
| the U+200B line (3,000) | 13.2 s |
| `f(int[` + `, ` (64) | 14.2 s |
| the 14 others | still running when stopped |

Rewritten, in the `unit` step of `just check` (698 s wall time, all steps in parallel): the timed tests
took 3 to 777 ms, so the limit is at least 6 times above them.

## C5: replacements removed

- The compiled module without `unrolled("args", …)` (`c5-args-removed.log`): the rewrite check and the
  check for empty alternatives fail.
- With the published grammar, the U+200B test fails: 13.7 s (`c1-hover-old.log`).

## C4: tokens and both theme colours against the published grammar

`compare.sh`; no difference anywhere.

| Lines | Script | Outside a U+200B block | Inside |
| --- | --- | --- | --- |
| random short lines, 50 characters at most | `random.cjs` | 800,000 | 200,000 |
| nested brackets and binary literals | `nest.cjs` | 360,000 | 180,000 |
| class members with gaps around the interface name | `members.cjs` | 100,000 | 40,000 |
| runs of up to 40 spaces or tabs | `longruns.cjs` | 120,000 | 30,000 |
| total | | 1,380,000 | 450,000 |

With the levels unrolled to 4 instead of 5, the colour tests of the nested brackets and of the U+200B
block fail (`c4-depth4.log`), so they see a wrong depth.
