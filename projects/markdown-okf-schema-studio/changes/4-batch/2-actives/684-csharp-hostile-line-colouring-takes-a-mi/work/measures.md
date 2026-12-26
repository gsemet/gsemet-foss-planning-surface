# CR-684 measures (round 3, final code, Windows 11, 16 logical processors, Shiki 4.6.1)

The machine also ran other sessions. No fallback to plain text is used: every line up to the coloured
length is coloured.

## C2: the four lines of the trial table

One process per measure, grammar loaded first; an old run is stopped after two minutes.
Scripts: `scratch/lines.cjs`; old values from round 1: `scratch/lines-old.log`; new:
`scratch/r3/final-times.log`.

| Line | old 100 | old 140 | new 100 | new 140 | new 3,000 |
| --- | --- | --- | --- | --- | --- |
| `f(` + `var .` | 1.7 s | over 120 s | 3 ms | 3 ms | 26 ms |
| `(` + `.end ` | 1.7 s | over 120 s | 3 ms | 2 ms | 29 ms |
| `class A : B { public ` + `[] ` | over 120 s | over 120 s | 11 ms | 11 ms | 22 ms |
| `f(int[` + `, ` | over 120 s | over 120 s | 3 ms | 2 ms | 10 ms |

## The shapes of the second inspection, and the binary literal

Through `highlightCodeBlocks` (`scratch/shapes.cjs`, `final-times.log`), all coloured:

| Line | 420 | 800 | 3,000 |
| --- | --- | --- | --- |
| `((` + `((a<(a)>v)x){} ` | 3 ms | 6 ms | 10 ms |
| `((` + `((k,(a,b)v)x){} ` | 3 ms | 3 ms | 13 ms |
| `foreach ((int k, List<(` + `((int k,List<(a,b)>v)in x){} ` | 1 ms | 3 ms | 9 ms |

Published grammar: the first shape 112 s at 240 characters (`r3/nested-old.log`); `x = 0b` + 30 `1_`
+ `z;` (68 characters) 229 s (`r3/binary-old.log`).

## C2: slowest line at 3,000 characters

8 sweep processes at once (`scratch/r3/sweeps.sh`, logs `r3/sweep-*.log`). No line over 3 s, no error.

| Sweep | Lines | Slowest |
| --- | --- | --- |
| unclosed openers, then nested brackets repeated, up to 7 deep (`sweep-runs.cjs brackets`) | 30,000 | 324 ms |
| one piece repeated (`sweep.cjs`) | 36,540 | 690 ms |
| two pieces repeated (`sweep-pairs.cjs`) | 30,000 | 578 ms |
| one long run (`sweep-spaces.cjs`) | 11,280 | 388 ms |
| word, run, word, run, tail (`sweep-runs.cjs same`) | 49,280 | 508 ms |
| two runs, random words (`two`) | 20,000 | 706 ms |
| three runs (`three`) | 20,000 | 563 ms |
| four to seven runs (`five`) | 20,000 | 628 ms |
| mixed pieces repeated (`mixed`) | 20,000 | 826 ms |

The 100 slowest of each `sweep-runs.cjs` set, run one at a time (`r3/alone-*.log`): 846 ms at most.
Lines built from the loops of the patterns that can read the same word (`scratch/attack.cjs`,
`r3/attack.log`): 294 lines, 560 ms at most.

## Ambiguity of the regular expressions

`scratch/eda.cjs` builds the automaton of each regular expression the engine generates and looks for a
loop that reads one word two ways, the source of a time that doubles. Lookarounds are read as empty
in the pattern and analysed on their own; characters are ASCII and a few others.

| Grammar | Patterns | With such a loop | Lookaround bodies with one |
| --- | --- | --- | --- |
| published (`eda-published.log`) | 547 | 32 | 0 of 369 |
| rewritten (`eda-final.log`) | 547 | 0 | 0 of 510 |

Polynomial ambiguity of the rewritten patterns (`scratch/degree.cjs`, `degree-final.log`): degree 0
for 509, 1 for 27, 2 for 11 (four declaration patterns and seven `#:` directives). So the time still
grows faster than the length of a line; the slowest line above is the slowest found, not a bound.

## Several runs of spaces: round 1 code, final code

`block.cjs` (through `highlightCodeBlocks`); round 1 module rebuilt by `round1.cjs`.

| Line (runs of 1,400 spaces; 990 for three) | Round 1 | Final |
| --- | --- | --- |
| `class C { delegate`, run, `delegate`, run, `x` | 73 s | 0.08 s |
| `class C { operator`, run, `operator`, run, `x` | 71 s | 0.07 s |
| `class C { int`, run, `int`, run, `x` | 28 s | 0.06 s |
| `class C { ref`, run, `(a, b)`, run, `ref`, run, `,` | 38 s | 0.45 s |

## C1: the test lines, limit 5,000 ms

Margin: on the final code the timed tests took 9 to 455 ms in the `unit` step of `just check`, so the
limit is at least 10 times above them; the published grammar's times below are at least 4 times above
the limit.

With a grammar module that gives the published grammar (round 2, `c1-old.log`):

| Test line | Length | Published grammar |
| --- | --- | --- |
| `f(` + `var .` | 140 | 156 s |
| `(` + `.end ` | 140 | 54 s |
| `class A : B { public ` + `[] ` | 64 | 24 s |
| `f(int[` + `, ` | 64 | 24 s |
| `x = (` + ` (a)` | 100 | 22 s |
| `a.b<` + ` <a>` | 66 | 33 s |
| `class A : B { public ` + spaces | 1,500 | 29 s |
| `delegate` twice | 2,827 | 396 s |
| `int` twice | 2,817 | 140 s |
| three runs | 2,993 | 161 s |
| `f(` + `var .` in a C# fence inside Markdown | 140 | 53 s |

The tests added in round 3, on the round 2 module (`scratch/round2.cjs`, `round2-fail.log` and, after
the binary test line was fixed, `round2-binary-fail.log`): the `((a<(a)>v)x){}` line 25.6 s and
22.6 s, `((k,(a,b)v)x){}` 8.4 s and 8.3 s, `((int k,List<(a,b)>v)in x){}` 329 s and 286 s, the first
one inside a Markdown fence 22.7 s, the binary literal 196 s; the rewrite check and the check for
empty alternatives fail too.

## C5: one replacement removed

The compiled module without one `unrolled("tuple", …)` replacement (`c5-removed-r3.log`): the rewrite
check fails with `a replacement no longer applies where it did`, and the check for empty alternatives
fails.

## C4: tokens and both theme colours against the published grammar

- `nest.cjs`, nested brackets and binary literals, seeds 1 to 6, 60,000 each: 360,000 lines, 0
  differences. With the levels unrolled to 4 or 6 instead of 5, 3,000 lines give 61 and 17
  differences, so the comparison sees a wrong depth.
- `random.cjs`, lines of 50 characters at most, seeds 1 to 4, 200,000 each: 800,000 lines, 0 differences.
- `members.cjs` (class members with gaps around the interface name): 220,000 lines, 0 differences.
- `longruns.cjs` (runs of up to 40 spaces or tabs), seeds 1 to 12, 10,000 each: 120,000 lines, 0
  differences.
